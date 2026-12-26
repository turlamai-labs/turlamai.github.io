# TurLamAI

**TurLamAI · 图兰智** — [jrtx.site](https://jrtx.site) 是作者的个人主页，集中介绍本人、软件与书籍作品，以及包括个人博客在内的创作平台。做实用的软件，把复杂的技术讲明白。

[软件与基础库](https://jrtx.site/software/) · [书籍](https://jrtx.site/books/) · [个人博客](https://jrtx.site/blog/)

[English](README.md) · **中文**

---

## 产品入口

多数应用仍为开发预览；实际发布平台、安装、数据与帮助见各自主页和中英文使用指南。

| 产品 | 用途 |
|---|---|
| [Taskly](https://taskly.jrtx.site/) | 用清单、快速录入和定时提醒管理本地待办。 |
| [Fulcrum](https://fulcrum.jrtx.site/) | 在一个原生命令窗口中启动应用、搜索并使用键盘工具。 |
| [Booklight](https://booklight.jrtx.site/) | 阅读 PDF 和 EPUB、添加批注，并可选使用自己的 AI 服务处理文档。 |
| [gPTP Studio](https://gptp-studio.jrtx.site/) | 在 Linux 工作站上观察和调试 gPTP / IEEE 802.1AS。 |
| [Autarx](https://autarx.jrtx.site/) | 在实施经审阅的变更前，检查、比较并追踪 AUTOSAR 交付数据。 |
| [Crucible](https://crucible.jrtx.site/) | 用确定性引擎、CLI/MCP 和原生桌面宿主验证声明式 ECU 烧录计划。 |
| [Vernier](https://vernier.jrtx.site/) | 按 A2L 描述通过 XCP 在线标定 ECU：在工作页改值、实时采集测量量、核对后烧写进 Flash。 |
| [Chassis](https://chassis.jrtx.site/) | 开源的 MCU 车规基础软件栈（C99）：CAN、LIN、以太网、诊断、存储、信息安全与安全刷写。 |
| [Powertrain](https://powertrain.jrtx.site/) | 开源的 SoC 车规基础软件栈（C）：运行管理、SOME/IP、进程间通信、存储、诊断、信息安全与 OTA。 |
| [Casting](https://casting.jrtx.site/) | 校验一份文本 ECU 配置，为 Chassis 生成可读的 C 配置文件；命令行、Racket 与 MCP 调用同一张操作表。 |
| [Dispatch](https://dispatch.jrtx.site/) | 在一个车规后端里分批灰度发布签名的软件包，并转发 SOVD 远程诊断。 |
| [Machining](https://machining.jrtx.site/) | 校验一份应用配置，生成 Powertrain 的 C 配置文件与服务接口代码，并为 Dispatch 签名软件包。 |
| [Netsmith](https://netsmith.jrtx.site/) | 调试网线另一头的设备：TFTP / FTP 文件服务、TCP / UDP 端点、网卡与端口查询、端口扫描与抓包；目前端口扫描可用。 |
| [Iris](https://iris.jrtx.site/) | 给人和 agent 用的屏幕截图：列出显示器和窗口，按窗口、显示器、区域或整个桌面截成带精确坐标的 PNG；Windows 可用。 |
| [HackDigest](https://hackdigest.jrtx.site/) | 通过按需标题翻译、文章摘要和讨论总结阅读 Hacker News。 |
| [Amber](https://amber.jrtx.site/) | 经典博客与文章的归档阅读站，第一个合集是王垠博客的历史存档。 |
| [Jig](https://jig.jrtx.site/) | 用一张操作表驱动 CCS、IAR 和 Keil：在命令行或 MCP 里构建、烧写、附着目标和读取内存。 |
| [Canal](https://canal.jrtx.site/) | 观测并仿真 CAN 总线：trace、信号、适配器与 restbus 刺激集中在一个工作台。 |
| [Troupe](https://troupe.jrtx.site/) | 自托管的长期运行 AI 智能体团队，按计划工作并互相交接。 |
| [Burin](https://burin.jrtx.site/) | 核心写在 Racket 里、用 Racket 写扩展的跨平台文本编辑器。 |
| [Publy](https://publy.jrtx.site/) | 将 Markdown 转为微信公众号文章草稿与图片卡片，提供本地预览和自托管投递服务。 |
| [PodLens](https://podlens.jrtx.site/) | 收听播客，并可用自己的模型密钥生成逐句转写、翻译和总结。 |
| [MoveBit](https://movebit.jrtx.site/) | 配置工作休息与喝水提醒，并查看本地活动历史。 |
| [Threadly](https://threadly.jrtx.site/) | 在原生桌面窗口中阅读和搜索 Racket 社区论坛。 |
| [SyncPilot](https://syncpilot.jrtx.site/) | 在 Linux 桌面窗口中管理官方 Resilio Sync 守护进程。 |
| [Bitsmith](https://bitsmith.jrtx.site/) | HEX、S19、BIN 固件镜像解析/编辑原型，尚无正式安装包。 |
| [FileBoundary](https://fileboundary.jrtx.site/) | 把被企业透明加密锁住的文件拿回来：识别哪些文件被加密、用自己的密钥材料离线解密、逐文件与原件比对；Windows，尚无安装包。 |

[书籍](https://jrtx.site/books/) — 完整的中文技术书籍目录，包含已上线和正在创作的作品。

[关于与隐私](docs/ABOUT.zh-CN.md)。中文书站和第三方归档保留原文语言。

## 特性

- **中英双语** — 完整的中 / 英文切换，自动识别浏览器语言
- **明暗主题** — 跟随系统偏好，可手动切换，跨次访问保持记忆
- **按用途展示产品** — 日常效率、阅读、工程与社区分别组织，写作和开发基础库独立分区
- **统一设计变量** — 字体、间距、明暗对比一致，无需引入第三方样式服务
- **零依赖** — 纯手写 HTML/CSS 加一层极简 vanilla-JS 国际化，无需构建
- **响应式** — 从桌面到移动端布局自适应

## 技术栈

| 层 | 选型 |
|----|------|
| 结构 | 手写 HTML5 |
| 样式 | 原生 CSS，基于 CSS 自定义属性（明 / 暗主题） |
| 脚本 | 原生 JS — 国际化、主题切换、localStorage 持久化 |
| 字体 | 自托管可变字体（Inter）——不用 Google Fonts |
| 托管 | GitHub Pages + 自定义域名（`jrtx.site`） |

## 快速开始

### 1. 克隆

```bash
git clone https://github.com/turlamai-labs/turlamai.github.io.git
cd turlamai.github.io
```

### 2. 运行

无需构建或安装依赖。直接打开 `index.html`，或用 Python 启动本地静态服务：

```bash
python -m http.server 8000
```

然后访问 http://localhost:8000。

## 项目结构

```
turlamai.github.io/
├── index.html              主页 — 标记、内联 i18n 文案、主题与语言逻辑
├── CNAME                   GitHub Pages 自定义域名（jrtx.site）
├── README.md               英文说明
├── README.zh-CN.md         中文说明（本文件）
└── assets/
    ├── css/
    │   └── main.css        设计系统：变量、布局、组件、主题
    └── img/
        └── wechat-qr.jpg   微信公众号二维码（向中文访客展示）
```

## 自定义域名

`CNAME` 将 GitHub Pages 指向 `jrtx.site`。需在 DNS 服务商添加指向 GitHub Pages IP 的 A 记录：

```
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

## 维护导航

产品投入和商业分类以 [PORTFOLIO.md](PORTFOLIO.zh-CN.md) 为准。[交付标准](docs/PRODUCT-STANDARD.md)和[主页规划](docs/HOME-PAGE-PLAN.md)将架构与产品工作路由到实际负责的仓库。

发行账号、暂缓采购时机、签名边界与每个产品的初始渠道候选见[发行规范](docs/DISTRIBUTION.zh-CN.md) · [English policy](docs/DISTRIBUTION.md)。这是维护决策，不表示已经上架商店或完成生产签名验证。

文档语言：[中文规范](docs/DOCUMENTATION-LANGUAGES.zh-CN.md) · [English policy](docs/DOCUMENTATION-LANGUAGES.md)。组合策略：[简体中文](PORTFOLIO.zh-CN.md) · [English](PORTFOLIO.md)。


## 官网、文档与截图保鲜

[公开展示规范](docs/PUBLIC-PRESENTATION.zh-CN.md)定义了产品主页、中英文 README、用户手册与真实发布信息的统一核对方式，避免依赖截图教程，并规定截图来源、版本和随软件更新的复查规则。[English](docs/PUBLIC-PRESENTATION.md)。进度由[全产品文档 Issue #5](https://github.com/turlamai-labs/turlamai.github.io/issues/5)追踪；规范落地不代表全部站点已验收。

Racket 基础库采用独立的[包 README / Scribble / 测试规范](docs/RACKET-PACKAGE-STANDARD.zh-CN.md)（[English](docs/RACKET-PACKAGE-STANDARD.md)），由 [Issue #7](https://github.com/turlamai-labs/turlamai.github.io/issues/7) 跟踪；基础库**不需要产品式官网**。
