# PPT 模板桥

使用者 的需求：做 PPT 时能直接进入模板站查看、借用优秀模板的版式、配色、图形和动态手法，而不是凭空设计。这个 skill 是 Muse 与模板站之间的桥，出口接 ppt-master。

## 能做到什么

1. **进站预览**：用 browser.search / browser.open 打开模板详情页，取预览图、页数、格式、授权说明。需要登录的站（Slidesgo、Canva、WPS 稻壳）走浏览器登录流程，使用者 登一次即可。
2. **做对比图**：挑 4-8 套候选，抓公开预览图拼成带编号、来源、授权提示的对比图，先给 使用者 选，不盲目下载。
3. **下载模板**：使用者 选定后，下载免费 PPTX 到云端工作区或同步到 Windows 本地 PPT模板库/，用 WPS 打开验证。动态模板（Morph/动画）必须在电脑端放映实测，手机预览不算数。
4. **拆解借用**：解析 PPTX 的版式结构、配色、字体、形状语言、动画时序，提炼成设计说明，喂给 ppt-master 按 使用者 个人风格规范重建为可编辑 PPTX。借骨架和手法，不原样搬运受版权保护的整套设计对外使用。
5. **单页图形移植**：PresentationGO 等单页图表模板，可按其授权（保留署名）把图形页拆进 使用者 的汇报，换成他的真实数据。

## 模板站分工

- 国内静态：OfficePLUS（正式稳重）、优品PPT（中文版式）、第一PPT（量大，仅学习参考禁商用）、WPS 稻壳免费区、Canva 可画（封面氛围）。
- 国外静态：SlidesCarnival（咨询骨架，全免费保留署名）、PresentationGO（单页图表，免费需署名）、Slidesgo（设计新，免费每月 3 次保留署名页）、微软官方模板。
- 动态：PlacePlate / MEGGYSTUDIO（Morph 样例免注册）、Slidesgo Animated、ClassPoint 动态手法教程、第一PPT 动态图表页。
- 详细清单见目标文件《优秀免费PPT模板清单-静态与动态.md》。

## 灵感站（使用者 已注册登录，2026-12-13 提供）

三站都是**灵感站，不是素材站**：只借构图、配色、版式手法，图不直接进正式 PPT。看中画面就借手法重做，或溯源原作者/原站拿授权版；真正下载用的图走 Unsplash/Pexels/Pixabay（免费商用）或 使用者 真实工作照片。

- **Pinterest**（pinterest.com）：全球视觉发现/收藏画板。图版权归创作者，官方帮助中心明示：使用站内图片须向版权持有人取得许可，平台不知道每张 Pin 的版权归谁。站内收藏分享可以，下载复用到 PPT 不行。用法：版式氛围、配色、封面构图灵感。检索词：`property management presentation`、`facility engineering dashboard`、`residential community night`、`elevator maintenance`、`energy saving infographic`。
- **Behance**（behance.net，Adobe）：设计师作品集。作者保留全部权利，Adobe 条款只给平台展示/推广许可与站内分享嵌入，不给下载商用；个别作品标 CC 或付费授权的按其标注。用法：提案级版式、品牌视觉、数据可视化手法，深读整套作品的骨架。检索词：`presentation design`、`annual report design`、`dashboard UI`、`architecture presentation`、`sustainability report`。
- **花瓣网**（huaban.com）：中文采集画板，灵感区是用户从全网采集的图，版权归原作者，采集不等于授权，不可直接商用；其商用素材频道（稿定系）标注授权的素材才可按协议下载使用，用前逐张核授权。用法：中文语境版式、海报构图、配色采集建画板。检索词：`物业汇报PPT`、`工程汇报版式`、`小区夜景`、`设备机房`、`节能降耗海报`、`年终汇报封面`。

分工：灵感三站定方向（构图/配色/骨架）→ 免费图库或真实照片落图 → ppt-master 按规范重建。账号是 使用者 本人的，不索取密码；需要登录态浏览时走浏览器已登录会话。

选图题材扩展（2026-12-13 定）：工程类、工控类、电气类都可以找。检索词按类（中文站用中文词，Pinterest/Behance 用英文词）：
- **工程类**：物业工程、机电设备、暖通空调、给排水、设备机房、维保巡检；`property engineering`、`MEP engineering`、`HVAC plant room`、`plumbing pump room`、`facility maintenance engineer`。
- **工控类**：楼宇自控、控制柜、传感器、监控大屏、自动化产线；`building automation BMS`、`PLC control panel`、`industrial control cabinet`、`sensor monitoring`、`SCADA dashboard UI`、`control room screens`。
- **电气类**：配电房、配电柜、变压器、电缆桥架、电气图纸、开关柜；`electrical substation`、`power distribution panel`、`transformer room`、`cable tray`、`electrical schematic drawing`、`switchgear`。
红线不变：免费授权且符合目标主题才落图，灵感站只借构图；工控/电气图涉及真实设备参数与图纸时只借氛围构图，不抄具体参数。

## 授权红线（不绕过）

- 不绕登录墙、付费墙、下载额度；Slidesgo 免费额度用完就等或换站。
- 署名要求照做：Slidesgo 保留署名页，SlidesCarnival/PresentationGO 保留 credits。
- 标注禁商用的模板（第一PPT、WPS 个人版等）只看版式灵感，不下载套用对外。
- 模板内照片、字体各有授权，成品换 使用者 的真实工作照片与常用字体。
- 真人正脸按个人规范：局部/剪影、留白、文图分离。

## 标准流程

1. 问清用途（汇报/提案/培训）、静态还是动态、页数与风格，默认按深蓝橙、气泡框、留白、图形一眼看懂筛选。
2. 搜候选并做对比图，使用者 选定再下载。
3. 下载后 WPS 实测：字体、动画、Morph、预览器兼容，逐页看。
4. 拆解成设计说明，与《使用者 个人 PPT 风格规范》对照，冲突处以规范为准。
5. ppt-master 重建成品，过 impeccable 审查与逐页验收再交付。
6. 用过的模板登记来源与授权，存 本地 PPT模板库/台账，避免重复下载与侵权。

## 与其他 AI 的关系

豆包、DeepSeek 聊天版装不了 skill 和插件，只能把本 skill 的规则打包成指令临时带上；Codex、WorkBuddy 是本地工具，可把本 skill 文件同步过去按流程执行。Muse 是大管家，负责选模板、验收和把关。
