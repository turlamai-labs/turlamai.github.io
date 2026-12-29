# TurLamAI 产品组合——先打磨交付，再考虑收费

[English](PORTFOLIO.md) · **简体中文**

**决策版本：2026-11-25-portfolio-revision。** 修订 2026-11-23-payback-delist 决策：MoveBit 保留商业化及收窄后的 macOS + Windows 范围；Taskly、Booklight、PodLens 由 rivet 线改为 glaze 线；Fulcrum 保持 quality-first，定位三平台旗舰。

**决策版本：2026-12-02-fileboundary-internal。** 修订当前规则：FileBoundary 以仅内部产品加入产品组合——所有者自用的 Windows 安全研究工具（透明文件加密韧性：加密状态清单、经验证的离线恢复、对抗性研究）。不售卖、不对外分发、无商业工作流；其密钥与更新通道与其他产品一样纳入家族密钥仓管理。

**决策版本：2026-12-02-pitboard-paid-journal。** 修订当前规则：Pitboard 由社区免费工具组移入出版发行组，重新分类为托管付费周刊（¥199/年、单 SKU、支付宝 Vibe Pay 网页一次性收款、手动续订）。授权依据为 pitboard 仓库的 [`2026-12-paid-journal-1`](https://github.com/turlamai-labs/pitboard/blob/main/AGENTS.md) 决策（取代其 2026-10 免费阅读授权）；上线门禁以该仓 ROADMAP 为准。

**决策版本：2026-12-25-burin-portfolio。** 修订产品表：Burin 以新增的「开发者工具」分组加入产品组合，属于质量与交付优先的开发者工具。它是基于 Glaze 技术线、内核用 Racket 写成的跨平台可扩展文本编辑器，学习 Emacs 与 Vim 的精髓而不背其历史包袱。当前处于技术验证阶段（按键延迟验证，[burin#1](https://github.com/turlamai-labs/burin/issues/1)），尚无发布版本，也没有商业化计划；与其他产品走同一条产品流水线。

**决策版本：2026-12-25-fileboundary-product。** 反转 `2026-12-02-fileboundary-internal`：FileBoundary 退出「内部工具」，按普通产品对外。它是 Windows 上把被企业透明加密（minifilter DLP 驱动）锁住的存量文件还原成明文的工具——识别哪些文件被加密、用用户自己已持有的密钥材料离线解密、逐文件与原件比对。在用户自有机器上个人免费使用，没有商业化计划。仓库的研究不变式仍然有效，但作用范围改为研究材料（真实样本、密钥材料、恢复产物、绕过工具），不再是产品本身。安装包是有的：每个带 tag 的版本都在 GitHub Releases 发布 MSI 与便携 zip（当前 v0.8.9，校验值见 `SHA256SUMS.txt`；MSI 尚无 Authenticode 签名，首次运行会有 SmartScreen 提示），CLI 仍从源码运行；成熟度以产品 README 为准，门户卡片挂下载入口。

**决策版本：2026-12-25-lemma-portfolio。** 修订产品表与通用基础库清单：Lemma 以质量优先的库加入产品组合——用地道的 Racket 写的算法与数据结构库，每个公开函数都带契约、写明的不变式、复杂度和真实执行的示例，并由属性测试检验不变式。它是独立的产品而不是教学仓库：定位是在文档与 API 质量上超越促成它的参照物（README 中点名的 TheAlgorithms/C），而不是比算法数量，并且绝不翻译其 GPL-3.0 代码。当前处于预览阶段，只通过 Racket 包目录分发，尚无发布版本，也没有商业化计划；与其他产品走同一条产品流水线。

**决策版本：2026-12-25-troupe-homepages。** 修订产品表：Troupe 以质量优先的开发者工具加入产品组合——自托管的长期运行 AI 智能体团队（Racket Core，Glaze 桌面壳、浏览器、CLI 与 MCP）；项目骨架阶段，尚无发布，不商业化。Troupe、Jig、Burin 补上 `jrtx.site` 主页、门户卡片与 family.json 登记（此前只登记、没有站点）。库不配主页：文档放在仓库里（双语 README 与包文档），门户用 GitHub 链接列出。已有主页的库保留，新建的库不再建主页。

**决策版本：2026-12-25-automotive-stack-products。** 修订产品表与主页规则：Chassis、Powertrain、Casting、Dispatch 以 Apache-2.0 开源产品的身份加入汽车工程组，按所有者决定迁到 `turlamai-labs` 并公开。Chassis 是 MCU 基础软件栈（C99），Powertrain 是对应的 SoC 基础软件栈（C）；Casting 为 Chassis 做配置，Dispatch 是 OTA 与远程诊断后端（两者均为 Racket）。四者都处于阶段 1，只有主机测试，没有商业化计划；它们的价值在于被用于量产并收回反馈。它们是“库不配主页”规则的明确例外：各自都有 `jrtx.site` 主页、门户卡片和 family.json 登记。

**决策版本：2026-12-26-machining-portfolio。** 修订上一条：Machining 以同样的条件加入同一分组——迁到 `turlamai-labs`，以 Apache-2.0 公开，配主页、门户卡片和 family.json 登记。它是 Powertrain 的配置与接口代码生成器（Racket），并为 Dispatch 分发的软件包签名；处于阶段 3，只有主机测试，没有商业化计划。

**决策版本：2026-12-29-anvil-rosetta-ledger-yardstick。** 修订产品表与通用基础库清单：四个公开的 MIT 仓库以质量优先的参考代码加入产品组合，均处于骨架或预览阶段，尚无发布，也没有商业化计划。Anvil 是用 C 写的双 profile 教学操作系统——面向 Cortex-M4 的抢占式 RTOS（以 FreeRTOS 与 AUTOSAR OS 的名字提供）和面向 Cortex-A7 的 Unix 风格内核（用户态、进程、文件与 POSIX 子集）——同一棵源码树、同一套 HAL，由 Racket 工具构建，CI 在 QEMU 下启动两个 profile；它是家族裸机 C 的参考目标。Rosetta 用 Racket 实现 C 与 Scheme，让读者从一个显式的小实现里看清每种语言如何运作（Scheme 解释器已完成，C 前端已能分词）。Ledger 是用 Racket 写的、面向阅读的关系数据库——分槽页、缓冲池、B+ 树、预写日志、事务——接口与 `racket/db` 兼容（分槽页已完成）。Yardstick 是家族据以衡量的规范与仓库模板，只有文档。四者都不配主页：文档就是双语 README 与仓库内文档，门户的基础库区链接到 GitHub。
**决策版本：2026-12-27-troupe-first-release。** 修订产品表：Troupe 发布首个版本。v0.1.0 为预发布（家族首发一律预发布），带 macOS（Apple Silicon）、Windows x64 与 Linux x64 安装包——dmg、msi、AppImage、deb、rpm、flatpak 与压缩包，附 SHA256SUMS 与签名的更新清单——产品从项目骨架进入开发预览，门户卡片改为下载入口。不构建 Intel 版 macOS 与 Linux arm64；不商业化。

## 当前规则

**Publy、MoveBit、Pitboard 保留商业化开发计划**（Pitboard 于 2026-12-02 加入）。三者各自验证一条商业路径；Publy 与 MoveBit 在各自收费决策落地前不上购买入口，Pitboard 的定价已由其仓库决策授权：

- **Publy** —— 托管发布服务，收费门禁已有定义。
- **MoveBit** —— 桌面商业产品，先跑通 macOS 桌面付费流程。
- **Pitboard** —— 托管付费周刊，¥199/年、单 SKU、支付宝 Vibe Pay 网页一次性收款 + 手动续订（仓库决策 [`2026-12-paid-journal-1`](https://github.com/turlamai-labs/pitboard/blob/main/AGENTS.md)）。

其余产品均处于“质量与交付优先”的开发阶段：不做购买入口、结账、试用到期限制、收费功能隔离、订阅计划或产品级 Permit/Commerce 集成；也不再把未来 Pro 作为当前功能或发布任务。先把可用性、安装更新、数据恢复、隐私和可访问性做好。

这**不表示承诺所有未来版本永久免费**。Publy、MoveBit、Pitboard 之外任何产品若未来要收费，必须在确实可用、经过验证之后，由维护者重新明确决定。旧目标价格、权益模型和收费任务均不再生效，不得向用户展示历史目标价格。

**法律边界：** 本决策不自动更改任何仓库的 `LICENSE` 或 BUSL 条款，也不撤回已授予的源码权利。更新签名、发行认证、发布者身份、自带模型密钥属于安全与发行范畴，不等同于商业权益，不得误删安全机制。

## 产品与公开展示

| 分类 | 产品 | 当前原则 |
| --- | --- | --- |
| 日常工具 | Taskly、Fulcrum、MoveBit、Patchbay、Netsmith、Iris、FileBoundary | 完成桌面交互、恢复与真实用户流程；MoveBit 正进入商业化且平台范围收窄，见下方「已发布的变更」 |
| 开发者工具 | Troupe、Burin、Lemma、Anvil、Rosetta、Ledger、Yardstick | Troupe：共用一个 Racket Core 的自托管长期运行 AI 智能体团队（桌面、浏览器、CLI、MCP）；开发预览阶段，v0.1.0 预发布带 macOS（Apple Silicon）、Windows、Linux x64 安装包，不商业化。Burin：基于 Racket 内核的跨平台可扩展编辑器（Glaze 线）；技术验证阶段，尚无发布，不商业化。Lemma：用地道的 Racket 写的算法库；预览阶段，经 Racket 包目录分发，不商业化。Anvil：用 C 写的双 profile 教学操作系统（Cortex-M4 的 RTOS、Cortex-A7 的 Unix 风格内核），CI 在 QEMU 下验证；RTOS 线 M4、Unix 线 M9 已完成，尚未在任何开发板验证，无发布，不商业化。Rosetta：用 Racket 实现 C 与 Scheme；骨架阶段，无发布，不商业化。Ledger：用 Racket 写的关系数据库；骨架阶段，无发布，不商业化。Yardstick：家族的文档与代码规范及仓库模板；只有文档，不商业化 |
| 阅读学习 | Booklight、PodLens、HackDigest、**Amber** | 阅读/听读、BYOK 隐私、缓存与恢复，不做付费托管 Pro。Amber：经典博客与文章的归档阅读站，第一个合集是已冻结的王垠博客存档 |
| 汽车工程 | Autarx、Crucible、Vernier、Jig、gPTP Studio、Bitsmith、Canal、Chassis、Powertrain、Casting、Dispatch、Machining | 正确性、真实环境/硬件验证、工程可靠性，不接商业授权。Chassis、Powertrain、Casting、Dispatch、Machining 是 Apache-2.0 开源的车端软件栈（MCU、SoC、配置、更新后端） |
| 社区与免费工具 | Threadly、SyncPilot | 免费社区工具，真实标注状态，不设付费门禁 |
| 出版发行 | **Publy**、**Pitboard** | 商业化例外：Publy 以其收费决策门禁与事项为准；Pitboard 为付费汽车行业周刊，以仓库决策 `2026-12-paid-journal-1` 为准 |
| 书籍 | Racket 编程入门、AI 时代的基本功、从电路到原理图、从受力到结构件、界面设计的基本功、从电流到转矩 | 用 Folio 构建的免费在线书；写作走书籍流水线；聚焦内容、来源和维护，不将内容收费隔离 |

Bitsmith 是**早期直接开发的产品**，尚无验证过的安装包，不能把设计稿当成已发布安装包。Canal 的 **P1 观测环与 P2 仿真核心已实测交付**——虚拟总线引擎、DBC 全链、四视图工作台（trace/信号图/适配器/仿真）、记录回放、无头 CLI、SocketCAN 腿（CI 真 vcan 内核实测）与 restbus 静默控制加刺激写路径均带实测证据（真机验收 8 k msg/s），尚无安装包，诊断栈随后。Vernier 的 **P0 标定闭环已实测交付**——A2L 解析、XCP 编解码与主站、带工作页/参考页/Flash 与 DAQ 的虚拟 ECU、工作台首屏、真实 WebView 验收脚本与 CLI/MCP agent 面；尚无真实 ECU 传输与安装包。Netsmith 是**交付了首个用例的项目骨架**——引擎用例表、带 CLI 与三平台契约测试的 TCP 端口扫描；文件服务、端点、主机网络工具与抓包在计划中，尚无安装包。Jig 是**已交付首个切片的项目骨架**——一张基于 Code Composer Studio 的操作表（工具发现、无界面编译、烧录、调试会话、读内存），CLI 与 MCP 入口由它生成，另有首个切片的桌面窗口；尚无安装包。Iris 是**开发预览**——一个屏幕截图引擎（显示器、窗口、区域或整桌面的 PNG，附精确像素坐标），后面接 CLI 与 MCP 服务器，Windows 可用并已有首个桌面宿主；macOS 规划中，尚无安装包。FileBoundary 是**开发预览**——同一个 Racket 引擎支撑只读加密文件清点、用密钥离线解密与逐字节校验，由 Windows 桌面宿主和从源码运行的 CLI 调用；桌面宿主每个带 tag 的版本都发布 MSI 与便携包，CLI 本身尚无独立打包。没有真实可验证发行资产的产品不能挂“立即下载”。各产品仓库负责平台、成熟度、隐私、反馈、发布证据；总主页只负责准确索引。

## 平台与线路变更——已发布（2026-11-19 决策，2026-11-23 落地）

- **MoveBit** 已收窄为 macOS + Windows（删 Linux，[movebit#169](https://github.com/turlamai-labs/movebit/issues/169)），并进入商业化：桌面商业产品，先跑通 macOS 付费流程（自身收费决策待定）。重置版本 `v0.1.0` 仅含 macOS arm64/x64 + Windows x64 资产；门户卡片现声明 macOS + Windows。
- **Fulcrum** 保持 quality-first、三桌面平台（macOS / Windows / Linux）全支持——家族唯一三端同支持的产品，三端广度即其身份；稳定的三端体验仍是未解挑战。
- **Taskly / Booklight / PodLens** 已由 rivet 线改为 glaze 线：引擎、schema、数据格式保留，UI 为 glaze 载体上的单一 Web 实现（[taskly#141](https://github.com/turlamai-labs/taskly/issues/141)、[booklight#75](https://github.com/turlamai-labs/booklight/issues/75)、[podlens#63](https://github.com/turlamai-labs/podlens/issues/63)）。三者均已发布重置版本：Taskly `v0.1.0`、Booklight `v0.1.0`、PodLens `v0.1.1`——均含 macOS arm64/x64、Windows x64、Linux x64/arm64 资产与签名更新 feed。
- 门户平台声明与「立即下载」CTA 仅在各自重置版本实际发布后更新（「没有真实可验证发行资产不能挂下载」全程生效）。门户卡片现将 Taskly / Booklight / PodLens 标为 Glaze，MoveBit 标为 macOS + Windows。

## 通用基础库

Rivet、Glaze、Keel、Loom、Folio 与协议/工具库仍是基础设施。Lemma 是独立的 MIT 库，不依赖它们，也不被它们使用。Anvil、Rosetta、Ledger 与 Yardstick 是同样条款的独立 MIT 仓库。Permit、Commerce 保留为可复用开源库，也可服务 Publy 与 Pitboard，但停止向其他产品铺设商业授权。维护现有开源许可、加密验证、安全测试和兼容性，不得破坏 Publy 所依赖的实际接口。

**主页规则：** 每个产品和每本书都有 `<名称>.jrtx.site` 主页、family.json 登记、DNS 记录和门户卡片，夜间巡检报告缺项。库不配主页——文档就是仓库里的双语 README 与包文档，门户的基础库区链接到 GitHub。已有主页的库（Rivet、Glaze、Keel、Loom、Permit、Commerce、Folio、Lemma、Crucible、Autarx、gPTP Studio）保留；库只有在成为产品并写进上表决策后才配主页。

## 全产品交付门禁

1. **首次成功：** 用户能够在真实产品中完成一个明确任务。
2. **交互质量：** 三平台声称支持的部分要验证键盘、可访问性、错误与取消。
3. **安全与数据：** 保存位置、备份恢复、密钥保护、隐私和非默认遥测。
4. **安装与更新：** 真实安装包、干净安装、验签、升级失败与回滚证据。
5. **公开页面：** 中英 README、产品主页、jrtx.site 总入口互相一致，不夸大、不断链。

相关规则见[产品交付标准](docs/PRODUCT-STANDARD.md)、[公开展示规范](docs/PUBLIC-PRESENTATION.zh-CN.md)和[产品目录](README.zh-CN.md)。文档采用不代表功能已经完成。

## 落地

- Publy、MoveBit、Pitboard 之外产品的纯商业化 Issue 按 **not planned** 关闭，保留历史审计记录。
- 同时含真实产品质量事项的 Issue 改成质量任务，不丢失有效技术工作。
- 移除 Publy、MoveBit、Pitboard 之外产品 README 和官网中的旧定价、试用、购买、Pro 宣传。
- 不删除实际的代码签名、源码许可条件或 Publy 依赖的基础库。
- Publy 商业实施以[自身收费决策](https://github.com/turlamai-labs/publy/blob/main/PRICING.zh-CN.md)为准。


2026-12-25 站长决定：Amber（原 InkVault / yinwang-archive）恢复为活跃产品，定位为经典博客与文章的归档阅读站。王垠合集保持冻结、不再抓取，历史资料的留存须尊重原作者版权、更正和下架请求；新合集须经 owner 确认来源与版权说明后才采集。
