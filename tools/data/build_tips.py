"""Chuyển báo cáo mẹo (docs/Meo-chon-dap-an-600-cau.md) thành phần "Mẹo thi" của lessons.json.

Mỗi tiêu đề "## …" / "### …" là một bài; phần trước tiêu đề đầu tiên (đường dẫn file, lệnh script) bị bỏ.
Câu nào chứa đường dẫn trong `…` (tools/, docs/, 00. Input) cũng bị bỏ — đó là ghi chú cho người phát triển.
Markdown hỗ trợ: đoạn văn, **đậm**, *nghiêng*, `mã` (thành chữ thường), danh sách - / 1. (lồng 1 cấp),
bảng |…|, trích dẫn > (thành đoạn thường). Dẫn chiếu giữa các phần trong báo cáo phải ghi theo TÊN phần
(số bài trong app khác số mục trong báo cáo). HTML ra chỉ dùng thẻ trong whitelist của app (p, ul, ol, li, b, i,
table, thead, tbody, tr, th, td).

Dùng như module: from build_tips import tips_part
"""
import html
import re
from pathlib import Path

DEV_SENTENCE = re.compile(r"[^.!?]*`(?:tools|docs|00\. Input)[^`]*`[^.!?]*[.!?]?\s*")
HEADING = re.compile(r"^(#{2,3})\s+(.*)$")
NUMBERED_TITLE = re.compile(r"^\d+\.\s+")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    return s.strip()


def table(lines):
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
    head, body = rows[0], [r for r in rows[2:]]
    out = ["<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"]
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def lists(lines):
    """Danh sách cấp 1 (- hoặc N.) với mục con thụt lề (- )."""
    ordered = bool(re.match(r"^\d+\.\s", lines[0]))
    tag = "ol" if ordered else "ul"
    items = []
    for ln in lines:
        m_top = re.match(r"^(?:-|\d+\.)\s+(.*)$", ln)
        m_sub = re.match(r"^\s{2,}(?:-|\d+\.)\s+(.*)$", ln)
        if m_top:
            items.append([m_top.group(1), []])
        elif m_sub and items:
            items[-1][1].append(m_sub.group(1))
        elif items:  # dòng nối tiếp
            target = items[-1][1] if items[-1][1] else None
            if target is not None:
                target[-1] += " " + ln.strip()
            else:
                items[-1][0] += " " + ln.strip()
    out = [f"<{tag}>"]
    for text, subs in items:
        sub = "<ul>" + "".join(f"<li>{inline(s)}</li>" for s in subs) + "</ul>" if subs else ""
        out.append(f"<li>{inline(text)}{sub}</li>")
    out.append(f"</{tag}>")
    return "".join(out)


def to_html(lines):
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip() or ln.strip() == "---":
            i += 1
            continue
        if ln.lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            blocks.append(table(lines[i:j]))
            i = j
            continue
        if re.match(r"^(?:-|\d+\.)\s", ln):
            j = i + 1
            while j < len(lines) and lines[j].strip() and (re.match(r"^(?:-|\d+\.)\s", lines[j]) or lines[j].startswith(" ")):
                j += 1
            blocks.append(lists(lines[i:j]))
            i = j
            continue
        if ln.startswith(">"):
            j = i
            buf = []
            while j < len(lines) and lines[j].startswith(">"):
                buf.append(lines[j].lstrip("> ").strip())
                j += 1
            blocks.append(f"<p>{inline(' '.join(buf))}</p>")   # giữ in đậm bên trong, không bọc cả đoạn
            i = j
            continue
        j = i
        buf = []
        while j < len(lines) and lines[j].strip() and not re.match(r"^(\||>|-\s|\d+\.\s|---)", lines[j]):
            buf.append(lines[j].strip())
            j += 1
        text = DEV_SENTENCE.sub("", " ".join(buf)).strip()
        if text:
            blocks.append(f"<p>{inline(text)}</p>")
        i = max(j, i + 1)
    return "\n".join(blocks)


def tips_part(md_path):
    md = Path(md_path).read_text(encoding="utf-8").splitlines()
    sections, cur = [], None
    for ln in md:
        m = HEADING.match(ln)
        if m:
            cur = {"title": NUMBERED_TITLE.sub("", m.group(2)).strip(), "lines": []}
            sections.append(cur)
        elif cur is not None:
            cur["lines"].append(ln)
    lessons = []
    for n, s in enumerate(sections, 1):
        body = to_html(s["lines"])
        if not body:
            continue
        lessons.append({
            "id": f"meo-{n}", "num": str(n), "title": s["title"],
            "source": "Thống kê trên toàn bộ 600 câu (Cục CSGT 2025); mỗi mẹo kèm tỉ lệ đúng đo được",
            "html": body,
        })
    return {
        "id": "meo", "title": "Mẹo thi — thống kê bộ 600 câu",
        "source": "Phân tích bộ 600 câu hỏi (CV 2262/CSGT-P5)",
        "groups": [{"title": "Mẹo chọn đáp án và học thuộc", "lessons": lessons}],
    }


if __name__ == "__main__":
    import json
    import sys
    part = tips_part(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "docs" / "Meo-chon-dap-an-600-cau.md")
    for l in part["groups"][0]["lessons"]:
        print(f"{l['num']:>2}. {l['title']}  ({len(l['html'])} ký tự HTML)")
