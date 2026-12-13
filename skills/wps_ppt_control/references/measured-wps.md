# 实测的 WPS 实测记录（2026-12-13）

环境：WPS 12.1.0.29690，Python
`C:\Users\Lenovo\anaconda3\python.exe` 3.13.9，pywin32 与 python-pptx 1.0.2 已装，
无需另装。测试文件 wps-motion-test.pptx（4 页）、wps-font-test.pptx。

## 动画注入
- 自写 pptx_motion.py 注入 fade/wipe，COM 读回条数正确（3/2），
  EffectType fade=10、wipe=22，Timing.Duration 与写入一致（0.8/0.7/0.6s）。
- TriggerType 读回均为 2（withPrevious 口径），与写入的点击组语义不完全对应，
  条数与效果类型可信，触发语义以放映实测为准。
- 切换 EntryEffect：fade=3849，push 横向=3853，Morph byObject=3954，与枚举表一致。
- 放映截帧（计划任务交互桌面）：push 推入正常；afterPrev 自动淡入正常。

## Morph（推翻仓库说法）
- dsh-pptx-animation 称 WPS 降级 fade，**实测不成立**：实测的 WPS 真 Morph，
  中途帧方块位置移动、颜色苔绿→稻草黄补间、旋转补间，!! 同名配对生效。
- WPS 另存副本后 p159:morph 与动画 preset 均保留（往返不丢）。

## 字体
- Glow Sans SC Compressed ExtraBold（OFL，fsType=0）从 GitHub 官方 release
  下载装到用户字体目录 + HKCU 注册表，免管理员；隧道传 20MB 字体极慢，
  改电脑走系统代理直下 GitHub（58MB zip 约 37 秒）。
- **字体名必须写全名** "Glow Sans SC Compressed ExtraBold" 才渲染；
  写家族名 "Glow Sans SC Compressed" 或 "Glow Sans SC"（即使 bold=True）
  WPS 回退宋体。COM 读回全名显示为「未来荧黑 Compressed ExtraBold」。
- Noto Sans SC 电脑已有（多字重），正文可直接用。
- 字体嵌入未验证成功：SaveAs(path, 24, True) 后包内无 ppt/fonts，
  WPS COM 的 EmbedFonts 参数可能被忽略。使用者电脑已装字体，他看没问题；
  发给别人前需另测 WPS 界面「将字体嵌入文件」选项或 PowerPoint 嵌入。

## COM 坑
- EffectId 属性不存在，用 EffectType。
- SlideShowSettings.Run() 返回对象无 Exit 方法（PowerPoint 有），
  收尾用 view.Exit()/关文档/Quit，截帧脚本异常不影响已截图。
- SSH 会话 ImageGrab 截屏失败；计划任务在交互桌面跑可截，跑完删任务。
- COM 输出中文需 PYTHONIOENCODING=utf-8，否则 GBK 乱码。
- pres.Fonts 可读（含 Embedded 标志），形状字体 Font.Name/Size 可读。
