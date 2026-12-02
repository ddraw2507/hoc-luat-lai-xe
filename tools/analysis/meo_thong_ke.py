"""Thống kê bộ 600 câu và kiểm định các "mẹo" chọn đáp án trên chính bộ câu hỏi.

Đọc app/data/questions.json (đã tách từ PDF Cục CSGT và được đối chiếu độc lập 600/600 đáp án).
In: độ chính xác từng mẹo (áp dụng cho bao nhiêu câu, đúng bao nhiêu, so với đoán bừa), độ chính xác khi
kết hợp các mẹo theo chương, và xác suất đỗ đề hạng B (30 câu, ≥ 27, không sai câu điểm liệt) nếu CHỈ dùng mẹo.

Dùng: python -E -P tools/analysis/meo_thong_ke.py [--json out.json]
"""
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
Q = json.loads((ROOT / "app" / "data" / "questions.json").read_text(encoding="utf-8"))["questions"]
EXAM = json.loads((ROOT / "app" / "data" / "exam.json").read_text(encoding="utf-8"))

# ---- nhận dạng phương án ----
RX = {
    "ca_y": re.compile(r"^(Cả (hai|ba|bốn) (ý|phương án|đáp án)|Tất cả (các )?(ý|phương án))", re.I),
    "ghep_y": re.compile(r"^Ý \d+ (và|,) ý \d+", re.I),
    "ca_bien": re.compile(r"^Cả (hai|ba|bốn) biển", re.I),
    "ca_huong": re.compile(r"^Cả (hai|ba|bốn) hướng", re.I),
    "khong_nao": re.compile(r"^Không (có )?(ý|biển|xe|hướng|phương án) nào", re.I),
    # từ ngữ hành vi nguy hiểm / vội vàng
    "nguy_hiem": re.compile(r"tăng tốc|nhanh chóng|thật nhanh|vượt qua|chiếu xa|kể cả|lạng lách|đánh võng|rú ga|"
                            r"bấm còi liên tục|buông|đua xe|bỏ trốn", re.I),
    # từ ngữ an toàn / thận trọng
    "an_toan": re.compile(r"giảm tốc|quan sát|nhường đường|dừng lại|về số thấp|chiếu gần|bảo đảm an toàn|"
                          r"không được|bị nghiêm cấm|phù hợp", re.I),
    "phu_dinh": re.compile(r"^(Không|Sai|Vi phạm)\b", re.I),
    "khang_dinh": re.compile(r"^(Đúng|Được|Có|Chấp hành|Bắt buộc)\b", re.I),
}
# câu hỏi theo chiều "hành vi nào bị cấm / không được" → đáp án thường là hành vi xấu
RX_HOI_CAM = re.compile(r"nghiêm cấm|bị cấm|không được|vi phạm|cấm (các|những) hành vi", re.I)


def idx(q, key, neg=False):
    return [i for i, o in enumerate(q["options"]) if bool(RX[key].search(o)) != neg]


def only(lst):
    return lst[0] if len(lst) == 1 else None


def longest(q, among=None):
    cand = among if among is not None else range(len(q["options"]))
    cand = list(cand)
    if not cand:
        return None
    lens = sorted(((len(q["options"][i]), i) for i in cand), reverse=True)
    if len(lens) > 1 and lens[0][0] == lens[1][0]:
        return None
    return lens[0][1]


# ---- các mẹo đơn lẻ: hàm trả về chỉ số chọn, hoặc None nếu mẹo không áp dụng ----
RULES = [
    ("Có ý \"Ý 1 và ý 2\" (ghép ý) → chọn nó", lambda q: only(idx(q, "ghep_y"))),
    ("Có ý \"Cả hai/ba ý trên\" → chọn nó", lambda q: only(idx(q, "ca_y"))),
    ("Có ý \"Cả hai/ba biển\" → chọn nó (ĐỂ SO SÁNH: nên LOẠI)", lambda q: only(idx(q, "ca_bien"))),
    ("Có ý \"Cả ... hướng\" → chọn nó (ĐỂ SO SÁNH: nên LOẠI)", lambda q: only(idx(q, "ca_huong"))),
    ("Có ý \"Không ... nào\" → chọn nó (ĐỂ SO SÁNH: nên LOẠI)", lambda q: only(idx(q, "khong_nao"))),
    ("Hỏi NÊN LÀM GÌ: chỉ 1 ý KHÔNG chứa từ nguy hiểm → chọn",
     lambda q: None if RX_HOI_CAM.search(q["text"]) or not idx(q, "nguy_hiem") else only(idx(q, "nguy_hiem", neg=True))),
    ("Hỏi NÊN LÀM GÌ: chỉ 1 ý chứa từ an toàn → chọn",
     lambda q: None if RX_HOI_CAM.search(q["text"]) else only(idx(q, "an_toan"))),
    ("Câu Có/Không, Đúng/Sai: chọn phía phủ định",
     lambda q: only(idx(q, "phu_dinh")) if len(q["options"]) == 2 and idx(q, "khang_dinh") else None),
    ("Chọn ý dài nhất (câu không có ý \"Cả…/Ý…\")",
     lambda q: None if any(RX[k].search(o) for o in q["options"] for k in ("ca_y", "ghep_y", "ca_bien", "ca_huong"))
     else longest(q)),
]


