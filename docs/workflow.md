# 怎么处理一条 issue

收到 issue 后按这个顺序走，通常 10 分钟内能改完并重编。

## 1. 定位

问清楚（或从截图判断）属于哪一类：

| 类型 | 数据在哪 | 改哪里 |
|---|---|---|
| 界面/菜单文本 | exe（源码里的 `lang()` 与字面量） | `data/translations*.json` |
| NPC 对话 / 书籍 / 告示板 | `data/*.txt` | 繁中参考译文 → 转简 |
| 开场剧情 | `data/scene1_tr.json` | 直接改对应行 |
| `dialog` 消息框 | 源码 `dialog lang(...)` | 见 `known-issues.md` |

## 2. 找到那一条

```bash
# 在译文表里搜原文或现译文
python3 - <<'PY'
import json
tr = json.load(open("data/translations.json", encoding="utf-8"))
for k, v in tr.items():
    if "要搜的词" in v:
        print(k, v)
PY
```

原文在 `data/strings*.json` 里（按同 id 对应）。

## 3. 改译文

直接编辑对应 JSON 里的值。注意：

- 保留占位符：`{xxx}`、`<emp1>`、`%s`、`\n`
- 不能出现英文双引号 `"`（会破坏 HSP 源码），改用 `＂`
- 不要用 HSP 专用符号（`#`、`;`）开头的字符串

## 4. 检查字符是否可编码

```bash
python3 - <<'PY'
import json
m = json.load(open("data/slotmap.json", encoding="utf-8"))
bad = []
for ch in "你的新译文":
    try: ch.encode("cp932")
    except UnicodeEncodeError:
        if ch not in m: bad.append(ch)
print("需要新增槽位:", bad)
PY
```

有新增字符 → 需要重建字体（`tools/slotfont.py`），并**重编全部**。

## 5. 重编 + 验证

```bash
python3 tools/apply_all.py
python3 tools/apply_scene.py
wine hbuild.exe "<HSP SDK>" "<源码>"
python3 tools/patch_icon.py
```

进游戏确认画面，截图回复 issue。

## 6. 提交

```bash
git add -A
git commit -m "fix: 修正 xxx 的译文（#issue号）"
git push
```
