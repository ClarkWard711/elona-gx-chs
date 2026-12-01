import json, os, re, sys, time, threading, queue
import urllib.request

KEY = None
for line in open(os.path.expanduser("~/.dsh/.credentials.yaml"), encoding="utf-8", errors="replace"):
    if "DEEPSEEK_API_KEY" in line and "sk-" in line:
        KEY = line.split(":", 1)[1].strip().strip('"').strip("'")
        break
API = "https://api.deepseek.com/chat/completions"
IN = "/Volumes/Extension/ElonaPlus/zhwork/strings.json"
OUT = "/Volumes/Extension/ElonaPlus/zhwork/translations.json"

SYS = ("你是游戏本地化译者。把日文译成自然、简洁的简体中文，用于《Elona》这类 roguelike。"
       "规则：1) 保留所有占位符原样：{xxx}、<emp1>、%s、%d、\\n、[xxx]；"
       "2) 保留标点风格，不要加解释；3) 译文尽量短，适配游戏对话框宽度；"
       "4) 专有名词用：冒険者=冒险者、ネフィア=奈菲亚、エウダーナ=艾乌达纳、"
       "ヴェルニス=维尔尼斯、パルミア=帕尔米亚、レシマス=雷希玛斯、ジュア=朱亚、"
       "エレア=艾蕾亚、イヴァン=伊凡、ロミアス=罗米亚斯、リリアン=莉莉安、"
       "シェナ=谢娜、ミセス=米歇斯、エヘカトル=埃赫卡特尔、ノイエル=诺伊尔。"
       "只输出一个 JSON 数组，长度与输入一致，不要任何多余文字。")

def call(batch):
    payload = json.dumps({
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": SYS},
            {"role": "user", "content": json.dumps([b["jp"] for b in batch], ensure_ascii=False)},
        ],
        "temperature": 0.3,
        "max_tokens": 8000,
    }).encode()
    req = urllib.request.Request(API, data=payload, headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {KEY}",
    })
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    txt = d["choices"][0]["message"]["content"].strip()
    m = re.search(r"\[.*\]", txt, re.S)
    arr = json.loads(m.group(0) if m else txt)
    return arr

def main(limit=None):
    items = json.load(open(IN, encoding="utf-8"))
    done = {}
    if os.path.exists(OUT):
        done = json.load(open(OUT, encoding="utf-8"))
    todo = [x for x in items if x["id"] not in done]
    if limit: todo = todo[:limit]
    print(f"  待译 {len(todo)} 条（已完成 {len(done)}）", flush=True)
    B = 25
    lock = threading.Lock()
    q = queue.Queue()
    for i in range(0, len(todo), B):
        q.put(todo[i:i+B])

    def worker():
        while True:
            try: batch = q.get_nowait()
            except queue.Empty: return
            for attempt in range(3):
                try:
                    arr = call(batch)
                    if len(arr) != len(batch): raise ValueError(f"长度 {len(arr)} != {len(batch)}")
                    with lock:
                        for b, z in zip(batch, arr):
                            done[b["id"]] = z
                        json.dump(done, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
                    break
                except Exception as e:
                    if attempt == 2:
                        print("  ✗ 批次失败:", str(e)[:100], flush=True)
                    time.sleep(2 + attempt * 3)

    threads = [threading.Thread(target=worker) for _ in range(6)]
    t0 = time.time()
    for t in threads: t.start()
    for t in threads: t.join()
    print(f"  完成 {len(done)} / {len(items)}，用时 {time.time()-t0:.0f}s", flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
