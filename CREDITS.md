# 致谢与出处（Credits）

本仓库的规范、方法与两个技能为作者自有内容，按仓库根目录 `LICENSE` 的 MIT 许可证发布。
**该 MIT 许可证仅覆盖自有内容。** 本页所列第三方插件、skill、字体、模板站与素材，
权利归各自原作者，遵循各自许可证；本仓库对它们的引用方式逐项标注如下。
使用本仓库内容时，涉及第三方部分请同时遵守原许可证与原站授权条款。
许可证为 2026-12-13 核实结果，之后如有变化以原仓库/原站为准。

## 一、开源 skill 与仓库（借鉴手法 / 链接引用）

以下项目本仓库**未收录其代码与资产**（示例配图除外，见第三节），仅在文档中提及、
借鉴其手法或链接引用。需要使用请到原仓库获取，并遵守其许可证。

| 名称 | 作者 | 原仓库 | 许可证（核实） | 本仓使用方式 |
|---|---|---|---|---|
| zhouxing-ppt-skill（五套 HTML 演示主题：Steel 精钢 / Warm 暖意 / Overprint 叠印 / Assembly 构合 / Pinboard 共创） | ZhouXing-AI（昼星AI说） | https://github.com/ZhouXing-AI/zhouxing-ppt-skill | MIT | 借鉴主题版式与规矩提炼进规范；示例 PPTX 配图源自其 Pinboard 主题 SVG 原创配图（见第三节）；未收录其主题资产包与字体文件 |
| ppt-master | hugohe3（Hugo He） | https://github.com/hugohe3/ppt-master | MIT | 文档提及为主要制作工具；未收录代码 |
| guizang-ppt-skill（归藏） | op7418（歸藏） | https://github.com/op7418/guizang-ppt-skill | AGPL-3.0 | 版式灵感与对照提及；未收录代码。注意 AGPL 的传染性条款，二次分发其代码须同协议开源 |
| dashi-ppt-skill（Dashi PPT） | chuspeeism | https://github.com/chuspeeism/dashi-ppt-skill | AGPL-3.0 | 版式手法对照提及；未收录代码。注意 AGPL 条款 |
| CyberPPT | CyberPPT contributors（原仓库以作者发布为准） | https://github.com/crazyykhllc-bit/CyberPPT | MIT（本地副本 LICENSE 核实；原仓库归属以作者发布为准） | 咨询风版式对照提及；未收录代码 |
| frontend-slides | Zara Zhang（zarazhangrui） | https://github.com/zarazhangrui/frontend-slides | MIT | HTML 演示手法对照提及；未收录代码 |
| impeccable | pbakaus | https://github.com/pbakaus/impeccable | Apache-2.0 | 文档提及为交付前审查工具；未收录代码 |
| taste-skill | Leonxlnx | https://github.com/Leonxlnx/taste-skill | MIT | 设计方向参考提及；未收录代码 |
| harness-anything | FairladyZ625 | https://github.com/FairladyZ625/harness-anything | AGPL-3.0 | 技能沉淀方法参考提及；未收录代码。注意 AGPL 条款 |
| dsh-pptx-animation | player462 | https://github.com/player462/dsh-pptx-animation | MIT | `skills/wps_ppt_control/` 借鉴其动画注入手法后自写实现，未复制其代码 |
| ppt-motion-skill | hfz14263 | https://github.com/hfz14263/ppt-motion-skill | MIT | 同上，借鉴手法自写实现，未复制其代码 |
| cli-anything-wps（harness-anything 的 WPS CLI） | yb2460 | https://github.com/yb2460/harness-anything | MIT | 同上，借鉴 WPS COM 控制手法自写实现，未复制其代码 |

说明：`skills/wps_ppt_control/` 与 `skills/ppt_template_bridge/` 为作者自写技能，
前者的借鉴来源已在该文件头部标注；后者为作者原创流程，涉及的模板站见第四节。

## 二、字体（未收录字体文件）

示例 PPTX 指定了下列字体，但**字体文件未嵌入、未随仓分发**，使用者需自行到官方渠道安装。

| 字体 | 作者/版权 | 许可证 | 出处 |
|---|---|---|---|
| Glow Sans SC Compressed ExtraBold（未来荧黑） | Copyright (c) 2020 Celestial Phineas | SIL OFL 1.1 | 官方发布渠道；经 zhouxing-ppt-skill 的 THIRD-PARTY-NOTICES 核实 |
| Noto Sans SC | Copyright 2014-2021 Adobe（Noto 项目） | SIL OFL 1.1 | https://github.com/notofonts/noto-cjk |

OFL 允许免费商用与嵌入，但不得单独出售字体本身；再分发字体须附许可证。

## 三、示例文件中的第三方内容

