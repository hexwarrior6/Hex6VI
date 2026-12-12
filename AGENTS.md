# Hex6 VI · AI 使用指南

## 这个项目是什么

这是 Hex6 的个人视觉系统与可复用资产库，适用于网站、文章、摄影水印、视频包装、动画、封面与壁纸。网页是规范的展示和预览入口，A4 是手册的阅读版式；制作其他作品时，按目标媒介调整尺寸与构图。

用户要求“按 Hex6 VI 来做”时，沿用本项目的标识、色彩、字体选用和视觉气质，并使用实际资产文件。用户当前明确要求优先；未要求重新设计时，保留已确认的字标与字体。

## 开始前读什么

1. `README.md`：目录结构、使用方式和现有能力。
2. `docs/USAGE.md`：首次调用、按用途选资产、目标项目与示例的边界。
3. `tokens/brand.json`：颜色、字体、标识路径与动态参数的统一配置。
4. `assets/fonts/README.md`：按内容和氛围选字体的规则。
5. `.impeccable.md`：视觉气质、排版方向与已确认的设计约定。
6. 视频与 MG 任务读 `docs/MOTION.md` 和 `remotion/README.md`；根据任务读取下表中的模板和资产。修改字体构造时再读 `assets/fonts/DESIGN.md`。

设计前查看相关 SVG、字体样张或网页的实际效果，不只凭文件名推断风格。若本任务无法读取仓库或必要资产，说明缺少的访问条件，不声称已完整套用。

## 视觉规则

- 气质：探索、好奇、个人成长；表达鲜明，版面克制，有明确层级和留白。
- 配色：以 `tokens/brand.json#colors` 为准。黑与暖白承载内容，橙色强调焦点，山岩灰辅助层级。真实照片可以保留自己的色彩，不必全部改成黑白橙。
- 网页与工具界面：表面色、分割线与细线边框从黑、暖白和山岩灰衍生，优先用留白与细线区分层级，不使用厚重扩散阴影或大面积模糊；探索橙只用于主操作与关键状态，并保证文字可读对比度。
- 字标：直接复用 SVG，等比缩放，根据背景选深底、浅底或单色版本。不要用字体重新打出“Hex6”代替固定字标，不拉伸、不随意改路径或加描边。
- 应用图标：独立网站、工具站与 App 按自身功能单独设计简洁的 Favicon / App Icon，只延续 Hex6 配色与克制几何气质；SVG 优先纯色几何块或基于 `24×24` `viewBox` 的 `2` 均匀线宽描边（范围 `1.75–2`，推荐 `2`），统一使用 `stroke-linecap="butt"` 与 `stroke-linejoin="miter"`（平头端点 + 锐利直角/切角），不混用圆头与多种粗细；带深色圆角底板时统一使用 `#080B0C` 与 `rx="5.5"`，主体图形控制在中心约 `13×13`–`14×14` 区域（四边保留 `4.5–5` 单位留白），保证 `16×16` 小尺寸清晰。制作 Android `108dp` Adaptive Icon 前景矢量时，由于系统会裁切中心 `72dp` 区域显示，需将 `24×24` 图形居中缩放约 `0.62` 倍（而非撑满 `66dp` 安全区），确保最终桌面图标在各平台保持一致的视觉大小、留白与线条粗细。`Hex6` 字标仅用于品牌署名（如 `By Hex6`）或个人工具归属标识，不替代应用自身图标。
- 留白：沿用手册中的安全距离原则，检查小尺寸和复杂背景下的辨识度。各媒介的边距、字号与构图可调整，不机械复制网页像素值。
- 动态：按 `templates/motion-system.json` 的五个角色和 `docs/MOTION.md` 选择层级；用途与背景独立，五种角色都可实拍叠加、透明输出或纯色 MG。Remotion 组件默认透明。网页和 Remotion 复用逐帧逻辑，网页遵循减少动态效果偏好；不使用粒子、模糊、扩散阴影或硬底板。配置中的 proposed 状态表示可调整的默认方案，不是必须停止工作的审批关卡。

## 字体怎么选

按内容和氛围选用，不按中文、英文硬性分工：

| 场景 | 字体 |
| --- | --- |
| 中文、英文或混排标题；日常、轻松的封面与短句 | 得意黑 / Smiley Sans |
| 强调 Hex6 品牌个性的英文封面、视频标题、章节编号与署名 | Hex6 Sans Regular |
| 长篇正文、说明、操作界面 | 清晰的系统字体 |

同一个标题尽量使用一套字体。得意黑的英文字形可以正常使用；Hex6 Sans 是另一种可选的品牌表达，并非所有英文都必须用它。网页当前默认值不限制其他设计的选择。无需恢复钉钉进步体或其他对照字体。

Hex6 Sans 只保留 Regular（400）。不要伪造其他字重、额外倾斜或恢复实验版本。未要求修改字体时，保持现有字形、字距与字体文件。它仅覆盖当前样张和配置标明的字符；不要假设它支持中文或任意扩展字符。网页与工具站的页面主标题、品牌标题仍按上述约定选用 `Smiley Sans` 或 `Hex6 Sans Regular`（复制 WOFF2 引入）；界面内部的正文、按钮、表单、列表与用户输入区使用系统字体栈，不将 `Hex6 Sans` 用于用户输入或动态多语言文本。

