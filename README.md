# Ethena Pay 分流规则

面向 iOS Loon 的 Ethena Pay（新 E 卡）域名规则集，兼容 Surge、Clash Verge Rev 和 Mihomo。Ethena Pay 与 Ether.fi Cash（老 E 卡）是两个产品。规则也避开了 Ethena DeFi 前端及 Ethena Labs 的通用域名。

## 订阅地址

| 客户端 | 核心规则 Raw | 可选扩展 Raw |
| --- | --- | --- |
| **Loon** | [EthenaPay.list](https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Loon/EthenaPay.list) | [EthenaPay-Extended.list](https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Optional/Loon/EthenaPay-Extended.list) |
| Surge | [EthenaPay.list](https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Surge/EthenaPay.list) | [EthenaPay-Extended.list](https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Optional/Surge/EthenaPay-Extended.list) |
| Clash Verge Rev / Mihomo | [EthenaPay.yaml](https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Clash/EthenaPay.yaml) | [EthenaPay-Extended.yaml](https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Optional/Clash/EthenaPay-Extended.yaml) |

核心规则 2 条，覆盖官网、支持页面、官网邀请深链及 iOS 共享凭证关联。可选扩展 1 条，覆盖 `ethenapay.onelink.me` 的 AppsFlyer 专属深链。两套订阅可以绑定同一策略组，分别启用。

## Loon

1. 复制上表的 **Loon Raw 链接**，加入现有配置的「订阅规则」并启用。也可以使用官方 `loon://import?rules=` 入口，参数为 URL 编码后的 Raw 地址。
2. 为这条订阅选择已有策略组。只需添加规则订阅，整份代理配置无需重新导入。
3. 在订阅规则中，将 Ethena Pay 放在与其冲突的通用金融或加密规则之前。Loon 官方文档列出的来源优先级为本地规则、插件规则、订阅规则。若更高优先级来源已匹配该主机，仅移动订阅顺序无法覆盖它。
4. 更新订阅。在 Loon 的请求记录中查看目标主机、命中规则与实际策略。

需要分流 AppsFlyer 专属分享或邀请链接时，再添加 Loon 可选扩展 Raw，按相同步骤绑定策略组。

也可在现有 `[Remote Rule]` 段加入一行，把 `已有策略组` 替换为当前配置中的实际名称。

```ini
https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Loon/EthenaPay.list,已有策略组
```

