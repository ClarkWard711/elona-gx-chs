# Elona+ Custom-GX 简体中文汉化

把 [Elona+ Custom-GX](https://github.com/JianmengYu/ElonaPlusCustom-GX)（2.32.1.2）翻成简体中文的项目：
译文数据、字形方案、构建脚本全部开源，**不含游戏本体**。

> 本仓库只包含我们自己的译文、工具和文档。游戏本体（Elona / Elona+ / Custom-GX）请自行从官方渠道获取。

## 当前进度

| 部分 | 状态 |
|---|---|
| 界面文本（菜单/系统提示，23,919 条映射） | ✅ 已译 |
| NPC 对话、书籍、告示板、帮助 | ✅ 已译（沿用繁中参考译文并转简） |
| 开场剧情字幕（`scene1.hsp`，1,614 行） | ✅ 已译 |
| 物品 / 技能 / 怪物描述 | ✅ 已译 |
| `dialog` 消息框（约 25 处，如免责声明） | ⚠️ 有错字，见 [docs/known-issues.md](docs/known-issues.md) |

## 原理（为什么不能直接塞 UTF-8）

Elona 用的是 HSP 3.4 引擎，只认 **Shift-JIS**。简体字里有 1,000 多个字不在 JIS 字库里，
直接写进去会乱码。

我们的做法：

1. 取 **JIS 二级汉字区**里用不到的码位当「槽位」
2. 用 fontTools 把简体字形（来自 macOS 自带的冬青黑体简体）塞进这些槽位
3. 译文按「简体字 → 槽位码位」映射编码成 CP932
4. 游戏按 SJIS 解码 → 查到槽位 → 渲染出简体字形

详细说明见 [docs/how-it-works.md](docs/how-it-works.md)。

## 构建

需要：

- Windows 交叉编译器（LLVM-MinGW，`i686-w64-mingw32-gcc`）
- HSP 3.4 SDK（`hspcmp.dll`、`hrsprt`、`common/`）
- Wine（用来跑 32 位编译宿主）

```bash
# 1. 编译宿主（一次性）
i686-w64-mingw32-gcc -O2 -o hbuild.exe tools/hbuild.c

# 2. 生成译文映射与字体
python3 tools/slotfont.py data/charset.txt

# 3. 把译文写回源码
python3 tools/apply_all.py
python3 tools/apply_scene.py
python3 tools/fix_dialog.py

# 4. 编译
wine hbuild.exe "<HSP SDK 路径>" "<源码目录>"

# 5. 修补图标（HSP 打包器会写坏 48×48 图标）
python3 tools/patch_icon.py
```

## 参与 / 报错

**发现译文有问题，请开 issue**，格式不限，最好带上：

1. 出问题的**原文位置**（截图，或游戏内路径，如「物品 → 消耗品 → 药水」）
2. 现在的**错误显示**
3. 你认为**应该是**什么

我会按 [docs/workflow.md](docs/workflow.md) 里的流程改。

## 目录结构

```
data/     译文与映射（JSON）
tools/    提取、翻译、编码、编译、图标修补脚本
docs/     原理、已知问题、修 issue 的流程
```

## 许可

- 译文与工具：MIT
- 游戏本体版权归原作者（Noa / Ano / Ruin0x11 / JianmengYu），本仓库不包含任何游戏文件

详见 [NOTICE.md](NOTICE.md)。
