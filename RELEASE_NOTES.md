## Elona+ Custom-GX 简体中文版 2.32.1.2

基于 [Elona+ Custom-GX 2.32.1.2](https://github.com/JianmengYu/ElonaPlusCustom-GX) 的简体中文整合包。

### 怎么用

1. 解压到任意目录（路径别带特殊字符）
2. **右键 `install_font.bat` → 以管理员身份运行**（安装汉化字体，只需一次）
3. 双击 `elonapluscgx.exe` 开始游戏

### 这一版翻译了什么

- 界面/菜单/系统提示（23,919 条映射）
- NPC 对话、书籍、告示板、帮助
- 开场剧情字幕（1,614 行）
- 物品、技能、怪物描述

### 已知问题

- 开场的**免责声明**是 Windows 消息框，用系统字体，里面有少量错字（`免费`→`兔读` 之类）。点确定后进入游戏，正文和菜单正常。
- 极少数生僻词可能有形近字替换错误，欢迎开 issue 指出。

### 字体

`ElonaCN5.otf` 是思源黑体 SC 的子集（5,056 个码位），SIL Open Font License 1.1，可自由分发。

### 版权

游戏本体版权归 Noa（Elona）、Ano（Elona+）、AnnaBannana/BloodyShade 等（Custom）、Ruin0x11/JianmengYu（Custom-GX）。
### 制作说明

本汉化的**译文和工程实现由 AI 完成**（DeepSeek 驱动的编码助手），人类负责版本选择、方向取舍和效果验收。

- 译文：47,745 条字符串走 DeepSeek API 批量机翻，术语表约束
- 工程：槽位字形方案、HSP 编译链、PE 图标修补，均为 AI 逐步调试完成
- 因此译文属「机翻 + 术语表」水平，发现生硬或错译欢迎开 issue