## 到哪里取资产

所有路径相对于本仓库根目录；具体配置优先于本文的导航说明。

| 用途 | 文件或目录 |
| --- | --- |
| 深色背景字标 | `assets/marks/wordmark.svg` |
| 浅色背景字标 | `assets/marks/wordmark-dark.svg` |
| 单色字标 | `assets/marks/wordmark-mono-light.svg`、`assets/marks/wordmark-mono-dark.svg` |
| 个人符号 | `assets/marks/signature.svg` |
| 得意黑 | `assets/fonts/smiley-sans/`（TTF、WOFF2） |
| Hex6 Sans Regular | `assets/fonts/hex6-sans/`（TTF、WOFF2、字体包） |
| 完整英文字体样张 | `assets/fonts/hex6-sans/specimen.svg` |
| 摄影水印 | `templates/watermark.json`、`assets/lockups/`、`platforms/web/site/watermark.js`、`platforms/web/site/photo-card.js` |
| 文章封面 | `templates/article-cover.json`、`assets/templates/article-cover.svg` |
| 视频、MG 与透明叠字 | `templates/motion-system.json`、`motion/artwork.js`、`remotion/Hex6Motion.js` |
| 原始视觉方向与字体手稿 | `assets/reference/` |

原始生成图中的头像、插画、壁纸是视觉参考，不是已经拆分好的成品资产。示例照片来自 Picsum，不是用户的摄影作品。字体原始授权和来源随源文件保存，无需把这些过程说明铺进作品页面。

## Web 目录边界

- `platforms/web/site/` 放 Web 手册及其浏览器入口、预览和导出工具。已经定稿且适合在浏览器体验的 Hex6 版式，优先加到手册已有的对应章节，例如摄影照片卡和独立动效预览。
- 各端组件库独立维护。Web 组件源码、示例和测试由 Hex6WebUI 维护。手册从 npm 锁定 `@hexwarrior6/web-ui` 的确切版本，其他网站直接安装该包。
- `platforms/web/components/` 仅保留生成的 `tokens.css` 和同步到 `cut-frost/` 的运行文件。设计值在 `tokens/` 修改后运行 `npm run assets:ui`。升级组件时按 README 更新依赖和锁文件，运行 `npm run assets:ui-web` 同步文件并重建离线 ZIP，再运行 `npm run check:ui-web` 和 `npm run check`。不要直接修改生成或同步的文件。
- 字标、字体、静态样张及授权留在 `assets/`，共享设计值留在 `tokens/`，跨用途规格留在 `templates/`。跨端逐帧渲染留在 `motion/artwork.js`，Web 预览直接调用；Flutter 和 SwiftUI 的展示在各自的 App 中验证。
- 每种版式或预览保留一个维护入口。手册直接引用共享源文件，下载包由脚本从同一源码生成。已有一份满足展示与复用需求时，直接链接或导入。

## 调用与修改边界

- 在其他仓库执行时，请显式读取本文件；外部目录的 `AGENTS.md` 不保证被自动发现。首次调用可使用 `docs/USAGE.md` 的任务示例。
- VI 手册是阅读与预览入口，`studio/` 是 Remotion 示例宿主；二者都不是必须照搬的成片或版式。按本次任务选择需要的部分，不为静态设计安装视频依赖。
- 文案、布局、尺寸、时长和背景可以在目标作品中调整；固定 Logo 与字体不随新作品重做。JSON 中的版本按资产独立维护。文章封面 JSON 是规格说明，当前不直接驱动生成器。
- 修改动画核心用 `motion/artwork.js`；网页播放器与 Remotion 接入层分别在 `platforms/web/site/motion.js`、`remotion/Hex6Motion.js`。`studio/src/Root.tsx` 与 `remotion/Compositions.js` 是两个宿主的示例注册，参数可因作品不同而不同。
- `studio/public/hex6/` 与 `studio/dist/` 是生成目录，不作为源资产编辑。维护共享 VI 后，按 README 重建受影响的样张和下载包；普通新作品不重建字体。

## 制作与交付

- 先明确本次内容、目标媒介、尺寸和输出格式。能从请求推断的细节自行决定，关键缺项再问。
- 优先复用现有资产和模板；新作品按内容重新组织构图，保持共同视觉语言。
- 在其他项目中使用时，读取本仓库作为参考，按需把资产复制到目标项目并保留必要来源文件；不要依赖本机绝对路径或修改源仓库。仅在本次任务要求维护 VI 时更新这里的配置或资产。
- 本仓库交付文件保持整洁：不加入临时对照、审批提示、实验稿或个人过程笔记；需要的源文件、可复用模板与正式产物应清晰分开。
- 检查实际渲染或导出效果，包括字体是否真的加载、字形是否缺失、文字是否溢出、水印是否清晰、比例是否正确。不能渲染时明确说明未验证的部分。
- 修改网页前读 `package.json`；本项目使用原生 HTML、CSS、JS，`npm start` 启动本地服务器，默认端口 4173，已有服务可直接复用。代码检查用 `npm run check`。
- 仅在修改字体或其构建流程时运行 `scripts/check-fonts.py`，按 README 使用已有 Python 环境；不为一般设计任务重建字体。
- 完成时说明产物位置、使用的字体和资产、实际验证情况。发布、外发及其他项目的 Git 操作遵循该任务授权。