[Loon 订阅规则](https://nsloon.app/docs/Rule/sub_rule/) · [规则优先级](https://nsloon.app/docs/Rule/) · [URL Scheme](https://nsloon.app/docs/Scheme/)

## Surge

将下行加入现有 `[Rule]` 段，用实际策略组名称替换 `已有策略组`，并放在冲突的通用规则和最终兜底之前。

```ini
RULE-SET,https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Surge/EthenaPay.list,已有策略组
```

如需扩展，再添加一条 `RULE-SET` 并使用 Surge 扩展 Raw。

[Surge RULE-SET 文档](https://manual.nssurge.com/rules/ruleset.html)

## Clash Verge Rev / Mihomo

将 `EthenaPay` 合并到现有 `rule-providers` 映射，再将 `RULE-SET` 条目插入现有 `rules` 列表，排在冲突的通用规则和兜底之前。替换 `已有策略组`。Clash Verge Rev 可通过订阅的「扩展配置」合并 `rule-providers`，再通过该订阅的「编辑规则」添加 `RULE-SET` 条目。

```yaml
rule-providers:
  EthenaPay:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main/Clash/EthenaPay.yaml
    path: ./ruleset/ethena-pay.yaml
    interval: 86400

rules:
  - 'RULE-SET,EthenaPay,已有策略组'
```

如需扩展，另建一个 `EthenaPayExtended` provider，沿用 `behavior: classical` 和 `format: yaml`，填入扩展 Raw，使用不同的缓存 `path`，再按相同优先级添加对应的 `RULE-SET`。

[Mihomo Rule Providers](https://wiki.metacubex.one/en/config/rule-providers/) · [Mihomo 路由规则](https://wiki.metacubex.one/en/config/rules/) · [Clash Verge Rev 扩展配置](https://www.clashverge.dev/guide/extend.html)

## 覆盖范围与调查依据

- `pay.ethena.fi` 是 Ethena Pay 官方网站，承载公开的支持、FAQ、条款、同主机静态资源，也声明了 iOS 邀请深链及 Android App Links 和登录凭证关联。开发子域由精确匹配排除。[官网](https://pay.ethena.fi/) · [支持](https://pay.ethena.fi/support) · [Apple 关联文件](https://pay.ethena.fi/.well-known/apple-app-site-association) · [Android 关联文件](https://pay.ethena.fi/.well-known/assetlinks.json)
- `wallet.ethenapay-api.co` 是 App Store 列出的条款与隐私入口，两条路径实测重定向至官方站。该主机声明 iOS `webcredentials`，以及 Android App Links 和登录凭证关联。实际登录与钱包 API 请求仍待验证。[App Store](https://apps.apple.com/us/app/ethena-pay/id6763149705) · [Apple 关联文件](https://wallet.ethenapay-api.co/.well-known/apple-app-site-association) · [Android 关联文件](https://wallet.ethenapay-api.co/.well-known/assetlinks.json)
- `ethenapay.onelink.me` 是 Ethena Pay 在 AppsFlyer OneLink 的专属深链主机。公开 iOS 关联文件列出正式版 App，Android 关联文件也列出对应包名。此项归入可选扩展。[iOS 关联文件](https://ethenapay.onelink.me/.well-known/apple-app-site-association) · [Android 关联文件](https://ethenapay.onelink.me/.well-known/assetlinks.json)
- 调查覆盖公开规则仓库和提交历史、Ethena 官方网站与代码仓库、支持及法律文件、应用商店、官网公开脚本、DNS/CNAME 和证书透明度。GitHub 上找到了多个混合规则集，并从提交记录发现 OneLink 线索。根据公开关联文件单独验证域名。规则、脚本与文档为本项目独立编写，采用 [MIT 许可证](LICENSE)。[域名审计](Audit/Domain-Audit.md) · [候选来源和 GitHub 检索](Audit/Sources.md)
- 暂未确认 App 冷启动、登录和会话、账户和余额、收益、卡片管理与交易、推送、充值提现和转账、RPC、汇率行情、配置更新、KYC 和 App 内客服所调用的主机。部分第三方合作已由官方披露。App 实测和覆盖率仍待请求记录验证。[待验证事项](Audit/Pending-Domains.md)

本项目仅用于合法的连接管理。地区资格、KYC 和其他安全要求以服务方规定为准。

## 更新与验证

1. 核验新主机的公开出处或脱敏连接记录，并更新审计表。能证明仅用于 Ethena Pay 的主机可采用精确匹配。只有当整个命名空间均适用时才考虑后缀匹配。
2. 更新 `rules/core.list` 或 `rules/extended.list`。若将待验证主机加入规则，同步更新 `scripts/validate_rules.py` 的反向匹配名单。
3. 用 Python 3.10+ 安装校验依赖，重新生成各客户端文件并核对结果。

```bash
python -m pip install -r scripts/requirements.txt
python scripts/validate_rules.py --write
python scripts/validate_rules.py
```

发布后验证各核心和扩展 Raw 文件的 HTTP 响应、内容类型与字节一致性。

```bash
python scripts/validate_rules.py --raw-base https://raw.githubusercontent.com/daixianglong199-dotcom/ethena-pay-rules/main
```

如有关键功能需要排查，可提供一次不解密 HTTPS 的 Loon 记录，保留必要的主机名、连接状态和命中信息。详见 [待验证事项](Audit/Pending-Domains.md)。
