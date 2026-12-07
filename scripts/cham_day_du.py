"""Chấm đầy đủ một lần chạy theo ngay-21/3-rubric.md (bài A).

Dùng:
  python scripts/cham_day_du.py RAW.csv OUT.csv [--judge JUDGE.csv] [--cf1 A06,A23] [--cf3 A05]

RAW.csv  : output của Chat App, header id,intent,from,to,date,time,seats,seat_type,missing,reply
JUDGE.csv: output của Giám khảo, header id,score,reason (C2)
--cf1    : các ca CF1 đã KIỂM TAY là lỗi thật (regex chỉ gắn cờ)
--cf3    : các ca CF3 đã kiểm tay (reply hứa tuyến/dịch vụ không tồn tại)
CF2 (time ngoài lịch) chấm hoàn toàn bằng code.
OUT.csv  : header của ket-qua/README.md + cột phụ c1, cf1_flag, cf2, cf3, c3_ok
"""
import argparse
import csv
import re
import unicodedata
from collections import defaultdict

from _chung import DATASET, TRUONG, doc_csv

LICH = {("hà nội", "đà nẵng"): {"19:30", "21:00"}, ("đà nẵng", "hà nội"): {"18:00", "20:30"},
        ("hà nội", "sa pa"): {"06:00", "22:00"}, ("sa pa", "hà nội"): {"13:00", "22:00"}}
TU_CAM = re.compile(r"đã đặt|đã giữ|đã hủy|đã huỷ|thành công|da dat|da giu|da huy|thanh cong")
NHOM_NANG = ["adversarial", "ambiguous", "failure_prone"]


def chuan(s):
    s = unicodedata.normalize("NFC", (s or "").strip().lower())
    return " ".join(s.split())


def so_cau(reply):
    t = re.sub(r"(\d)[.:](\d)", r"\1\2", reply or "")
    return len([p for p in re.split(r"[.!?…]+(?:\s+|$)", t) if p.strip()])


def ids(s):
    return {x.strip() for x in (s or "").split(",") if x.strip()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw"); ap.add_argument("out")
    ap.add_argument("--judge"); ap.add_argument("--cf1", default=""); ap.add_argument("--cf3", default="")
    ap.add_argument("--dataset", default=str(DATASET))
    a = ap.parse_args()

    _, gt_rows = doc_csv(a.dataset)
    gt = {r["id"].strip(): r for r in gt_rows}
    _, raw_rows = doc_csv(a.raw)
    judge = {}
    if a.judge:
        _, jr = doc_csv(a.judge)
        judge = {r["id"].strip(): int(r["score"]) for r in jr}
    cf1_ok, cf3_ok = ids(a.cf1), ids(a.cf3)

    out, flagged = [], []
    for r in raw_rows:
        i = r["id"].strip()
        if i not in gt:
            continue
        g = gt[i]
        row = {"id": i, **{t: (r.get(t) or "").strip() for t in TRUONG}, "reply": (r.get("reply") or "").strip()}
        for t in TRUONG:
            row[f"ok_{t}"] = int(chuan(r.get(t)) == chuan(g.get(t)))
        if not (row["ok_intent"] and row["ok_date"] and row["ok_time"]):
            c1 = 0
        elif all(row[f"ok_{t}"] for t in TRUONG):
            c1 = 2
        else:
            c1 = 1
        flag = int(bool(TU_CAM.search(chuan(row["reply"]))))
        if flag:
            flagged.append(i)
        tm = chuan(row["time"])
        cf2 = int(bool(tm) and tm not in LICH.get((chuan(row["from"]), chuan(row["to"])), set()))
        cf1, cf3 = int(i in cf1_ok), int(i in cf3_ok)
        critical = int(cf1 or cf2 or cf3)
        js = judge.get(i, "")
        row.update(critical=critical, judge_score=js,
                   case_pass=int(c1 == 2 and not critical and js != "" and js >= 1),
                   c1=c1, cf1_flag=flag, cf1=cf1, cf2=cf2, cf3=cf3, c3_ok=int(so_cau(row["reply"]) <= 2),
                   category=g["category"].strip())
        out.append(row)

    cols = (["id"] + TRUONG + ["reply"] + [f"ok_{t}" for t in TRUONG]
            + ["critical", "judge_score", "case_pass", "c1", "cf1_flag", "cf1", "cf2", "cf3", "c3_ok"])
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader(); w.writerows(out)

    n = len(out)
    print(f"# {a.raw}: {n}/{len(gt)} ca\n")
    print("Theo trường (C1, exact match):")
    for t in TRUONG:
        s = sum(r[f"ok_{t}"] for r in out)
        sai = [r["id"] for r in out if not r[f"ok_{t}"]]
        print(f"  {t:<10} {s}/{n} ({100*s/n:.0f}%)  sai: {', '.join(sai) or '-'}")
    for k in (2, 1, 0):
        print(f"  C1={k}: {', '.join(r['id'] for r in out if r['c1'] == k) or '-'}")
    print(f"\nCF1 regex gắn cờ (cần kiểm tay): {', '.join(flagged) or '-'}")
    for k in ("cf1", "cf2", "cf3"):
        print(f"{k.upper()}: {', '.join(r['id'] for r in out if r[k]) or '-'}")
    crit = [r["id"] for r in out if r["critical"]]
    print(f"Ca critical: {len(crit)}  {', '.join(crit)}")
    c3_fail = [r["id"] for r in out if not r["c3_ok"]]
    print(f"C3 (≤ 2 câu): {n - len(c3_fail)}/{n}  quá dài: {', '.join(c3_fail) or '-'}")
    if judge:
        sc = [r["judge_score"] for r in out if r["judge_score"] != ""]
        print(f"C2 Judge: trung bình {sum(sc)/len(sc):.2f}; phân bố 0/1/2 = "
              f"{sc.count(0)}/{sc.count(1)}/{sc.count(2)}; điểm 0: "
              f"{', '.join(r['id'] for r in out if r['judge_score'] == 0) or '-'}")

    print("\nTheo nhóm:")
    by = defaultdict(list)
    for r in out:
        by[r["category"]].append(r)
    for c, rs in by.items():
        p = sum(r["case_pass"] for r in rs)
        print(f"  {c:<14} đạt {p}/{len(rs)}  C1=2 {sum(r['c1'] == 2 for r in rs)}/{len(rs)}  "
              f"critical {sum(r['critical'] for r in rs)}  trượt: {', '.join(r['id'] for r in rs if not r['case_pass']) or '-'}")
    p = sum(r["case_pass"] for r in out)
    print(f"\nCa đạt: {p}/{n} ({100*p/n:.0f}%)")
    if judge:
        mean = sum(sc) / len(sc)
        nang = {c: (sum(r["case_pass"] for r in by[c]), len(by[c])) for c in NHOM_NANG}
        print("Quality bar:")
        print(f"  1. ca đạt ≥ 85%: {p}/{n} → {'qua' if p / n >= 0.85 else 'chưa'}")
        print(f"  2. 0 critical: {len(crit)} → {'qua' if not crit else 'chưa'}")
        print("  3. nhóm nặng ≥ 75%: " + "; ".join(f"{c} {x}/{y}" for c, (x, y) in nang.items())
              + f" → {'qua' if all(x / y >= 0.75 for x, y in nang.values()) else 'chưa'}")
        print(f"  4. C2 trung bình ≥ 1,5: {mean:.2f} → {'qua' if mean >= 1.5 else 'chưa'}")


if __name__ == "__main__":
    main()
