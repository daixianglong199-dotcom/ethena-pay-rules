# 待验证域名与功能

截至 2026-12-02，有 4 个 D 类域名。C 类另有 21 个共享或第三方主机，其 App 调用同样尚未核验。完整条目和证据见 [域名审计](Domain-Audit.md)。

| 待验证域名 | 缺少的证据 |
| --- | --- |
| `ethenapay-api.co` | 需要根域的实际 App 请求或官方用途声明。现有 iOS 与条款证据指向 `wallet.ethenapay-api.co`。 |
| `ethenapay.com` | 需要官方归属、可验证的官方跳转或实际 App 请求。 |
| `www.ethenapay.com` | 同上，另需核验 `www` 主机的独立用途。 |
| `ethenapay.firebasestorage.app` | 第三方称在安装包中发现此字符串。当前 DNS 返回 NXDOMAIN，缺少线上用途及请求证据。 |

| 模块 | 已取得的公开证据 | 仍待验证 |
| --- | --- | --- |
| 冷启动、初始化、配置更新 | iOS 关联文件和官网静态资源可核验 | App 启动、配置与 App 资源请求主机 |
| 注册、登录、会话管理 | 官网和 App Store 描述邮箱注册、Passkey 与社交登录 | 登录、验证码、会话刷新及外部认证的实际请求 |
| Passkey、钱包认证 | 钱包主机公开 iOS `webcredentials`，官网和钱包主机均声明 Android 登录凭证关联。Privy 合作已确认 | 原生认证 API、服务端与 App 的主机边界、签名和钱包请求 |
| 用户账户、资产余额与收益 | 官网、FAQ、App Store 及 Earn+ 公告公布功能 | 账户、余额、Boost、Earn+ 数据 API 或第三方租户主机 |
| 卡片管理、交易记录及通知 | 持卡条款确认 Rain 管理关系及公共法律门户 | 绑卡、卡片设置、交易记录、通知和 Rain 专属主机 |
| 充值、提现与转账 | 条款披露 Iron 与 MoonPay 合作 | App 实际调用的入出金、银行服务、转账和报价主机 |
| 区块链 RPC、汇率与行情 | 官方发布说明和法律文件披露支持的网络，Avalanche 文档公布公共 RPC | App 直接调用的 RPC 和汇率主机，以及后端代查的范围 |
| 客服及帮助中心 | 官网 `/support`、`/faq` 和官方邮箱已核验，招聘页提及 Zendesk 等渠道 | App 内客服的实际网络主机或专用租户 |
| 静态资源与 CDN | 官网同主机静态脚本，Vercel DNS 别名及网页遥测配置 | App 资源、图片、配置下载及具体 CDN 主机 |
| KYC、第三方金融基础设施 | 官方披露 Sumsub、Privy、Iron、MoonPay、Rain 等合作 | SDK、租户域和 App 直连范围 |

[官网及发布说明](https://pay.ethena.fi/blog/introducing-ethena-pay) · [官方免责声明](https://pay.ethena.fi/disclaimers) · [持卡条款](https://pay.ethena.fi/card-terms) · [App Store](https://apps.apple.com/us/app/ethena-pay/id6763149705)

核心规则可直接订阅。若需补齐原生 App 覆盖，建议补一次 Loon 请求记录。优先覆盖冷启动、打开登录页、打开余额或卡片页面等日常访问。关闭 HTTPS 解密，仅保留主机名、连接状态、规则命中与操作阶段。省略完整 URL、请求头、凭证和个人资料。无需触发真实交易或提交 KYC。
