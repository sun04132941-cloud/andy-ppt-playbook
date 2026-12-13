---
name: wps_ppt_control
description: 控制 使用者电脑上的 WPS 演示（KWPP.Application COM）：打开/读回字体、标题、动画、切换，放映截帧验证；给 PPTX 注入原生动画与切换（含 Morph 平滑）；字体安装与嵌入。做 PPT 动画、Morph、WPS 设置、字体落地、放映验证时用。
metadata:
  version: 1.0.0
  learned: 2026-12-13
---

# WPS 演示控制与 PPTX 动画

2026-12-13 学习沉淀。借鉴来源（出处详见仓库根目录 CREDITS.md）：
[player462/dsh-pptx-animation](https://github.com/player462/dsh-pptx-animation)（MIT）、
[hfz14263/ppt-motion-skill](https://github.com/hfz14263/ppt-motion-skill)（MIT）、
[yb2460/harness-anything](https://github.com/yb2460/harness-anything) 的 cli-anything-wps（MIT），
只借鉴手法、自己实现（scripts/pptx_motion.py），未复制上述仓库代码，并在 实测的 WPS 12.1 上实测。
实测结论与 references/measured-wps.md 为准，与仓库说法冲突时信实测。

## 两条路线

1. **文件层（云端做）**：python-pptx 建版面 + pptx_motion.py 注入动画/切换 XML。
   动画层与版面层分离，注入只改 slide XML 的 timing/transition，不动几何。
2. **WPS 层（使用者电脑）**：COM 控制真 WPS 打开、读回、放映、另存。
   Python 用 `C:\Users\Lenovo\anaconda3\python.exe`（3.13.9，pywin32 与 python-pptx 已装）。
   SSH 走隧道规矩（AGENTS.md）；COM 路径一律绝对路径；输出加 `PYTHONIOENCODING=utf-8` 防中文乱码。

## 动画注入（scripts/pptx_motion.py）

```python
from pptx_motion import add_animations, set_transition
add_animations(slide, [
    {"spid": shape.shape_id, "effect": "fade", "trigger": "onClick", "dur": 700},
    {"spid": s2.shape_id, "effect": "wipe", "trigger": "afterPrev", "dur": 600, "delay": 150},
])
set_transition(slide, "fade", 600)   # fade/push/wipe/morph/none
```

- 效果：appear/fade/wipe/blinds/dissolve/fadeOut（animEffect filter 家族）。
  preset 三元组：fade(10,entr,0)、wipe(22,entr,4)、appear(1,entr,0)、fly(2)、zoom(23)。
- 触发：onClick 开新点击组；withPrev 并入上一组同时播；afterPrev 自动播。
  一页 ≤4 组，一组一个论点单元；单条 0.3–2s；终态与静态一致，不用动画藏内容。
- **元素顺序是命门**：p:sld 子元素必须 cSld → clrMapOvr → transition → timing，
  顺序错 WPS/PowerPoint 静默忽略甚至报损坏。模块已按序插入，不要绕开。
- Morph 与入场动画互斥：配对元素加了入场，跨页连续性消失。Morph 页不加页内动画。
- 同一形状入场+强调叠加可能被往返保存吃掉，慎用。

## 切换与 Morph

- 切换写在**被进入的那页**。fade=EntryEffect 3849，push 横向=3853，Morph byObject=3954。
- Morph XML：mc:AlternateContent 包 p159:morph option="byObject"，Fallback 是 fade。
  命名空间 p159=`http://schemas.microsoft.com/office/powerpoint/2015/09/main`，
  p14=`http://schemas.microsoft.com/office/powerpoint/2010/main`（p14:dur 毫秒时长）。
- Morph 配对：相邻两页同名形状，名字加 `!!` 前缀强制配对；位置/尺寸/旋转/颜色都可补间；
  两页须有真实差异；空占位符会让 Morph 失效。
- **实测的 WPS 实测支持真 Morph**（2026-12-13 放映截帧：方块中途位置/颜色/旋转都在补间），
  不是仓库说的降级 fade。WPS 另存后 p159:morph 保留。仍保留 fade Fallback 兜底旧版本。

## WPS COM 控制

```python
import win32com.client
app = win32com.client.DispatchEx("KWPP.Application")  # 演示；文字 KWPS，表格 KET
app.Visible = True
pres = app.Presentations.Open(r"C:\path\to\xxx.pptx")
slide = pres.Slides(1)
slide.SlideShowTransition.EntryEffect      # 切换类型读回
seq = slide.TimeLine.MainSequence          # 动画序列
seq.Count; seq(1).EffectType; seq(1).Timing.Duration; seq(1).Timing.TriggerType; seq(1).Shape.Name
pres.Fonts                                 # 字体集合，Font.Embedded 读嵌入状态
shp.TextFrame.TextRange.Font.Name          # 形状字体读回
pres.SaveAs(path, 24, True)                # 24=pptx，第三参 EmbedFonts 嵌字体；PDF=32
```

- **进程纪律**：DispatchEx 起新实例，只关自己打开的文档，自己起的实例才 Quit。
  禁止 taskkill、禁止杀全部 WPS/PowerPoint 进程（会丢 使用者未保存文档）——
  harness-anything 的默认 taskkill 不要学。
- 每项 COM 属性 try/except 探活；读不到回退 XML 计数并在报告标明。
- MainSequence.Count 与 XML preset 数口径可能不同，只做往返同口径对比。
- 保存后校验文件存在且大小>0（WPS SaveAs 可能静默失败）。
- 文本框：WordWrap=True、四边距清零；多行垂直居中 WPS 算错，顶对齐手动下移；
  Font.Bold 赋 False 部分版本抛异常；表格用形状拼（AddTable 边框不稳）；颜色 BGR 整数。
- 放映截帧：SSH 会话截不到屏（screen grab failed），要用计划任务在交互桌面跑
  （schtasks /create + /run，跑完删任务）。WPS 的 SlideShow Run 对象没有 Exit 方法，
  用 view.Exit() 或关演示文稿；截帧脚本收尾异常不影响已截的图。

## 字体

- 标题展示字体优先 OFL 可商用（如 Glow Sans SC Compressed ExtraBold，fsType=0 可嵌入）。
  woff2 用 fontTools 转 otf/ttf 后装到 使用者电脑用户字体目录
  `%LOCALAPPDATA%\Microsoft\Windows\Fonts` 并写注册表
  `HKCU\Software\Microsoft\Windows NT\CurrentVersion\Fonts`，免管理员。
- PPTX 里字体名写**全名**（如 "Glow Sans SC Compressed ExtraBold"），latin 与 ea 都设。
  只写家族名 WPS 会回退宋体（2026-12-13 实测），COM 读回全名显示中文名「未来荧黑…」。
- 嵌入优先让 WPS 自己嵌（SaveAs EmbedFonts），不手写 fntdata（载荷格式有争议）。
  系统字体（雅黑等）WPS 可能不嵌；装了的展示字体实测嵌入情况见 references。
- 查 fsType：0=可安装嵌入，2=限制，4=仅预览打印，8=可编辑。限制级字体不嵌。

## 验证三层（缺一不可）

1. XML 结构：顺序、单例、spid 有效、preset 三元组齐。
2. COM 读回：EntryEffect、动画条数/EffectType/时长、字体名；往返另存后不丢。
3. 放映截帧人眼看：方向、顺序、Morph 是否真变形。EntryEffect 对 ≠ 渲染对。
