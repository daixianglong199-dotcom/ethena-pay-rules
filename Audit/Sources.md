# 调查来源与复核方法

首轮核验日期为 2026-11-28，2026-12-02 补查 GitHub 提交、专属深链和 Android 域关联。公开网站和关联文件可以证实主机及用途。商店描述可证实应用标识和对外入口，业务功能描述与合作公告可证实业务关系。原生 App 的每条网络调用仍需实际请求证据。

## S1

Ethena Labs 主站链接至 `app.ethena.fi` 的 DeFi 前端和独立的 Ethena Pay 官网。Pay 官网、FAQ、支持及联系页面均通过 `pay.ethena.fi` 对外提供，公开客服邮箱使用 `ethenapay.co`。官网下载页经 HTTP 访问最终指向同主机 `/#download`。[Ethena Labs](https://ethena.fi/) · [Ethena 官方文档](https://docs.ethena.fi/) · [Ethena Pay 官网](https://pay.ethena.fi/) · [下载入口](https://pay.ethena.fi/download) · [支持](https://pay.ethena.fi/support) · [FAQ](https://pay.ethena.fi/faq) · [联系页面](https://pay.ethena.fi/contact)

## S2

Apple App Store 的开发者为 Ethena Pay Ltd，公开 Lookup API 返回 iOS Bundle ID `app.ethenapay.co`。商店描述指定的条款和隐私入口都在 `wallet.ethenapay-api.co`。在 Google Play 搜索同名应用，并尝试以这个 iOS Bundle ID 作为查询线索，所试商店详情返回 404。官方 iOS 发布公告介绍了 Android 计划。调查未核实公开的官方 Android 商店页或包名。[App Store](https://apps.apple.com/us/app/ethena-pay/id6763149705) · [Apple Lookup](https://itunes.apple.com/lookup?id=6763149705&country=us) · [Google Play 查询路径](https://play.google.com/store/apps/details?id=app.ethenapay.co) · [发布公告](https://pay.ethena.fi/blog/introducing-ethena-pay)

## S3

直接 HTTPS GET 得到三种可复核的官方证据。

- `wallet.ethenapay-api.co` 的条款和隐私入口均跳转到 `pay.ethena.fi` 的对应页面，最终 HTTP 200。钱包根路径返回 404。[条款跳转](https://wallet.ethenapay-api.co/terms) · [隐私跳转](https://wallet.ethenapay-api.co/privacy)
- 两个 `/.well-known/apple-app-site-association` 均返回 HTTP 200、可解析 JSON，并列出正式版 iOS App ID。官网声明 `applinks`，包含用户名邀请和邀请代码路径。钱包主机声明 `webcredentials`。[官网关联文件](https://pay.ethena.fi/.well-known/apple-app-site-association) · [钱包关联文件](https://wallet.ethenapay-api.co/.well-known/apple-app-site-association) · [Apple Associated Domains 文档](https://developer.apple.com/documentation/xcode/supporting-associated-domains)
- Apple 在关联域验证和取用时可以使用系统机制及其 CDN。公开声明支持域名用途归属，无法据此确定设备在某次登录中与哪些主机建立连接。[Apple Associated Domains 文档](https://developer.apple.com/documentation/xcode/supporting-associated-domains)

## S4

Ethena Pay 官方法律页披露 Sumsub（身份验证）、Privy（身份认证、嵌入式钱包）和 Iron、MoonPay（入出金）的合作。持卡条款确认 Rain 是卡计划服务方，并说明电子签署告知通过 Rain 的法律门户提供。使用条款链接到 `legal.raincards.xyz`。发布公告披露 Avalanche，法律文件还列出其他支持的链。FAQ 和 Earn+ 公告确认 Upshift、Steakhouse 的角色。Ethena Labs 招聘页提到客服使用 Zendesk、Telegram 和 X。这些资料确认合作和渠道，原生 App 的租户、调用主机与服务端代理范围仍待验证。[免责声明](https://pay.ethena.fi/disclaimers) · [使用条款](https://pay.ethena.fi/terms) · [隐私政策](https://pay.ethena.fi/privacy) · [卡片条款](https://pay.ethena.fi/card-terms) · [Earn+](https://pay.ethena.fi/blog/earn-launch) · [客服招聘](https://careers.ethena.fi/jobs/8639513-customer-success-agent-ethena-pay)

## S5

从官网首页、下载、支持、FAQ、条款、隐私、免责声明和卡条款页面提取公开加载的 16 个不同 JavaScript 文件，均通过 HTTPS 取得。官网的 Next.js 静态 chunk 与站点同主机。共享网页包中出现 PostHog 主机、Sentry 组织接收主机及 Vercel 通用预览引用。此批前端文件没有提供可验证的生产移动端业务 API 主机。域名仅从网页公开资源提取，未保存项目密钥或请求内容。[官网 HTML](https://pay.ethena.fi/) · [包含遥测配置的公开 JavaScript](https://pay.ethena.fi/_next/static/immutable/chunks/1-akod-idntiq.js)

## S6

- 公开 DNS 查询证实 `pay.ethena.fi` 指向 Vercel 别名，钱包主机及 `ethenapay-api.co` 根域可解析。`app.ethenapay.co` 与 `www.ethenapay.co` 的 A 查询为 NXDOMAIN，`ethenapay.co` 有 MX、无 A 应答。[官网 DNS](https://dns.google/resolve?name=pay.ethena.fi&type=A) · [钱包 DNS](https://dns.google/resolve?name=wallet.ethenapay-api.co&type=A) · [应用标识的 DNS 查询](https://dns.google/resolve?name=app.ethenapay.co&type=A) · [客服邮箱 MX](https://dns.google/resolve?name=ethenapay.co&type=MX)
- crt.sh 与 Cert Spotter 的结果包括钱包域的通配符证书和部分邮件主机，以及 `dev.pay.ethena.fi`。通配符记录无法枚举真实业务主机。开发域仅使用被动公开资料，不作连接测试。[Pay 子域 CT](https://crt.sh/?q=%25.pay.ethena.fi) · [钱包域 CT](https://crt.sh/?q=%25.ethenapay-api.co) · [邮箱域 CT](https://crt.sh/?q=%25.ethenapay.co) · [Cert Spotter 查询](https://api.certspotter.com/v1/issuances?domain=ethenapay-api.co&include_subdomains=true&expand=dns_names)
- `ethenapay.com` 和 `www.ethenapay.com` 两个根路径返回页面脚本跳转到各自的 `/lander`，后续路径在核验环境返回 HTTP 403。本次未得到官方归属或跳往官方站的证据。DNS 和 CT 仅支持域名基础设施存在。[根域 DNS](https://dns.google/resolve?name=ethenapay.com&type=A) · [CT 查询](https://crt.sh/?q=%25.ethenapay.com)

## S7

服务商文档确认 `api.sumsub.com` 和 `api.privy.io` 是通用 API，`app.iron.xyz` 是企业管理后台。Avalanche 文档标明 `api.avax.network` 是公共 RPC，Apple 文档列出共享 APNs 服务端入口。这些用途无法确认 Ethena Pay App 直连。[Sumsub](https://docs.sumsub.com/reference/about-sumsub-api) · [Privy](https://docs.privy.io/api-reference/introduction) · [MoonPay Enterprise / Iron](https://support.moonpay.com/en/articles/682938-integration-models-api-dashboard) · [Avalanche](https://build.avax.network/docs/primary-network) · [Apple APNs](https://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns)

## S8

Pinky 固定提交的 `apps.yaml` Raw 返回 HTTP 200，文件把 `app.ethenapay.co` 列为 iOS 金融应用的标识，并把 Ether.fi Cash 另列为 `fi.ether.cashapp`。规则项目采用 Apple Lookup 作为 Bundle ID 的独立证据。[Pinky 固定提交](https://github.com/DIYgod/pinky/blob/bba1f5a0005b90d11b2e5c223f787693d961f736/internal/policy/apps.yaml) · [Pinky Raw](https://raw.githubusercontent.com/DIYgod/pinky/bba1f5a0005b90d11b2e5c223f787693d961f736/internal/policy/apps.yaml)

## S9

Ether.fi Cash 为独立产品。其官方页面和 Bundle ID 只用于辨识排除项。[Ether.fi Cash 帮助中心](https://help.ether.fi/en/articles/758780-in-which-countries-is-the-ether-fi-card-available) · [Pinky 固定提交](https://github.com/DIYgod/pinky/blob/bba1f5a0005b90d11b2e5c223f787693d961f736/internal/policy/apps.yaml)

## GitHub 规则检索

通过公开仓库搜索、认证后的 GitHub REST Code Search、文件树、目标仓库内容检索及可访问的固定提交 Raw 文件交叉核验。查询包括 `Ethena`、`EthenaPay`、`Ethena Pay`、四个 `.list` 或 `.yaml` 文件名，以及 `ethena.fi`、`pay.ethena.fi`、`ethenapay.co`、`ethenapay.com`、`app.ethenapay.co`、`wallet.ethenapay-api.co` 和两条候选后缀规则。匿名 Code Search 返回 HTTP 401，改用认证查询。以下统计来自成功的 HTTP 200 响应。

| 查询 | 观察结果 |
| --- | --- |
| 仓库名 `ethenapay`、`ethena-pay` 与 `ethena rules` | 找到链上统计面板和早期同名应用代码，均缺少可复用的分流规则。 |
| 文件名 `Ethena.list`、`EthenaPay.list`、`EthenaPay.yaml` | 各 0 条。 |
| 文件名 `Ethena.yaml` | 7 个结果，涉及 DeFi、交易配置、连接器或测试数据。 |
| `DOMAIN-SUFFIX,ethena.fi` | 16 个结果。回查固定提交 Raw 均为 HTTP 200，实际命中是通用加密或地区规则、配置脚本及其审查清单。 |
| `DOMAIN-SUFFIX,ethenapay.co`、`wallet.ethenapay-api.co` | 各 0 条。 |
| `pay.ethena.fi` 限 `.list`、`.yaml`、`.conf` | 各 0 条。不限扩展名时有产品介绍、统计适配器、网页元素过滤及公开索引结果。 |
| `app.ethenapay.co` | 3 条结果均来自 Pinky 的应用标识、说明和测试。 |

| 仓库 | 核验分支与范围 | 活动、授权与结果 |
| --- | --- | --- |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | `master`、`release` 文件树，默认分支内容索引及 Crypto、Cryptocurrency 的 Loon Raw | GitHub 标记为已归档。GPL-2.0。两份 Raw 返回 HTTP 200，未见 Ethena 条目。 |
| [luestr/ShuntRules](https://github.com/luestr/ShuntRules) | `main` 和 README 规则目录，尝试读取链接中的两组 Loon 和 Clash Crypto 规则 | 目录未列出专属条目。外部规则服务在本次环境返回 HTTP 403，内容仍待核验。API 未识别许可证。 |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | `master`、`meta`、`release`、`sing` | 活跃，GPL-3.0。`meta`、`sing` 的递归文件树被截断。二进制数据未穷举解包。 |
| [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community) | `master`、`release` | 活跃，MIT。文件树及可索引内容无专属条目。 |
| [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) 与 [v2ray-rules-dat](https://github.com/Loyalsoldier/v2ray-rules-dat) | 两者的 `master`、`release`，另核对 Surge 的 `proxy.txt` 和 `direct.txt` Raw | 活跃，GPL-3.0。两份文本聚合 Raw 返回 HTTP 200，未见 Ethena 条目。发行分支还含其他聚合数据。 |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | `master`、`rm` | 活跃，CC-BY-SA-4.0。未见专属条目。 |
| [SukkaW/Surge](https://github.com/SukkaW/Surge) | `master` | 活跃，AGPL-3.0。未见专属条目。 |
| [dler-io/Rules](https://github.com/dler-io/Rules) | `main` | 活跃。API 未识别许可证。未见专属条目。 |
| [DivineEngine/Profiles](https://github.com/DivineEngine/Profiles) | 原地址 API 返回 HTTP 404，核对公开派生仓库 | 原地址不可读，无法确认维护状态或原仓库的文件内容。 |
| [Repcz/Tool](https://github.com/Repcz/Tool) | `X` | 活跃，MIT。未见专属条目。 |
| [Rule-for-OCD](https://github.com/peiyingyao/Rule-for-OCD)、[LOON-ShuntRules](https://github.com/luoyan333/LOON-ShuntRules)、[bett-rules](https://github.com/appshubcc/bett-rules)、[Custom OpenClash Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)、[DustinWin ruleset_geodata](https://github.com/DustinWin/ruleset_geodata) | `master` 或 `main`，DustinWin 另核对 `mihomo-ruleset` | 扩大到实际派生项目和活跃的客户端目录，未见专属条目。 |

额外检索了 `zxfccmm4/Profiles`、`honeyboar/DE-Profiles`、`LittleApple-fp16/Profiles`、`ericz15/ios_rule_script`、`xishang0128/meta-rules-dat`、`patterniha/domain-list-community` 和 `jameszeroX/zkeen-domains`。Ethena Labs 的公开仓库清单包含协议 SDK 等项目，未找到 Ethena Pay 移动端源码。[Ethena Labs GitHub](https://github.com/ethena-labs)

命中结果中，`hk-js/shuntingRule` 的 Loon 文件语法可用，但包含运营商、通用验证平台和其他交易所。`Bwy999/Surge`、`wjhpong/surge-lists`、`finchatftm/Profiles` 与 `abcat230/rule` 的同类条目也只对整个 Ethena 后缀匹配。它们会命中 DeFi 等其他业务，缺少已证实的钱包主机及原生 App 覆盖证据。上述样本的许可未获 GitHub API 识别，项目未复制其规则。两个同名项目也未提供可复用许可。[Loon 固定版本样本](https://github.com/hk-js/shuntingRule/blob/4ce09c8f7e07f58e95359b113dcb5313491b5672/loon/manual/eu.list) · [Surge 固定版本样本](https://github.com/Bwy999/Surge/blob/d86e4971eb3defc1873aeec0bbc31d972538a0e3/Ruleset/Cryptocurrency.list) · [链上统计面板](https://github.com/QorbQuant/ethenaPay) · [2024 年同名项目](https://github.com/breellz/ethenapay)

已登录的 GitHub API 确认目标账号为 `daixianglong199-dotcom`。对该账号的仓库名和描述进行检索并复核账号的仓库列表，发布前未找到用途相同的仓库。本项目由官方域名证据独立构建。检索结果受公开索引、已知分支及可读取格式覆盖范围限制。

## S10

2026-12-02 交叉检索 GitHub 代码、仓库、议题和提交。部分代码查询遇到 HTTP 429。提交搜索与下载固定提交 Raw 补齐了可核实的记录。

- `ephore/Broker-Rule` 在 11 月 25 日的 Loon 提交加入三个宽后缀，11 月 29 日的提交根据第三方安装包静态字符串分析加入 `ethenapay.onelink.me`。对应版本和当前 Loon Raw 均可读取，文件同时收录其他业务。第三方仓库的 GitHub API 未识别许可证。本项目仅使用域名作为核验线索，各客户端规则由本项目生成。[11 月 25 日 Loon 提交](https://github.com/ephore/Broker-Rule/commit/bede20921e835159aaf876da4a26b81ce25daa2b) · [11 月 29 日 Loon 提交](https://github.com/ephore/Broker-Rule/commit/2a50584478bcc8e7605e12093a465938b8301f8d) · [固定提交 Raw](https://raw.githubusercontent.com/ephore/Broker-Rule/2a50584478bcc8e7605e12093a465938b8301f8d/Loon/hk.list)
- OneLink 主机的 iOS AASA 和 Apple CDN 缓存均返回 HTTP 200，`applinks` 包含与已有官方 AASA 相同的正式版 iOS 应用标识。Android Digital Asset Links 同样返回 HTTP 200，并声明 `app.ethenapay.co` 的 App Links 关联。Google Play 上架状态仍待独立核验。按精确域名加入可选规则，覆盖该专属深链入口。[iOS AASA](https://ethenapay.onelink.me/.well-known/apple-app-site-association) · [Apple CDN](https://app-site-association.cdn-apple.com/a/v1/ethenapay.onelink.me) · [Android 关联](https://ethenapay.onelink.me/.well-known/assetlinks.json) · [AppsFlyer OneLink 模板](https://support.appsflyer.com/hc/en-us/articles/207032246-Create-a-OneLink-template)
- 同一静态分析报告提到第三方 RPC、跨链、浏览器、图标和 AppsFlyer 通用端点，App 调用待核验。配置字符串 `ethenapay.firebasestorage.app` 与疑似 App Group 标识 `group.app.ethenapay.co` 的本次 DNS A 查询均返回 NXDOMAIN。此轮没有原生 App 的请求记录。[Firebase DNS](https://dns.google/resolve?name=ethenapay.firebasestorage.app&type=A) · [App Group 候选 DNS](https://dns.google/resolve?name=group.app.ethenapay.co&type=A)
- `Hoinor/quanx-rules` 的金融类混合规则引用已知 App Store 链接并按整个 `ethena.fi`、`ethenapay-api.co` 分流。Shadowrocket 的一条配置提交也采用整个钱包根域后缀，未列出其他生产主机的证据。[Quantumult X 规则 Raw](https://raw.githubusercontent.com/Hoinor/quanx-rules/main/rules/finance-apps.list) · [Shadowrocket 固定提交](https://github.com/hirosesuzu0619/shadowrocket-rules/commit/5b9dc09a5deef5ff0b9f51b99217951dca6578d2)

## S11

2026-12-02 继续核查运行时主机线索，范围包括公开代码与提交历史、官网站点地图、应用商店、平台关联文件、DNS 与网络归档。

- 直接请求官网与钱包主机的 `/.well-known/assetlinks.json`，均返回 HTTP 200 和 JSON。两处都声明 `app.ethenapay.co` 和 `com.chainnodes.ethenapay`，含 `delegate_permission/common.handle_all_urls` 和 `delegate_permission/common.get_login_creds`。这是 Android App Links 与登录凭证共享的域关联证据。两种包名在所测七个 Google Play 商店页面均返回 404，上架状态仍待核验。[官网 Android 关联](https://pay.ethena.fi/.well-known/assetlinks.json) · [钱包 Android 关联](https://wallet.ethenapay-api.co/.well-known/assetlinks.json) · [Android Credential Manager 说明](https://developer.android.com/identity/credential-manager/prerequisites)
- Chainnodes 名称出现在上述包标识和第三方静态分析中。`wallet.chainnodes.dev` 的公共 A 查询有应答，HTTPS 握手在本次环境未完成，Apple 关联缓存返回 404。Chainnodes 的公开 RPC 文档及其官网所链 GitHub 组织未提供该主机与 Ethena Pay 生产流量的对应证据。候选仍需客户端请求或明确的官方端点说明。[候选域 DNS](https://dns.google/resolve?name=wallet.chainnodes.dev&type=A) · [Chainnodes 文档](https://www.chainnodes.org/docs) · [Chainnodes GitHub](https://github.com/chainnodesorg)
- 读取官方网站地图中的 23 个页面和它们加载的 18 个独立同源脚本，均返回 HTTP 200。活动页链接到 `form.typeform.com` 上的表单，博客引用 `storage.ghost.io` 上的图片。这两处用途都可由公开页面核验，两个主机均由多个租户共享。官方 Passkey 帮助页面未提供独立认证主机。[网站地图](https://pay.ethena.fi/sitemap.xml) · [活动条款](https://pay.ethena.fi/promotions) · [博客图片所在页面](https://pay.ethena.fi/blog/earn-launch) · [Passkey 帮助](https://pay.ethena.fi/help/enable-passkey)
- 复查 Broker-Rule 的 Loon、Clash 文件及相关提交，另核对 EthenaDAT 的公开研究和历史官网索引。前者提供已收录的 OneLink 线索，后者是链上指标研究。crt.sh、Cert Spotter 和可读取的归档索引没有发现新的专属主机。urlscan 的限定域查询返回 0 条，Common Crawl 的部分查询返回 HTTP 503。此轮未取得原生 App 请求主机的新证据。[Broker-Rule 当前 Loon 文件](https://raw.githubusercontent.com/ephore/Broker-Rule/main/Loon/hk.list) · [EthenaDAT 研究来源](https://github.com/QorbQuant/EthenaDAT/tree/main/research/avalanche-usde-ethenapay-2026-10-11) · [钱包域 CT](https://crt.sh/?q=%25.ethenapay-api.co) · [urlscan 检索](https://urlscan.io/search/#domain%3Awallet.ethenapay-api.co)

## 验证记录

使用 `scripts/validate_rules.py` 验证三种格式、UTF-8 和 LF、域名、重复和重叠覆盖、YAML 解析与客户端规则一致性。2026-12-02 的离线匹配包括 9 个正向、42 个反向和 4 个后缀标签边界用例。使用独立临时配置和两份规则文件，通过 Mihomo Meta v1.19.33 的 `-t` 检查。未进行 iOS 或 Android App 实测。
