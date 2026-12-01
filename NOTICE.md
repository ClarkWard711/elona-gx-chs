# 版权与来源

## 本仓库

- `data/` 译文：由本项目翻译（部分沿用 [ivanlin630/elonaplus-cgx-cht](https://github.com/ivanlin630/elonaplus-cgx-cht) 的繁中译文并转简）
- `tools/` 脚本：MIT

## 上游

| 项目 | 作者 | 说明 |
|---|---|---|
| Elona | Noa | 原作，免费软件 |
| Elona+ | Ano | 大型扩展 |
| Elona+ Custom | AnnaBannana / BloodyShade 等 | 社区增强 |
| Elona+ Custom-G | Glyphy | |
| Elona+ Custom-GX | Ruin0x11 / JianmengYu | 本项目的基础 |

**本仓库不包含任何游戏本体文件**（exe、data、graphic 等），
使用者需自行从上述上游项目获取。

## 字体

槽位字体的字形取自 macOS 自带 `Hiragino Sans GB`（冬青黑体简体中文）。
若在非 macOS 环境重建字体，请自备有简体字形的字体并修改 `tools/slotfont.py` 里的 `SRC_FONT`。