- `examples/把提案摊开来谈-共创版.pptx` 与 `examples/HTML与PPT对比图.png`：
  其中的拼贴配图由 [zhouxing-ppt-skill](https://github.com/ZhouXing-AI/zhouxing-ppt-skill)
  Pinboard 共创主题的原创 SVG 配图渲染而来，该配图为原作者原创作品、按 MIT 发布
  （Copyright (c) 2026 昼星AI说）。在此保留其版权与许可声明，致谢原作者。
  除配图外，示例的文字、版式重建与动画为作者自有内容。
  出处仅标注于本仓库文档，幻灯片内不另加致谢页。
- 示例字体见第二节，未嵌入文件。

## 四、模板站与素材站（仅链接引用，未收录其模板与素材）

`docs/优秀免费PPT模板清单.md` 与 `skills/ppt_template_bridge/` 中提及的站点，
本仓库仅作链接与授权要点整理，**未收录任何站点的模板文件、图片或图标**。
各站授权以其官网最新条款为准，下表为整理时的要点摘要，使用前请自行核对。

| 站点 | 授权要点（以官网为准） |
|---|---|
| [OfficePLUS](https://www.officeplus.cn/PPT/template/) | 微软官方合作平台；免费用户有基础模板与素材限额 |
| [优品PPT](https://www.ypppt.com/) | 基本免费下载；商用前看站内版权说明 |
| [第一PPT](https://www.1ppt.com) | 素材标注仅供学习研究、禁止商用，只作灵感参考 |
| [51PPT模板网](http://www.51pptmoban.com/) | 免费但版权混杂，只作参考 |
| [PPT宝藏 / PPT超级市场 / 演界网](http://www.yanj.cn/) / [觅知网](https://www.51miz.com/ppt/) | 各站条款不同，多为会员或逐件授权，以官网为准 |
| WPS 稻壳儿免费区 | 以 WPS 客户端内授权说明为准；个人版素材注意商用限制 |
| Canva 可画 / Prezi | 免费账号可用基础模板与功能，素材授权以平台条款为准 |
| [Microsoft PowerPoint 官方模板](https://powerpoint.cloud.microsoft/create/en/templates/) | 微软官方模板，遵循微软服务条款 |
| Google Slides 官方主题 | 遵循 Google 服务条款 |
| [SlidesCarnival](https://www.slidescarnival.com) | 全免费，须保留署名/credits 页 |
| [PresentationGO](https://www.presentationgo.com) | 全免费，须署名 PresentationGO |
| [Slidesgo](https://slidesgo.com) | 免费账号每月限次下载，须保留署名页 |
| [SlidesMania](https://slidesmania.com/copyright-and-legal-information/) | 免费使用条件见其版权页 |
| [JustFreeSlide](https://justfreeslide.com/license/) | 标「100% Free」可商用免署名、不可转售分发；标「Personal Use」禁商用 |
| [SlideEgg](https://www.slideegg.com) | 免费需注册、有每日上限；免费档授权以账号页为准 |
| [SlideChef](https://slidechef.net/templates/) | 免费额度与署名要求以官网为准 |
| [FPPT](https://dev2.fppt.net/presentation-poster-templates/) | 以官网授权说明为准 |
| [PlacePlate](https://placeplate.com/blog/free-powerpoint-templates-2026/) / [MEGGYSTUDIO](https://meggystudio.com/blog/free-pitch-deck-template-powerpoint) / [PowerPoint School](https://powerpointschool.com/free-animated-powerpoint-presentation-template/) / [ClassPoint](https://www.classpoint.io/blog/animated-powerpoint-presentation-templates) | 免费 Morph/动态样例，下载与使用条件以各站页面为准，保留原作者标识 |
| 抖音创作者 昭昭努力绘图 / 36.5度°PPT | 学习参考：科研绘图图型与年终述职页型结构，克制借鉴样貌；作品版权归创作者，本仓不收录其图片与整套设计 |
| 抖音创作者 感觉鹿PPT / 城墙上的光 | 学习参考：层级渐变（透明度阶梯矩形）与三图折叠透视（三维旋转+映像）手法参数；作品版权归创作者，本仓不收录其图片与整套设计 |
| [Pinterest](https://www.pinterest.com/) | 灵感站：图版权归创作者，官方帮助中心明示使用须向版权持有人许可；只借构图配色，不下载进正式 PPT |
| [Behance](https://www.behance.net/)（Adobe） | 灵感站：作者保留全部权利，平台仅展示/推广许可；个别 CC/付费授权按作品标注，只借版式骨架 |
| [花瓣网](https://huaban.com/) | 灵感站：灵感区为用户采集图，采集不等于授权；商用素材频道标注授权者才可按协议用，逐张核 |
| [Unsplash](https://unsplash.com) / [Pexels](https://www.pexels.com/license/) / [Pixabay](https://pixabay.com) | 各自内容许可证：免费商用、免署名（细则与禁转售等限制见官网） |
| Openverse / Wikimedia Commons / [CC0图库 cc0.cn](https://www.qianzhifang.com/tools/cc0-tu-ku) | 逐图授权，优先选 CC0，逐项核对 |
| [unDraw](https://undraw.co/license) | 免费商用免署名；禁打包分发、禁建同类服务、禁 AI 训练 |
| [Flaticon](https://flaticon.io/faq) | 免费须署名作者与 Flaticon，免费仅 PNG |
| Storyset | 免费须可见署名加链接，有每日上限 |
| Iconfont（阿里） | 逐图标授权，多数可商用、部分须署名；品牌 logo 禁商用 |

## 五、原则

- 借骨架与手法，不原样搬运受版权保护的整套设计对外使用。
- 要署名的保留署名；标注禁商用的只作学习参考；不绕登录墙、付费墙与下载额度。
- 发现本页有遗漏或错误，欢迎提 issue 指正，作者会及时补正。