def strategy(q):
    """Kết hợp mẹo theo thứ tự ưu tiên; luôn trả về một chỉ số."""
    o = q["options"]
    hoi_cam = bool(RX_HOI_CAM.search(q["text"]))
    if (i := only(idx(q, "ghep_y"))) is not None:
        return i
    if (i := only(idx(q, "ca_y"))) is not None:
        return i
    # loại các ý hiếm khi đúng
    keep = [i for i in range(len(o)) if not any(RX[k].search(o[i]) for k in ("ca_bien", "ca_huong", "khong_nao"))]
    if hoi_cam:
        if (i := only([k for k in keep if RX["nguy_hiem"].search(o[k])])) is not None:
            return i
    else:
        safe = [k for k in keep if not RX["nguy_hiem"].search(o[k])]
        keep = safe or keep
        if (i := only([k for k in keep if RX["an_toan"].search(o[k])])) is not None:
            return i
    if len(o) == 2 and idx(q, "khang_dinh") and (i := only(idx(q, "phu_dinh"))) is not None:
        return i
    i = longest(q, keep)
    return i if i is not None else keep[0]


def main():
    out = {"rules": [], "chapters": {}}
    print("=== MẸO ĐƠN LẺ (đo trên cả 600 câu) ===")
    for name, f in RULES:
        app = hit = 0
        base = 0.0
        for q in Q:
            i = f(q)
            if i is None:
                continue
            app += 1
            hit += i == q["answer"]
            base += 1 / len(q["options"])
        pct = hit / app * 100 if app else 0
        bpct = base / app * 100 if app else 0
        out["rules"].append({"rule": name, "applies": app, "correct": hit, "pct": round(pct, 1), "random_pct": round(bpct, 1)})
        print(f"{name:62} áp dụng {app:3} | đúng {hit:3} = {pct:5.1f}% | đoán bừa {bpct:4.1f}%")

    print("\n=== KẾT HỢP MẸO, THEO CHƯƠNG ===")
    ok = {q["id"]: strategy(q) == q["answer"] for q in Q}
    for ch in range(1, 7):
        qs = [q for q in Q if q["chapter"] == ch]
        n = sum(ok[q["id"]] for q in qs)
        rnd = sum(1 / len(q["options"]) for q in qs)
        out["chapters"][ch] = {"n": len(qs), "correct": n, "random": round(rnd, 1)}
        print(f"Chương {ch}: {n:3}/{len(qs):3} = {n / len(qs) * 100:5.1f}%   (đoán bừa ≈ {rnd / len(qs) * 100:4.1f}%)")
    crit = [q for q in Q if q["critical"]]
    nc = sum(ok[q["id"]] for q in crit)
    tot = sum(ok.values())
    print(f"Điểm liệt: {nc}/60 = {nc / 60 * 100:.1f}%   |   TỔNG: {tot}/600 = {tot / 6:.1f}%")
    out.update(critical_correct=nc, total_correct=tot)

    # mô phỏng đề hạng B chỉ dùng mẹo
    st = next(s for s in EXAM["structures"] if s["id"] == "B-2025")
    rng = random.Random(1)
    crit_pool = [q for q in Q if q["critical"]]
    by_ch = {c: [q for q in Q if q["chapter"] == c and not q["critical"]] for c in range(1, 7)}
    N, passed, scores = 20000, 0, Counter()
    for _ in range(N):
        exam = rng.sample(crit_pool, st["criticalCount"])
        for c, k in st["perChapter"].items():
            exam += rng.sample(by_ch[int(c)], k)
        s = sum(ok[q["id"]] for q in exam)
        scores[s] += 1
        passed += s >= st["passScore"] and all(ok[q["id"]] for q in exam if q["critical"])
    mean = sum(k * v for k, v in scores.items()) / N
    print(f"\nĐề hạng B chỉ dùng mẹo ({N} đề mô phỏng): điểm trung bình {mean:.1f}/30, "
          f"tỉ lệ ĐẠT {passed / N * 100:.2f}%")
    out.update(sim_mean=round(mean, 1), sim_pass_pct=round(passed / N * 100, 2))

    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
