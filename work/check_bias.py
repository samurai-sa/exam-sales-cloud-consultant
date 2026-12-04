"""問題集の選択肢に「知識がなくても当てられる」偏りがないかを調べる。

使い方:
  python3 work/check_bias.py                 # data/*.json 全体
  python3 work/check_bias.py data/ai3.json   # ファイル指定
  python3 work/check_bias.py -v data/ai3.json  # 問題ごとの指摘も表示

git HEAD の版と比べて、id・問題文・正答位置・選択肢数・分野が変わっていないかも確認する。
"""
import json
import pathlib
import statistics
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ABSURD = ["Excel", "スプレッドシート", "印刷", "紙で", "紙の", "口頭で", "付箋"]
EXTREME = ["すべて", "全員", "一切", "必ず", "常に", "何もしない"]

args = [a for a in sys.argv[1:] if not a.startswith("-")]
verbose = "-v" in sys.argv
files = [pathlib.Path(a) for a in args] or sorted((ROOT / "data").glob("*.json"))


def head_version(path):
    rel = path.resolve().relative_to(ROOT)
    try:
        out = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=ROOT, capture_output=True, check=True)
        return {q["id"]: q for q in json.loads(out.stdout)}
    except Exception:
        return {}


tot = {"n": 0, "single": 0, "longest": 0, "shortest": 0, "ratios": [], "flags": 0, "extreme_wrong": 0, "extreme_right": 0}
errors = []
for f in files:
    qs = json.loads(f.read_text(encoding="utf-8"))
    old = head_version(f)
    fl = {"n": len(qs), "single": 0, "longest": 0, "flags": 0}
    for q in qs:
        lens = [len(c) for c in q["choices"]]
        right = [lens[i] for i in q["answer"]]
        wrong = [l for i, l in enumerate(lens) if i not in q["answer"]]
        notes = []
        # 構造チェック
        o = old.get(q["id"])
        if old and not o:
            errors.append(f"{f.name} {q['id']}: HEAD に存在しない id")
        if o:
            for k in ("q", "answer", "domain"):
                if o[k] != q[k]:
                    errors.append(f"{f.name} {q['id']}: {k} が変更されている")
            if len(o["choices"]) != len(q["choices"]):
                errors.append(f"{f.name} {q['id']}: 選択肢の数が変わっている")
        if len(q.get("choiceNotes", [])) != len(q["choices"]):
            errors.append(f"{f.name} {q['id']}: choiceNotes の数が選択肢と合わない")
        if len(set(q["choices"])) != len(q["choices"]):
            errors.append(f"{f.name} {q['id']}: 同じ選択肢がある")
        # 長さの偏り
        ratio = statistics.mean(right) / statistics.mean(wrong)
        tot["ratios"].append(ratio)
        if len(q["answer"]) == 1:
            fl["single"] += 1
            tot["single"] += 1
            if right[0] >= max(wrong):
                fl["longest"] += 1
                tot["longest"] += 1
            if right[0] <= min(wrong):
                tot["shortest"] += 1
            if right[0] > max(wrong) * 1.10:
                notes.append(f"正答が最長の誤答より {right[0] / max(wrong):.2f} 倍長い")
        else:
            if min(right) > max(wrong):
                notes.append("正答がすべての誤答より長い")
            elif ratio > 1.2:
                notes.append(f"正答の平均が誤答平均の {ratio:.2f} 倍")
        for i, c in enumerate(q["choices"]):
            hit_a = [w for w in ABSURD if w in c]
            if hit_a and i not in q["answer"]:
                notes.append(f"誤答に常識で消せる語: {hit_a}")
            hit_e = [w for w in EXTREME if w in c]
            if hit_e:
                if i in q["answer"]:
                    tot["extreme_right"] += 1
                else:
                    tot["extreme_wrong"] += 1
        if notes:
            fl["flags"] += 1
            tot["flags"] += 1
            if verbose:
                print(f"  {q['id']}: " + " / ".join(notes))
    tot["n"] += fl["n"]
    print(f"{f.name}: {fl['n']}問  最長=正答 {fl['longest']}/{fl['single']}  要修正 {fl['flags']}問")

s = tot["single"] or 1
print("-" * 60)
print(f"合計 {tot['n']}問")
print(f"正答が最長（単一正答）: {tot['longest']}/{tot['single']} = {tot['longest'] / s:.0%}   目標 35% 以下")
print(f"正答が最短（単一正答）: {tot['shortest']}/{tot['single']} = {tot['shortest'] / s:.0%}   目標 10〜35%（逆の偏りを作らない）")
print(f"正答/誤答 の長さ比 平均: {statistics.mean(tot['ratios']):.2f}   目標 0.9〜1.1")
print(f"断定語（すべて・必ず等）: 誤答 {tot['extreme_wrong']} 回 / 正答 {tot['extreme_right']} 回   目標 誤答側に偏らない")
print(f"要修正の問題: {tot['flags']}問   目標 0")
if errors:
    print("\n構造エラー:")
    for e in errors:
        print("  " + e)
    sys.exit(1)
