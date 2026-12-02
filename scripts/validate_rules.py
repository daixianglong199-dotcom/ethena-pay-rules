#!/usr/bin/env python3
"""Build and verify the Ethena Pay rule sets."""

import argparse
import hashlib
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

import yaml


ROOT = Path(__file__).resolve().parents[1]
RULE_SETS = (
    (Path("rules/core.list"), (Path("Loon/EthenaPay.list"),
                              Path("Surge/EthenaPay.list"),
                              Path("Clash/EthenaPay.yaml"))),
    (Path("rules/extended.list"), (Path("Optional/Loon/EthenaPay-Extended.list"),
                                  Path("Optional/Surge/EthenaPay-Extended.list"),
                                  Path("Optional/Clash/EthenaPay-Extended.yaml"))),
)
KINDS = {"DOMAIN", "DOMAIN-SUFFIX"}
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
TLD = re.compile(r"(?:[a-z]{2,63}|xn--[a-z0-9-]+[a-z0-9])")
PLACEHOLDERS = {"example.com", "example.net", "example.org", "example", "invalid", "test", "localhost"}
NON_TARGETS = (
    "ethena.fi", "app.ethena.fi", "docs.ethena.fi", "dev.pay.ethena.fi",
    "ethenapay.co", "app.ethenapay.co", "ethenapay.com", "www.ethenapay.com",
    "ethenapay-api.co", "email.mg.ethenapay-api.co", "ether.fi", "cash.ether.fi",
    "lloydsbank.com", "api.monzo.com", "wise.com", "apple.com", "google.com",
    "api.sumsub.com", "api.privy.io", "api.moonpay.com", "app.iron.xyz", "legal.raincards.xyz",
    "api.avax.network", "us.i.posthog.com", "api.push.apple.com", "cloudflare.com",
    "onelink.me", "other.onelink.me", "whappsflyer.com", "wallet.chainnodes.dev", "relay.link",
    "ethenapay.firebasestorage.app", "group.app.ethenapay.co",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_text(path):
    data = (ROOT / path).read_bytes()
    contents = data.decode("utf-8")
    require(not contents.startswith("\ufeff"), f"{path}: UTF-8 BOM")
    require("\r" not in contents and contents.endswith("\n"), f"{path}: use LF and a final newline")
    require(all(character == "\n" or character.isprintable() for character in contents),
            f"{path}: non-printable character")
    return contents


def parse(rows):
    require(isinstance(rows, list) and bool(rows), "Expected a nonempty list of rules")
    rules = []
    for row in rows:
        require(isinstance(row, str) and row.count(",") == 1, f"Invalid rule: {row!r}")
        kind, host = row.split(",")
        labels = host.split(".")
        require(kind in KINDS, f"Unsupported rule type: {kind}")
        require(2 <= len(labels) and len(host) <= 253 and TLD.fullmatch(labels[-1])
                and all(LABEL.fullmatch(label) for label in labels), f"Invalid hostname: {host!r}")
        require(not any(host == suffix or host.endswith("." + suffix) for suffix in PLACEHOLDERS),
                f"Placeholder hostname: {host}")
        rules.append((kind, host))

    require(len(rules) == len(set(rules)), "Duplicate rules")
    for kind, base in rules:
        if kind == "DOMAIN-SUFFIX":
            for other_kind, other in rules:
                if (other_kind, other) != (kind, base):
                    require(not (other == base or other.endswith("." + base)),
                            f"{base} already covers {other_kind},{other}")
    return rules


def matches(rules, query):
    host = query.lower().rstrip(".")
    return any(host == base or (kind == "DOMAIN-SUFFIX" and host.endswith("." + base))
               for kind, base in rules)


def check_matches(rules):
    positives = set()
    negatives = set(NON_TARGETS)
    for kind, base in rules:
        positives.update((base, base.upper(), base + "."))
        negatives.update(("other-" + base, base + ".invalid"))
        if kind == "DOMAIN":
            negatives.add("sub." + base)
        else:
            positives.add("sub." + base)

    for query in sorted(positives):
        require(matches(rules, query), f"Expected to match: {query}")
    for query in sorted(negatives):
        require(not matches(rules, query), f"Unexpected match: {query}")

    boundary = [("DOMAIN-SUFFIX", "boundary.invalid")]
    for query, expected in (("boundary.invalid", True), ("sub.boundary.invalid", True),
                            ("not-boundary.invalid", False), ("boundary.invalid.test", False)):
        require(matches(boundary, query) == expected, f"Suffix boundary failed: {query}")
    print(f"Offline matcher: {len(positives)} positive, {len(negatives)} negative, 4 suffix boundary cases passed")


def check_remote(base):
    require(re.fullmatch(r"https://raw\.githubusercontent\.com/[\w.-]+/[\w.-]+/[\w./-]+", base),
            "Use a GitHub Raw base URL through the branch name or commit SHA")
    for path in (path for _, paths in RULE_SETS for path in paths):
        url = f"{base}/{path.as_posix()}"
        request = Request(url, headers={"User-Agent": "ethena-pay-rules-validator", "Cache-Control": "no-cache"})
        with urlopen(request, timeout=25) as response:
            data = response.read(65_537)
            require(response.status == 200 and response.geturl() == url, f"Unexpected response for {url}")
            require(response.headers.get_content_type() != "text/html" and not data.lstrip().startswith(b"<"),
                    f"HTML response for {url}")
        require(data == (ROOT / path).read_bytes(), f"Remote bytes differ: {url}")
        print(f"HTTP 200 | {len(data)} bytes | SHA-256 {hashlib.sha256(data).hexdigest()} | {url}")


def check_client_files(source_path, paths, write):
    loon, surge, mihomo = paths
    source = read_text(source_path)
    rows = source.splitlines()
    rules = parse(rows)
    outputs = {loon: source, surge: source, mihomo: "payload:\n" + "".join(f"  - '{row}'\n" for row in rows)}
    for path, expected in outputs.items():
        if write:
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / path).write_bytes(expected.encode("utf-8"))
        require(read_text(path) == expected, f"{path} differs from the source. Run with --write.")

    parsed = yaml.safe_load(read_text(mihomo))
    require(isinstance(parsed, dict) and set(parsed) == {"payload"}, "Expected one top-level payload key")
    require(parse(parsed["payload"]) == rules, "Mihomo payload differs from the source")
    print(f"{source_path}: {len(rules)} identical Loon, Surge and Mihomo rules, UTF-8 LF and YAML passed")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the client files before checking")
    parser.add_argument("--raw-base", help="verify the published files without authentication")
    args = parser.parse_args()

    core, extended = (check_client_files(source, paths, args.write) for source, paths in RULE_SETS)
    check_matches(parse(core + extended))
    print("Core and optional sets are disjoint")
    if args.raw_base:
        check_remote(args.raw_base.rstrip("/"))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, yaml.YAMLError) as exc:
        sys.exit(str(exc))
