# Elona+ Custom-GX 简体中文汉化

把 [Elona+ Custom-GX](https://github.com/JianmengYu/ElonaPlusCustom-GX) **2.32.1.2** 翻成简体中文的开源项目。
仓库里有译文、字形方案、构建脚本和文档，**不含游戏本体**。

> 游戏本体（Elona / Elona+ / Custom-GX 的 exe 与素材）版权归原作者，请从上游获取；
> 想直接开玩的，见下方 **Release 整合包**。

---

## 关于本项目的制作

**译文与工程实现由 AI 完成，人类负责决策与验收。**

| 工作 | 谁做的 |
|---|---|
| 译文（47,745 条字符串、50 万字符） | AI（DeepSeek），按术语表与上下文统一译名 |
| 字形方案（槽位 + 自定义字体） | AI |
| 提取 / 编码 / 编译 / 修图标工具链 | AI |
| 排版调试、踩坑排查（CRLF、字体缓存、图标截断） | AI |
| 版本选择、方向取舍、效果验收 | 人类 |

说明：翻译走 DeepSeek API 批量机翻，再人工把控名词一致性；
工程部分（HSP 编译、槽位字体、PE 图标修补）是在对话中由 AI 逐步试错完成的。
所以译文质量属于「机翻 + 术语表约束」水平，发现生硬或错译欢迎开 issue。

---

## 1. 现在做到哪一步

| 部分 | 覆盖量 | 状态 |
|---|---|---|
| 界面 / 菜单 / 系统提示 | 23,919 条映射（`lang()` + 字面量） | ✅ |
| NPC 对话（17 个城镇） | 34 个对话块 | ✅ |
| 书籍 | 33 本 | ✅ |
| 告示板 | 25 面 | ✅ |
| F1 帮助 | 18 段 | ✅ |
| 开场剧情字幕 | 1,614 行 | ✅ |
| 物品 / 技能 / 怪物描述 | 13,280 + 10,791 + 23,674 条 | ✅ |
| 名词表（种族/称号/物品名） | 389 + 265 行 | ✅ |
| `dialog` 消息框 | 25 处 | ⚠️ 有错字，见第 5 节 |

翻译总量 **47,745 条字符串、约 50 万字符**。

---

## 2. Release 整合包

不想自己编译的，下载 Release 里的 `ElonaPlusGX-Chs-2.32.1.2.zip`（82MB）：

```
解压 → 右键 install_font.bat「以管理员身份运行」→ 双击 elonapluscgx.exe
```

包里内容：

| 文件 | 说明 |
|---|---|
| `elonapluscgx.exe` | 中文版主程序（2.32.1.2，16MB） |
| `data/ graphic/ sound/ map/` | 游戏资源 |
| `ElonaCN5.otf` | 汉化字体（思源黑体子集，OFL，2.3MB） |
| `install_font.bat` | 一键装字体（需管理员） |
| `README.txt` | 玩家说明 |

不含存档、不含个人配置。

---

## 3. 字体：为什么需要额外装一个

Elona 用 HSP 3.4 引擎，只认 **Shift-JIS**。常用简体字里约 1,200 个不在 JIS 字库里
（你、们、这、说、爱、龙…），直接写会乱码。

本项目的做法：

1. 从 JIS 二级汉字区挑出正文用不到的码位当「槽位」
2. 用 fontTools 把简体字形塞进这些槽位
3. 译文按「简体字 → 槽位码位」编码成 CP932
4. 游戏按 SJIS 解码 → 查槽位 → 渲染出简体字形

所以**必须安装配套字体**，否则槽位会显示成原生的日文汉字（`免费`→`兔读`）。

| 用途 | 字体 | 授权 |
|---|---|---|
| Release 包 / 再分发 | `ElonaCN5.otf`（思源黑体 SC 子集，5,056 码位） | SIL OFL 1.1 ✅ |
| 本地自用（可不发） | `ElonaCN4.ttf`（macOS 冬青黑体） | 不可再分发 |

两套字体**共用同一份槽位映射**（`data/slotmap.json`），切换只需改 `config.txt`：

```ini
font1.  "ElonaCN5"    ; 发布包 / 可分发
font1.  "ElonaCN4"    ; 本地自用
```

---

## 4. 自己构建

需要：LLVM-MinGW（`i686-w64-mingw32-gcc`）、HSP 3.4 SDK（`hspcmp.dll` / `hrsprt` / `common/`）、Wine。

```bash
# 1. 编译 32 位宿主（一次性）
i686-w64-mingw32-gcc -O2 -o hbuild.exe tools/hbuild.c

# 2. 生成槽位字体与映射
python3 tools/slotfont.py data/charset.txt

# 3. 译文写回源码
python3 tools/apply_all.py
python3 tools/apply_scene.py
python3 tools/fix_dialog.py

# 4. 编译（Wine 里跑 hspcmp.dll）
wine hbuild.exe "<HSP SDK 路径>" "<GX 源码目录>"

# 5. 修补图标（HSP 打包器会写坏 48×48 图标）
python3 tools/patch_icon.py
```

构建细节与踩坑记录见 [docs/how-it-works.md](docs/how-it-works.md)。

---

## 5. 已知问题

**① `dialog` 消息框里的错字（未解决）**

开场免责声明里 `免费` 显示成 `兔读`、`为` 显示成 `僮`。

原因：`dialog` 是 Windows 消息框，用**系统字体**，不吃汉化字体，槽位字节被当成原生日文汉字显示。
影响约 25 处消息框（免责声明、版本提示、报错框），主线和菜单正常。

**② 形近字**

繁中参考译文转简体时个别词可能选错（如 `历史`→`歴史`）。发现请开 issue。

**③ 手册排版**

`manual_JP.txt` 已翻译，但排版未细调。

完整列表见 [docs/known-issues.md](docs/known-issues.md)。

---

## 6. 发现错误怎么办

**开 issue**，带上：

1. 出现位置（哪个界面 / 哪本书 / 哪个 NPC）
2. 现在显示成什么（截图最好）
3. 你认为应该是什么

处理流程见 [docs/workflow.md](docs/workflow.md)：定位数据文件 → 改 JSON → 重新编译 → 回复 issue。

---

## 7. 目录结构

```
data/     译文与槽位映射（JSON）
  strings*.json        日文原文
  translations*.json   对应译文
  scene1_tr.json       开场字幕
  final_tr.json        补译（手册、残留）
  slotmap.json         简体字 → 槽位码位
tools/    提取、翻译、编码、编译、修图标脚本
docs/     原理、已知问题、issue 处理流程
```

---

## 8. 版权

- 译文与工具：MIT
- 游戏本体：Noa（Elona）、Ano（Elona+）、AnnaBannana/BloodyShade 等（Custom）、Ruin0x11/JianmengYu（Custom-GX）
- 字体：思源黑体 SC（SIL OFL 1.1）/ 冬青黑体（仅本地）

详见 [NOTICE.md](NOTICE.md)。
