# Hex6 视频视觉语言

用于个人视频、Vlog 与 Remotion MG。静态封面、开场、章节、信息小标题和片尾承担不同任务，共用字标、黑白橙灰配色、得意黑与 Hex6 Sans。

## 三种视觉动作

- **折角定位**：从字标的斜切和摄影取景边缘提取开放折角，指出文字起点。只画必要的一段，不把整块文字包成标签。
- **斜切揭示**：橙色游标先行，主标题从斜边后出现；强调“进入一个新主题”。不逐字弹跳，也不拆散固定字标。
- **路径连接**：短直线经一次斜向转折连接主题、编号或署名。装饰服务于信息顺序，停留阶段保持稳定。

开场可以鲜明，信息小标题应轻。不能把同一段大标题动画缩小后套到全部层级。

## 层级与节奏

基准 1920 × 1080、30 fps；实际动作按秒定义，再按目标 fps 换算为帧。当前为横屏模板，竖屏需要重新构图。

| 用途 | Remotion 组件 | 基准字号 | 入场 / 停留 / 退场 |
| --- | --- | --- | --- |
| 封面 | `Hex6Cover` | 180 px | 静态；标题在居中安全区 |
| 主标题 | `Hex6Title` | 178 px | 1.05 / 2.2 / 0.42 s |
| 章节 | `Hex6Chapter` | 148 px | 0.72 / 1.8 / 0.32 s |
| 信息小标题 | `Hex6Label` | 72 px | 0.42 / 3.1 / 0.26 s |
| 片尾 | `Hex6Outro` | 132 px | 0.85 / 2.2 / 0.4 s |

字号会随长文案适配，不水平挤压字形；建议主标题每行 6–10 个汉字，信息小标题写短句。得意黑也可用于英文和混排；Hex6 Sans 用在品牌感更强的英文与编号。固定 Hex6 字标始终复用 SVG。

所有角色由 `templates/motion-system.json` 描述；`motion/artwork.js` 是网页、静态样张与 Remotion 共用的逐帧画面逻辑。图形与动画只依赖帧位置和传入参数，不使用随机数、CSS 动画或真实时钟。入场用 quartic-out，退场用 cubic-in；完整播放后，网页回到停留帧以便检查。

## 用途与背景独立选择

先选封面、主标题、章节、信息小标题或片尾署名，再选择背景。五种用途都支持实拍叠加、透明叠字、深色 MG 和浅色 MG；没有哪一种标题必须切到黑场或白场。网页的照片仅用于检查效果，不是组件必须携带的底图。

- **实拍叠加**：在已有镜头上呈现标题与图形，不改变角色的动作。网页可切换普通与明亮实拍检查可读性。
- **透明叠字**：只保留文字、线条与字标。在 Remotion 中放在自己的视频层之上；网页棋盘格仅用于检查透明区域。
- **纯色 MG**：显式选择 `background="dark"` 或 `background="paper"`，使用同一套构图与动作。深色背景配 `theme="paper"`，浅色背景配 `theme="ink"`。

## 可读性与实拍叠加

1. 先找不遮住人脸、主体和关键动作的位置。信息小标题默认左下，但留出底部字幕区，也提供左上、右下位置。
2. 根据局部背景选择暖白字或探索黑字。明亮画面优先深字，暗画面优先浅字；网页提供明暗场景检查。
3. 必要时开启 1.4 个设计单位的极细反色轮廓，保护文字边缘，不做粗重描边。它不修改字体源文件。
4. 标题或片尾确实需要时，可通过 `dim` 对整帧均匀压暗，最高 0.35，默认 0。它不是跟随文字的局部底板。
5. 不使用粒子、模糊、扩散阴影、柔影光晕、厚重底板或纸带贴纸。文字与线条保持直接、清楚的矢量形态。

五个 Remotion 组件默认背景均为透明，方便叠在自己的镜头上；Studio 的五个示例显式选择 `background="photo"` 展示实拍效果，可通过参数改为 `transparent`、`dark` 或 `paper`。单独设置浅色背景时，组件会自动选择深字；显式传入 `theme` 则以该配色为准。

## 一屏的主次

- 主标题出现时，只保留少量辅助信息。
- 章节可以独立呈现，也可直接叠在镜头上。不要遮住必须保留的字幕。
- 信息小标题是补充，不代替字幕；同屏冲突时先移动或减少装饰。
- 片尾可留在原镜头上，以短句和字标收住，不强制切黑。左上折角与标题保持一致的 60 px 构图间隔，竖线随标题高度收住；辅助文字与字标下方不加框线。
- 封面的重要文字留在居中区域。参考线不属于实际作品；检查 4:3 居中裁切时文字是否仍完整。

## 文件与复用

- 网页：视觉手册的“主题与章节”“信息与署名”“组合规范”三页；独立预览源码在 `platforms/web/site/motion-preview.html`，“组合规范”页可直接打开。
- 参数：`templates/motion-system.json`。
- 画面与动作：`motion/artwork.js`；网页播放器与控件在 `platforms/web/site/motion.js`、`platforms/web/site/motion.css`。
- Remotion：`remotion/Hex6Motion.js`、`remotion/Compositions.js`，接入步骤见 [Remotion 使用说明](../remotion/README.md)。
- 可移植的定格样张：`assets/motion/stills/`，字体已转轮廓，所需图片和字标已内嵌；信息小标题与片尾样张背景透明。
- 下载套件：`assets/motion/Hex6-Motion.zip`，包含网页预览、Remotion 接入源码、参数、样张及必要资产。

网页可以逐帧检查并重播；它不直接导出视频。Remotion 接入源码需在目标视频项目中使用，不要求在 VI 阅读器里安装 React 或 Remotion。依赖版本跟随目标项目，`@remotion/fonts` 与该项目的 Remotion 版本保持匹配。

## 参考与边界

分层与编排参考 [Carbon Motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview) 和 [Choreography](https://www.carbondesignsystem.com/building-blocks/foundations/motion/choreography) 中按信息用途组织动效的原则；本项目的斜切、路径和折角来自 Hex6 自身字形与主题，不照搬 Carbon 的网格路径。

Remotion 接口依据官方的 [useCurrentFrame](https://www.remotion.dev/docs/use-current-frame)、[useVideoConfig](https://www.remotion.dev/docs/use-video-config)、[staticFile](https://www.remotion.dev/docs/staticfile) 与 [loadFont](https://www.remotion.dev/docs/fonts-api/load-font)。字体和图像加载会等待完成后再允许渲染。
