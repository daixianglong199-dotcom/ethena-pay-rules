# 域名审计

最近更新于 2026-12-02。共有 48 个去重候选，A 类 2、B 类 1、C 类 21、D 类 4、E 类 20。核心规则 2 条，扩展规则 1 条。D 类为证据不足的候选域。C 类包括已确认的共享服务及第三方静态分析提到的共享主机，具体 App 请求仍待核验。

A 为核心业务域，B 为经验证的第三方专属服务，C 为可确认的公用服务或已知关联的第三方候选，D 为证据不足的待验证域，E 为排除域。强度评估针对表内列明的事实。公开 iOS 关联声明能证实域名和 App 的用途联系，实际连接仍需设备请求记录。统计范围包括被考虑用于路由的主机及已确认的近邻、测试或共享基础设施，不包含文档站自身、HTML 命名空间、通用库示例和通配符证书名称。

| 类别 | 完整域名 | 可注册主域 | 服务商 | 用途 | 证据强度 | 共享 | App 实际调用 | 核心 | 扩展 | 匹配方式 | 判定理由 | 证据 | 核验日期 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | `pay.ethena.fi` | ethena.fi | Ethena Pay，Vercel 托管 | 官网、客服、条款、网页静态资源、iOS 邀请深链、Android App Links 和登录凭证域关联 | 高 | 否，专属主机 | 未观察请求。公开 iOS 和 Android 域关联可核验 | 是 | 否 | `DOMAIN` | 官网和域关联可核验。避开开发子域。 | [S1](Sources.md#s1) [S3](Sources.md#s3) [S6](Sources.md#s6) [S11](Sources.md#s11) | 2026-12-02 |
| A | `wallet.ethenapay-api.co` | ethenapay-api.co | Ethena Pay，Cloudflare 边缘 | 条款和隐私跳转、iOS 共享凭证、Android App Links 和登录凭证域关联 | 高 | 否，专属主机 | 未观察请求。两种平台的公开域关联可核验 | 是 | 否 | `DOMAIN` | App Store 提供具体主机且关联文件对应。API 路径和兄弟子域用途仍待证实。 | [S2](Sources.md#s2) [S3](Sources.md#s3) [S6](Sources.md#s6) [S11](Sources.md#s11) | 2026-12-02 |
| B | `ethenapay.onelink.me` | onelink.me | AppsFlyer，Ethena Pay 专属子域 | iOS Universal Links 与 Android App Links | 高（关联文件） | 专属主机，底层平台共享 | 未观察请求。iOS 和 Android 公开关联文件与 Ethena Pay 应用标识对应 | 否 | 是 | `DOMAIN` | 分享和邀请的专属第三方深链入口。适合可选扩展。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `sumsub.com` | sumsub.com | Sumsub | KYC 合作方官网 | 高（合作与官网） | 是 | 待验证 | 否 | 否 | — | 官方条款的外链为服务商主页，无法确定 SDK 请求。 | [S4](Sources.md#s4) | 2026-11-28 |
| C | `api.sumsub.com` | sumsub.com | Sumsub | 共享 KYC API | 高（服务商端点） | 是 | 待验证 | 否 | 否 | — | 通用 REST API。原生 SDK 使用的具体主机和调用方待验证。 | [S4](Sources.md#s4) [S7](Sources.md#s7) | 2026-11-28 |
| C | `www.privy.io` | privy.io | Privy | 认证和钱包合作方官网 | 高（合作与官网） | 是 | 待验证 | 否 | 否 | — | 法律页外链，主机无租户隔离证据。 | [S4](Sources.md#s4) | 2026-11-28 |
| C | `api.privy.io` | privy.io | Privy | 共享钱包与用户 API | 高（服务商端点） | 是 | 待验证 | 否 | 否 | — | 可供不同产品与服务端使用，App 直接使用待验证。 | [S4](Sources.md#s4) [S7](Sources.md#s7) | 2026-11-28 |
| C | `www.moonpay.com` | moonpay.com | MoonPay | 充值提现合作方官网 | 高（合作与官网） | 是 | 待验证 | 否 | 否 | — | 产品条款链接指向通用官网。实际 App 端入金和出金请求主机待验证。 | [S4](Sources.md#s4) | 2026-11-28 |
| C | `legal.raincards.xyz` | raincards.xyz | Rain | 持卡文件与电子签署告知页面 | 高（官方外链） | 是 | 待验证 | 否 | 否 | — | Ethena Pay 条款指向 Rain 法律门户，未证实主机为专属租户。 | [S4](Sources.md#s4) | 2026-11-28 |
| C | `api.avax.network` | avax.network | Avalanche | C-Chain 公共 RPC | 高（服务商端点） | 是 | 待验证 | 否 | 否 | — | 官方确认链的使用。公共 RPC 是否由 App 直接调用仍待验证。 | [S4](Sources.md#s4) [S7](Sources.md#s7) | 2026-11-28 |
| C | `us.i.posthog.com` | posthog.com | PostHog | 官网分析配置 | 中（公开脚本） | 是 | 待验证 | 否 | 否 | — | 网页 bundle 见分析主机，App 端使用和业务必要性待验证。 | [S5](Sources.md#s5) | 2026-11-28 |
| C | `o4505468958670848.ingest.sentry.io` | sentry.io | Sentry | 官网错误上报 | 中（公开脚本） | 第三方组织级，专属未证实 | 待验证 | 否 | 否 | — | 网页 bundle 见组织接收主机。未确定仅服务于 Pay 或用于移动端核心业务。 | [S5](Sources.md#s5) | 2026-11-28 |
| C | `docs.upshift.finance` | upshift.finance | Upshift | Earn+ 外部管理方文档 | 高（官方外链） | 是 | 待验证 | 否 | 否 | — | 官网 FAQ 外链可核验，收益数据接口和网络调用方待验证。 | [S4](Sources.md#s4) | 2026-11-28 |
| C | `www.steakhouse.financial` | steakhouse.financial | Steakhouse Financial | Earn+ 外部管理方官网 | 高（官方外链） | 是 | 待验证 | 否 | 否 | — | 官网 FAQ 外链可核验，收益数据接口和网络调用方待验证。 | [S4](Sources.md#s4) | 2026-11-28 |
| C | `wallet.chainnodes.dev` | chainnodes.dev | Chainnodes（第三方报告） | RPC 候选 | 低（第三方静态分析、DNS） | 可能共享 | 待验证 | 否 | 否 | — | Android 关联声明提供了一个 Chainnodes 命名的包标识。该主机可解析，但其 TLS 请求未完成，仍待确认请求关系和租户归属。 | [S10](Sources.md#s10) [S11](Sources.md#s11) | 2026-12-02 |
| C | `relay.link` | relay.link | Relay（第三方报告） | 跨链服务候选 | 低（第三方静态分析） | 是 | 待验证 | 否 | 否 | — | 静态字符串不足以判定调用阶段或必要性。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `assets.relay.link` | relay.link | Relay（第三方报告） | 跨链服务资产候选 | 低（第三方静态分析） | 是 | 待验证 | 否 | 否 | — | 第三方资源主机，缺乏请求与租户证据。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `layerzeroscan.com` | layerzeroscan.com | LayerZero Scan（第三方报告） | 跨链浏览器候选 | 低（第三方静态分析） | 是 | 待验证 | 否 | 否 | — | 公共浏览器，缺乏 App 请求证据。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `etherscan.io` | etherscan.io | Etherscan | 区块浏览器候选 | 低（与 App 的关联） | 是 | 待验证 | 否 | 否 | — | 公共浏览器。仅在第三方静态分析报告出现。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `eth.llamarpc.com` | llamarpc.com | LlamaRPC（第三方报告） | Ethereum 公共 RPC 候选 | 低（第三方静态分析） | 是 | 待验证 | 否 | 否 | — | 公共 RPC，未证实 App 实际选用。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `coin-images.coingecko.com` | coingecko.com | CoinGecko | 币种图标候选 | 低（第三方静态分析） | 是 | 待验证 | 否 | 否 | — | 共享图像资源，缺乏 App 调用证据。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `whappsflyer.com` | whappsflyer.com | AppsFlyer（第三方报告） | SDK 公共端点候选 | 低（第三方静态分析） | 是 | 待验证 | 否 | 否 | — | 安装包字符串线索。专属 OneLink 主机已单独核验。 | [S10](Sources.md#s10) | 2026-12-02 |
| C | `form.typeform.com` | typeform.com | Typeform | 官网活动报名表单 | 高（官方活动页链接） | 是 | 待验证 | 否 | 否 | — | 官网链接指向共享表单主机上的具体路径。分流该主机也会覆盖其他 Typeform 客户的表单。 | [S11](Sources.md#s11) | 2026-12-02 |
| C | `storage.ghost.io` | ghost.io | Ghost | 官网博客图片 | 高（官方 HTML） | 是 | 待验证 | 否 | 否 | — | 官方博客的图片位于共享资源主机。未见原生钱包业务依赖证据。 | [S11](Sources.md#s11) | 2026-12-02 |
| D | `ethenapay-api.co` | ethenapay-api.co | 包含 Ethena Pay 已确认子域 | API 命名空间根 | 中（DNS、CT、已确认子域） | 未知 | 待验证 | 否 | 否 | 待证后逐主机 `DOMAIN` | 根路径 404，存在通配证书与邮件基础设施子域。现有证据只支持特定主机。 | [S3](Sources.md#s3) [S6](Sources.md#s6) | 2026-11-28 |
| D | `ethenapay.com` | ethenapay.com | 未确认 | 名称相似的候选网站 | 低（DNS、CT 和第三方提及） | 未知 | 待验证 | 否 | 否 | 待证后 `DOMAIN` | 根路径脚本指向 `/lander`，跟进请求 403，未观察到跳往官方站。 | [S6](Sources.md#s6) | 2026-11-28 |
| D | `www.ethenapay.com` | ethenapay.com | 未确认 | 名称相似的候选网站 | 低（DNS、CT 和网页） | 未知 | 待验证 | 否 | 否 | 待证后 `DOMAIN` | 与根域相同的站内 `/lander` 跳转，缺乏官方归属证据。 | [S6](Sources.md#s6) | 2026-11-28 |
| D | `ethenapay.firebasestorage.app` | firebasestorage.app | Firebase（第三方报告） | 应用存储配置字符串 | 低（第三方静态分析、DNS） | 未确认 | 未确认 | 否 | 否 | 待证后 `DOMAIN` | 报告称来自配置文件。本次 DNS A 查询返回 NXDOMAIN。 | [S10](Sources.md#s10) | 2026-12-02 |
| E | `ethena.fi` | ethena.fi | Ethena Labs | 协议与品牌通用网站 | 高（官方） | 同组织多产品 | 未确认 | 否 | 否 | — | 整域分流会波及 DeFi、文档等其他业务。仅收录已证实的 Pay 主机。 | [S1](Sources.md#s1) | 2026-11-28 |
| E | `app.ethena.fi` | ethena.fi | Ethena Labs | Ethena DeFi 前端 | 高（官方） | 其他产品 | 未确认 | 否 | 否 | — | Ethena Labs 主站从 USDe 入口指向该主机。 | [S1](Sources.md#s1) | 2026-11-28 |
| E | `docs.ethena.fi` | ethena.fi | Ethena Labs | 通用协议文档 | 高（官方） | 同组织多产品 | 未确认 | 否 | 否 | — | 官方网站与 Pay 条款含背景文档链接。 | [S1](Sources.md#s1) [S4](Sources.md#s4) | 2026-11-28 |
| E | `claim.ethena.fi` | ethena.fi | Ethena Labs | 协议领取页面 | 高（Labs 主站链接） | 其他产品 | 未确认 | 否 | 否 | — | Labs 通用生态入口。 | [S1](Sources.md#s1) | 2026-11-28 |
| E | `whitelabel.ethena.fi` | ethena.fi | Ethena Labs | 白标产品入口 | 高（Labs 主站链接） | 其他产品 | 未确认 | 否 | 否 | — | Labs 白标业务。 | [S1](Sources.md#s1) | 2026-11-28 |
| E | `careers.ethena.fi` | ethena.fi | Ethena Labs | 招聘站 | 高（官方） | 同组织多产品 | 未确认 | 否 | 否 | — | 招聘内容可说明客服渠道，与 App 热路径无直接证据。 | [S1](Sources.md#s1) [S4](Sources.md#s4) | 2026-11-28 |
| E | `dev.pay.ethena.fi` | ethena.fi | 推定为 Ethena Pay 开发环境 | 开发子域 | 中（CT 与公开代码索引） | 未确认 | 未确认 | 否 | 否 | — | 无正式版业务证据。官网规则使用精确匹配以排除该子域。 | [S6](Sources.md#s6) | 2026-11-28 |
| E | `ethenapay.co` | ethenapay.co | Ethena Pay | 官方客服邮箱后缀 | 高（官网、MX） | 邮箱域专属 | 未确认 | 否 | 否 | — | 当前有客服邮件用途证据。公开 DNS 无 A 应答，HTTPS 请求未完成。 | [S1](Sources.md#s1) [S6](Sources.md#s6) | 2026-11-28 |
| E | `www.ethenapay.co` | ethenapay.co | 未确认 | 名称推导的候选网站 | 低（DNS 和 HTTPS 尝试） | 未知 | 未确认 | 否 | 否 | — | DNS A 查询返回 NXDOMAIN，缺乏公开使用证据。 | [S6](Sources.md#s6) | 2026-11-28 |
| E | `app.ethenapay.co` | ethenapay.co | Ethena Pay（应用标识） | iOS Bundle ID | 高（应用标识） | 不适用 | 未确认，DNS A 查询返回 NXDOMAIN | 否 | 否 | — | 官方 Apple 元数据与 Pinky 中均为应用标识。 | [S2](Sources.md#s2) [S8](Sources.md#s8) | 2026-11-28 |
| E | `email.mailgun.ethenapay.co` | ethenapay.co | 推定为 Ethena Pay 邮件基础设施 | 邮件跟踪或投递候选 | 低（CT） | 第三方托管待证 | 未确认 | 否 | 否 | — | CT 仅说明名称出现在证书记录，缺乏 App 业务证据。 | [S6](Sources.md#s6) | 2026-11-28 |
| E | `email.mailgun.ethenapay-api.co` | ethenapay-api.co | 推定为 Ethena Pay 邮件基础设施 | 邮件跟踪或投递候选 | 低（CT） | 第三方托管待证 | 未确认 | 否 | 否 | — | 名称和 CT 不足以推导 App 调用。 | [S6](Sources.md#s6) | 2026-11-28 |
| E | `email.mg.ethenapay-api.co` | ethenapay-api.co | 推定为 Ethena Pay 邮件基础设施 | 邮件跟踪或投递候选 | 低（CT） | 第三方托管待证 | 未确认 | 否 | 否 | — | 名称和 CT 不足以推导 App 调用。 | [S6](Sources.md#s6) | 2026-11-28 |
| E | `smtp.google.com` | google.com | Google | 客服邮箱 MX 目标 | 高（DNS MX） | 是 | 未确认 | 否 | 否 | — | 共享邮件服务器，MX 证据属于邮件投递。 | [S6](Sources.md#s6) | 2026-11-28 |
| E | `33fda6806b33f189.vercel-dns-012.com` | vercel-dns-012.com | Vercel | 官网 DNS CNAME 目标 | 高（DNS） | 第三方托管，专属未证实 | 未确认 | 否 | 否 | — | DNS 别名与客户端请求主机有不同用途。官网规则匹配请求中的官网域名。 | [S6](Sources.md#s6) | 2026-11-28 |
| E | `vercel.live` | vercel.live | Vercel | 官网脚本中的通用预览资源引用 | 中（公开脚本） | 是 | 未确认 | 否 | 否 | — | 共享平台预览，缺乏正式版 App 依赖证据。 | [S5](Sources.md#s5) | 2026-11-28 |
| E | `app.iron.xyz` | iron.xyz | MoonPay Enterprise / Iron | 企业管理后台 | 高（服务商文档） | 是 | 未确认 | 否 | 否 | — | 官方合作关系确认，后台入口由服务商声明为管理用途。 | [S4](Sources.md#s4) [S7](Sources.md#s7) | 2026-11-28 |
| E | `api.push.apple.com` | apple.com | Apple | APNs 服务端入口 | 高（Apple 文档） | 是 | 未确认 | 否 | 否 | — | 通用推送基础设施，不能按 Ethena Pay 归属。 | [S7](Sources.md#s7) | 2026-11-28 |
| E | `ether.fi` | ether.fi | Ether.fi | Ether.fi Cash 产品网站 | 高（官方） | 其他产品 | 不适用 | 否 | 否 | — | 老 E 卡所属产品，已排除。 | [S9](Sources.md#s9) | 2026-11-28 |
| E | `group.app.ethenapay.co` | ethenapay.co | Ethena Pay（疑似 App Group 标识） | 安装包标识字符串 | 低（第三方静态分析、DNS） | 不适用 | 未确认 | 否 | 否 | — | 格式与 App Group 标识相符，DNS A 查询返回 NXDOMAIN。 | [S10](Sources.md#s10) | 2026-12-02 |

## 匹配边界

两个核心主机和 OneLink 扩展主机均使用 `DOMAIN`。OneLink 扩展仅匹配 `ethenapay.onelink.me`。

- `DOMAIN-SUFFIX,ethena.fi` 会命中 Labs 官网和 DeFi 等业务，`DOMAIN-SUFFIX,pay.ethena.fi` 还会命中开发子域。
- `DOMAIN-SUFFIX,ethenapay-api.co` 会把邮件子域和未知用途纳入。当前证据指向具体钱包主机。
- `ethenapay.co` 有邮件用途证据，`app.ethenapay.co` 是应用标识。同名字符串需要独立的网络证据。
- 第三方条款、DNS 别名、通用 API、日志和公共 RPC 保持各自原有路由。
