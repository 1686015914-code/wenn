# Wenn Visual Studio

独立摄影拼贴工具和可选的排版、调色工作流。直接使用拼贴工具无需任何 Skill、账号或联网服务。

## 照片拼贴

下载并在本地浏览器打开 [collage.html](collage.html)。选择底图与一至五张局部照片。选定编号后拖动拼片，切换到“移动片内照片”校准纹理。先对齐一端，旋转照片让另一端与底图衔接。可隐藏多余拼片。PNG 导出不含辅助框，底图长边上限 4096 像素。关闭页面前请导出。

## 按需选择 Skill

下载本目录后在目录内运行。安装脚本需要 Python 3.9+ 和 Git。第一条列出清单，第二条预览三个常用来源，最后一条才下载。可将 core 换成下表中的一个或多个名称。先查看上游说明和授权。

```sh
python select_skills.py
python select_skills.py core
python select_skills.py core --apply
```

core 包含 mono、zine、ricoh。脚本按固定版本下载到当前项目的 `.agents/skills/`，跳过已有同名目录。用 Codex 在本目录中打开项目即可按需调用。不会安装全局技能、执行下载的脚本或设置第三方服务。在使用之前检查上游内容，注意有些工作流会向外部服务传图。手动项目只提供入口。仓库中没有打包第三方源码或照片。

| 来源与选择名 | 用途和前提 |
| --- | --- |
| [mono](https://github.com/yanliudesign/mono-color-skill/tree/c8ff70597ddedcd65f21a0b528f6a70c35690b0a/) | 单色、双色印刷与网点排版 · MIT |
| [zine](https://github.com/gang-designer/gc-minimal-zine-poster-skill/tree/4cb0396ad4e834019f753b37e1c4f415f5e02026/) | 独立刊物风格的短句海报，默认竖构图 · MIT |
| [design](https://github.com/ArnavPuri/designskills/tree/a2196abf00ec9a2ef149b745fb74025ddd64fc6e/skills/graphic-design) | 字体、留白、配色、图文卡片和审稿等八个模块。生图后端可能需要密钥 · MIT |
| [canvas](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/canvas-design) | 静态海报与视觉构图，中文排版需另配中文字体 · Apache-2.0 |
| [magazine](https://github.com/nexu-io/open-design/tree/7f5c0c0d96313388847a0a3aa66a87b7fb6b020d/design-templates/magazine-poster) | 报纸式多栏长文。属于 OpenDesign 模板，手动参考 · 仓库 Apache-2.0 |
| [xhs](https://github.com/JimLiu/baoyu-skills/tree/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-xhs-images) | 多图拆分和统一风格，生图需可用后端 · MIT |
| [ricoh](https://github.com/leonyibo/ricoh-gr-filter/tree/680fcbfc912c63ac879a156f118b358d6a049ed1/) | 自然色调、反差和颗粒，需可用的修图工具 · 未核实授权，保留上游链接 |
| [imagegen](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.system/imagegen) | 旧版图像编辑说明。原仓库已标为弃用，优先使用当前环境的内置图片工具 · 手动参考 |
| [classic](https://github.com/Wyyyyuu/lightroom-style/tree/0dfe6649c439f28a4a9a037ee80016beb292f97c/lightroom-style) | 参考照调色，按原仓库安装 Lightroom Classic 插件及 Python 依赖 · 手动设置 · MIT |
| [portrait](https://github.com/dudachun/photo-cull-retouch/tree/59794649427c50bd98becbdaa300ae35f022b611/) | 本地选片，需另外安装上游依赖并有图像编辑能力 · 未核实授权，保留上游链接 |
| [lightroom](https://github.com/eamonboyle/computer-use-photo-editing-skills/tree/d6405d6dbc32db8d005e2146ea3591cec9a19a83/.agents/skills/lr-edit-session) | 桌面版 Lightroom 的五个操作模块，需桌面操作权限及 Lightroom · MIT |

## 可直接使用的制作说明

- 调色时先观察高光和肤色。保留原始结构和细节，只微调曝光、色温和颗粒。先试一张，再按各张曝光微调。
- 中文系列图先定一张母版。锁定画布、照片边界、色块占比、字体和行距。保留原文，以独立文本层排版。检查断句、行首标点和缺字。
- 拼贴按纹理走向选素材。用一块大图定重心，小片只连接末端。保留底图的空白区域。导出后缩小检查视线走向，再放大核对拼片边缘。
