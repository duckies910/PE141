#!/usr/bin/env python3
"""
_tools/inject_gemini.py
Gemini ver./T*_서술훈련(Gemini ver.).json 파일을 읽어
원본 테마 HTML의 각 CORE 섹션 STEP 4 영역에 [Gemini ver. 서술훈련] 배지 섹션과
KaTeX 수식 렌더링을 자동 주입합니다.

- Gemini ver./ 폴더는 읽기 전용으로만 접근합니다.
- 기존 22줄 답안지(.sheet, .sh-n)와 사전 렌더링된 MathJax SVG(<mjx-container>)는
  SHA-256 해시로 검증하여 1바이트도 훼손되지 않음을 보장합니다.
- 여러 번 재실행해도 중복 주입되지 않는 멱등성(Idempotency)을 보장합니다.
"""

import hashlib
import html as html_lib
import json
import os
import re
import sys
import unicodedata
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEMINI_DIR = os.path.join(BASE_DIR, "Gemini ver.")

HEAD_START = "<!-- GEMINI-KATEX-HEAD-START -->"
HEAD_END = "<!-- GEMINI-KATEX-HEAD-END -->"
SCRIPT_START = "<!-- GEMINI-KATEX-SCRIPT-START -->"
SCRIPT_END = "<!-- GEMINI-KATEX-SCRIPT-END -->"

KATEX_HEAD_BLOCK = f"""{HEAD_START}
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<style id="gemini-train-css">
.gem-train-wrap{{margin:20px 0 26px;padding:16px 15px;border:1.5px solid #b9cfe0;border-left:5px solid #275d8a;border-radius:0 12px 12px 0;background:#f7fafc;font-family:var(--sans,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard",sans-serif);color:var(--ink,#2e241b)}}
.gem-train-wrap .gt-head{{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:12px}}
.gem-train-wrap .gt-badge{{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:800;color:#fff;background:#275d8a;padding:3px 9px;border-radius:6px;letter-spacing:.02em}}
.gem-train-wrap .gt-sub{{font-size:13px;color:#4f6477;font-weight:600}}
.gem-train-wrap .gt-card{{background:#fffdf9;border:1px solid #d9e3ec;border-radius:12px;padding:14px 14px;margin:12px 0;box-shadow:0 1px 3px rgba(39,93,138,.06)}}
.gem-train-wrap .gt-meta{{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:8px}}
.gem-train-wrap .gt-id{{font-family:var(--mono,ui-monospace,monospace);font-size:11.5px;font-weight:700;background:#e8f1f8;color:#275d8a;padding:2px 7px;border-radius:5px}}
.gem-train-wrap .gt-day{{font-size:11.5px;font-weight:700;background:#fff1d6;color:#8a4b08;border:1px solid #e5c38b;padding:2px 8px;border-radius:999px}}
.gem-train-wrap .gt-box-link{{font-family:var(--mono,ui-monospace,monospace);font-size:11.5px;font-weight:600;background:#f3ece1;color:#6b5a48;padding:2px 7px;border-radius:5px;text-decoration:none;border:1px solid #e2d7c5}}
.gem-train-wrap .gt-box-link:hover{{background:#e8dccb;color:#2e241b}}
.gem-train-wrap .gt-q{{font-size:16.5px;font-weight:800;line-height:1.5;margin:4px 0 11px;color:#1b1815}}
.gem-train-wrap .gt-intent{{background:#fff6ef;border-left:4px solid #b54a2a;border-radius:0 8px 8px 0;padding:10px 12px;margin:0 0 11px}}
.gem-train-wrap .gt-intent-lbl{{font-size:12px;font-weight:800;color:#b54a2a;margin-bottom:3px}}
.gem-train-wrap .gt-intent p{{margin:0;font-size:14.2px;line-height:1.72;color:#3d2d22}}
.gem-train-wrap details.gt-sec{{border:1px solid #dfd6c7;border-radius:9px;margin:9px 0;background:#fff;overflow:hidden}}
.gem-train-wrap details.gt-sec>summary{{padding:10px 13px;font-weight:700;font-size:14.5px;cursor:pointer;list-style:none;background:#faf6ef;color:#2e241b;display:flex;justify-content:space-between;align-items:center;gap:8px}}
.gem-train-wrap details.gt-sec>summary::-webkit-details-marker{{display:none}}
.gem-train-wrap details.gt-sec>summary::after{{content:"＋";color:#6b5a48;font-weight:700;flex:none}}
.gem-train-wrap details.gt-sec[open]>summary::after{{content:"－"}}
.gem-train-wrap .gt-body{{padding:12px 13px;font-size:14.8px;line-height:1.78;color:#2e241b}}
.gem-train-wrap .gt-body p{{margin:0 0 10px;font-size:14.8px;line-height:1.78}}
.gem-train-wrap .gt-subttl{{font-size:12.5px;font-weight:800;color:#2f6f4e;margin:11px 0 5px;letter-spacing:.01em}}
.gem-train-wrap .gt-subttl:first-child{{margin-top:0}}
.gem-train-wrap ol.gt-steps,.gem-train-wrap ol.gt-skel{{margin:0 0 8px;padding-left:20px}}
.gem-train-wrap ol.gt-steps li,.gem-train-wrap ol.gt-skel li{{margin:7px 0;line-height:1.75;font-size:14.5px}}
.gem-train-wrap .gt-calc{{background:#f4f8fb;border-left:3px solid #275d8a;padding:10px 12px;border-radius:0 8px 8px 0;font-size:14.3px;line-height:1.75;margin:0 0 10px}}
.gem-train-wrap .gt-plant{{background:#f2f8f4;border-left:3px solid #2f6f4e;padding:10px 12px;border-radius:0 8px 8px 0;font-size:14.3px;line-height:1.75;margin:0}}
.gem-train-wrap .gt-kws{{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}}
.gem-train-wrap .gt-kw{{background:#3a2e22;color:#fffdf9;font-size:12px;font-weight:600;padding:3px 9px;border-radius:999px}}
.gem-train-wrap .gt-shn{{font-size:13.2px;color:#5a3a1b;background:#fdf5e6;border:1px dashed #d8b98a;border-radius:7px;padding:7px 10px;margin-top:6px;line-height:1.65}}
.gem-train-wrap .gt-guide{{background:#eef5fc;border-left:4px solid #275d8a;border-radius:0 8px 8px 0;padding:10px 12px;margin:0 0 12px;font-size:13.8px;line-height:1.7;color:#1e354a}}
.gem-train-wrap .gt-guide-lbl{{font-size:12px;font-weight:800;color:#275d8a;margin-bottom:4px}}
.gem-train-wrap .gt-exam-paper{{background:#fffefb;border:1.5px solid #cbbda6;border-radius:10px;padding:13px 14px;margin:0 0 10px;box-shadow:inset 0 0 0 1px #f3ece0}}
.gem-train-wrap .gt-exam-hd{{font-size:12px;font-weight:800;color:#7a4e1d;letter-spacing:.03em;border-bottom:2px solid #cbbda6;padding-bottom:5px;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px}}
.gem-train-wrap .gt-exam-sec{{font-size:14.2px;font-weight:800;color:#1b1815;margin:10px 0 4px;padding-left:6px;border-left:3px solid #8a4b08}}
.gem-train-wrap .gt-exam-sec:first-of-type{{margin-top:2px}}
.gem-train-wrap .gt-exam-p{{margin:0 0 7px;font-size:14px;line-height:1.75;color:#2c241b;padding-left:9px}}
.gem-train-wrap ul.gt-exam-ul{{margin:0 0 8px;padding-left:24px}}
.gem-train-wrap ul.gt-exam-ul li{{margin:5px 0;font-size:13.9px;line-height:1.72;color:#2c241b}}
.gem-train-wrap .katex-display{{overflow-x:auto;overflow-y:hidden;max-width:100%;padding:5px 0;margin:6px 0!important;-webkit-overflow-scrolling:touch}}
.gem-train-wrap .katex{{font-size:1.03em}}
@media (max-width:640px){{
  .gem-train-wrap{{margin:16px -4px 22px;padding:13px 11px;border-radius:0 10px 10px 0}}
  .gem-train-wrap .gt-card{{padding:12px 11px}}
  .gem-train-wrap .gt-q{{font-size:15.5px}}
  .gem-train-wrap details.gt-sec>summary{{padding:10px 11px;font-size:14px}}
  .gem-train-wrap .gt-body{{padding:10px 11px;font-size:14.4px}}
}}
</style>
{HEAD_END}"""

KATEX_SCRIPT_BLOCK = f"""{SCRIPT_START}
<script id="gemini-train-katex-js">
(function(){{
  function renderGeminiMath(){{
    if(typeof window.renderMathInElement==='function'){{
      document.querySelectorAll('.gem-train-wrap').forEach(function(el){{
        if(el.dataset.katexDone==='1') return;
        window.renderMathInElement(el, {{
          delimiters: [
            {{left: '$$', right: '$$', display: true}},
            {{left: '$', right: '$', display: false}}
          ],
          throwOnError: false
        }});
        el.dataset.katexDone='1';
      }});
    }} else {{
      setTimeout(renderGeminiMath, 80);
    }}
  }}
  function bindBoxLinks(){{
    document.querySelectorAll('.gem-train-wrap a.gt-box-link').forEach(function(a){{
      a.addEventListener('click', function(){{
        var id = (a.getAttribute('href')||'').replace(/^#/, '');
        var target = id && document.getElementById(id);
        if(target && target.tagName==='DETAILS') target.open = true;
      }});
    }});
  }}
  if(document.readyState==='loading'){{
    document.addEventListener('DOMContentLoaded', function(){{ renderGeminiMath(); bindBoxLinks(); }});
  }} else {{
    renderGeminiMath();
    bindBoxLinks();
  }}
}})();
</script>
{SCRIPT_END}"""


def sha256_list(items):
    h = hashlib.sha256()
    for it in items:
        h.update(it.encode("utf-8"))
        h.update(b"\x00")
    return h.hexdigest()


def extract_protected_blocks(html_text):
    """기존 22줄 답안지(.sheet, .sh-n)와 사전 렌더링 MathJax SVG 무결성 해시 추출."""
    mjx = re.findall(r"<mjx-container\b[^>]*>.*?</mjx-container>", html_text, re.S)
    shn = re.findall(r'<[a-z]+\s+class="[^"]*\bsh-n\b[^"]*"[^>]*>.*?</[a-z]+>', html_text, re.S)
    sheets = []
    for m in re.finditer(r'<div\s+class="sheet">', html_text):
        start = m.start()
        depth = 0
        for dm in re.finditer(r'<(/?)div\b[^>]*>', html_text[start:]):
            if dm.group(1) == "":
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    sheets.append(html_text[start : start + dm.end()])
                    break
    def _extract_div_by_id(src, div_id):
        m = re.search(r'<div\s+[^>]*id="' + re.escape(div_id) + r'"[^>]*>', src)
        if not m:
            return []
        st = m.start()
        depth = 0
        for dm in re.finditer(r'<(/?)div\b[^>]*>', src[st:]):
            depth += 1 if dm.group(1) == "" else -1
            if depth == 0:
                return [src[st : st + dm.end()]]
        return []

    rw_map = _extract_div_by_id(html_text, "rw-map")
    day_map = _extract_div_by_id(html_text, "day-map")
    dtag_css = re.findall(r'<style\s+[^>]*id="dtag-css"[^>]*>.*?</style>', html_text, re.S)
    dtags = re.findall(r'<span\s+class="dtag"[^>]*>.*?</span>', html_text, re.S)
    d_paras = re.findall(r'<p\s+id="d-[^"]+"[^>]*>.*?</p>', html_text, re.S)
    gap_ans = re.findall(r'<details\s+class="gap-ans"[^>]*>.*?</details>', html_text, re.S)

    return {
        "mjx_count": len(mjx),
        "mjx_hash": sha256_list(mjx),
        "sheet_count": len(sheets),
        "sheet_hash": sha256_list(sheets),
        "shn_count": len(shn),
        "shn_hash": sha256_list(shn),
        "rw_map_count": len(rw_map),
        "rw_map_hash": sha256_list(rw_map),
        "day_map_count": len(day_map),
        "day_map_hash": sha256_list(day_map),
        "dtag_css_count": len(dtag_css),
        "dtag_css_hash": sha256_list(dtag_css),
        "dtag_count": len(dtags),
        "dtag_hash": sha256_list(dtags),
        "d_para_count": len(d_paras),
        "d_para_hash": sha256_list(d_paras),
        "gap_ans_count": len(gap_ans),
        "gap_ans_hash": sha256_list(gap_ans),
    }


def fmt_text(s):
    escaped = html_lib.escape(str(s), quote=True)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped)


def render_core_block(core_id, items, data):
    start_marker = f"<!-- GEMINI-TRAIN-START:{core_id} -->"
    end_marker = f"<!-- GEMINI-TRAIN-END:{core_id} -->"
    target_score = html_lib.escape(data.get("target_score", "안정 합격용 서술훈련"))
    updated_at = html_lib.escape(data.get("updated_at", ""))

    cards_html = []
    for idx, it in enumerate(items, 1):
        item_id = html_lib.escape(it.get("id", f"{core_id}-Q{idx}"))
        day_scene = it.get("day_scene", "").strip()
        day_badge = f'<span class="gt-day">{html_lib.escape(day_scene)}</span>' if day_scene else ""
        boxes = it.get("linked_boxes", [])
        box_links = "".join(
            f'<a class="gt-box-link" href="#{html_lib.escape(b)}">기출 {html_lib.escape(re.sub(r"^(bk|qx)-", "", b))} ↓</a>'
            for b in boxes
        )
        s1 = it.get("stage1_understanding", {})
        s2 = it.get("stage2_answer_blueprint", {})
        ex = it.get("exam_model_answer", {})

        steps_li = "".join(f"<li>{fmt_text(st)}</li>" for st in s1.get("derivation_steps", []))
        skel_li = "".join(f"<li>{fmt_text(sk)}</li>" for sk in s2.get("hrdk_skeleton", []))
        kws_html = "".join(
            f'<span class="gt-kw">{html_lib.escape(k)}</span>'
            for k in s2.get("must_keywords", [])
        )
        notes_html = "".join(
            f'<div class="gt-shn">{fmt_text(n)}</div>'
            for n in s2.get("sh_n_notes", [])
        )

        if ex:
            ex_body_li = "".join(f"<li>{fmt_text(bp)}</li>" for bp in ex.get("body_points", []))
            ex_concl_li = "".join(f"<li>{fmt_text(cp)}</li>" for cp in ex.get("conclusion_points", []))
            stage2_summary = "2단계 · 실제 기술사 답안지 형식 모범답안 &amp; 작성법"
            stage2_inner = f"""
      <div class="gt-guide">
        <div class="gt-guide-lbl">✍️ 답안 작성법 (채점관 공략 포인트)</div>
        <div>{fmt_text(ex.get("writing_guide", ""))}</div>
      </div>
      <div class="gt-exam-paper">
        <div class="gt-exam-hd"><span>실제 시험답안지 형식 모범답안 (개조식)</span><span>1.개요 → 2.이론 → 3.수치 → 4.결론</span></div>
        <div class="gt-exam-sec">1. 개요</div>
        <p class="gt-exam-p">{fmt_text(ex.get("overview", ""))}</p>
        <div class="gt-exam-sec">{fmt_text(ex.get("sec2_title", "2. 핵심 원리 및 수식"))}</div>
        <ul class="gt-exam-ul">{ex_body_li}</ul>
        <div class="gt-exam-sec">{fmt_text(ex.get("sec3_title", "3. 정량 수치 검증 및 현장 설비 적용"))}</div>
        <ul class="gt-exam-ul">
          <li><b>정량 수치 검증</b>: {fmt_text(ex.get("calc_line", ""))}</li>
          <li><b>현장 설비 적용</b>: {fmt_text(ex.get("plant_line", ""))}</li>
        </ul>
        <div class="gt-exam-sec">{fmt_text(ex.get("sec4_title", "4. 결론 및 현장 적용 제언"))}</div>
        <ul class="gt-exam-ul">{ex_concl_li}</ul>
      </div>
      <div class="gt-subttl">필수 채점 키워드 체크</div>
      <div class="gt-kws">{kws_html}</div>
      {notes_html}"""
        else:
            stage2_summary = "2단계 · 답안 서술 뼈대"
            stage2_inner = f"""
      <ol class="gt-skel">{skel_li}</ol>
      <div class="gt-kws">{kws_html}</div>
      {notes_html}"""

        card = f"""<article class="gt-card" id="gt-{item_id}">
  <div class="gt-meta">
    <span class="gt-id">{item_id}</span>
    {day_badge}
    {box_links}
  </div>
  <h4 class="gt-q">Q{idx}. {fmt_text(it.get("question", ""))}</h4>
  <div class="gt-intent">
    <div class="gt-intent-lbl">출제 의도 (왜 물어보는가?)</div>
    <p>{fmt_text(it.get("exam_intent", ""))}</p>
  </div>
  <details class="gt-sec" open>
    <summary>1단계 · 원리 이해 및 생략 없는 유도</summary>
    <div class="gt-body">
      <div class="gt-subttl">핵심 물리 직관</div>
      <p>{fmt_text(s1.get("intuition", ""))}</p>
      <div class="gt-subttl">단계별 수식 유도</div>
      <ol class="gt-steps">{steps_li}</ol>
    </div>
  </details>
  <details class="gt-sec">
    <summary>실전 수치 계산 &amp; 현장 설비 매칭</summary>
    <div class="gt-body">
      <div class="gt-subttl">실전 수치 시뮬레이션</div>
      <p class="gt-calc">{fmt_text(s1.get("worked_example", ""))}</p>
      <div class="gt-subttl">현장 설비 매칭</div>
      <p class="gt-plant">{fmt_text(s1.get("plant_matching", ""))}</p>
    </div>
  </details>
  <details class="gt-sec">
    <summary>{stage2_summary}</summary>
    <div class="gt-body">{stage2_inner}
    </div>
  </details>
</article>"""
        cards_html.append(card)

    block = f"""{start_marker}
<div class="gem-train-wrap" data-core="{html_lib.escape(core_id)}">
  <div class="gt-head">
    <span class="gt-badge">Gemini ver. 서술훈련</span>
    <span class="gt-sub">{target_score} ({len(items)}문항{(' · ' + updated_at) if updated_at else ''})</span>
  </div>
  {"".join(cards_html)}
</div>
{end_marker}"""
    return block


def find_target_html(theme_file):
    want = unicodedata.normalize("NFC", theme_file)
    for fname in os.listdir(BASE_DIR):
        if unicodedata.normalize("NFC", fname) == want:
            return os.path.join(BASE_DIR, fname)
    return None


def upsert_marker_block(html_text, start_marker, end_marker, new_block, anchor_tag):
    pattern = re.compile(re.escape(start_marker) + r".*?" + re.escape(end_marker), re.S)
    if pattern.search(html_text):
        return pattern.sub(lambda _m: new_block, html_text, count=1)
    idx = html_text.rfind(anchor_tag)
    if idx == -1:
        raise RuntimeError(f"Anchor tag {anchor_tag} not found")
    return html_text[:idx] + "\n" + new_block + "\n" + html_text[idx:]


def inject_into_section(html_text, core_id, block):
    start_marker = f"<!-- GEMINI-TRAIN-START:{core_id} -->"
    end_marker = f"<!-- GEMINI-TRAIN-END:{core_id} -->"

    # 1) Already injected -> replace cleanly in-place
    marker_pat = re.compile(re.escape(start_marker) + r".*?" + re.escape(end_marker), re.S)
    if marker_pat.search(html_text):
        return marker_pat.sub(lambda _m: block, html_text, count=1)

    # 2) Find <section id="{core_id}"> ... </section>
    sec_m = re.search(r'<section\s+id="' + re.escape(core_id) + r'"[^>]*>', html_text)
    if not sec_m:
        raise RuntimeError(f'<section id="{core_id}"> not found')
    sec_start = sec_m.start()
    sec_end = html_text.find("</section>", sec_start)
    if sec_end == -1:
        raise RuntimeError(f"</section> for {core_id} not found")

    sec_slice = html_text[sec_start:sec_end]

    # 3) Find STEP 4's <div class="feyn">...</div> inside this section
    feyn_pos = sec_slice.find('<div class="feyn">')
    if feyn_pos != -1:
        depth = 0
        insert_rel = None
        for dm in re.finditer(r'<(/?)div\b[^>]*>', sec_slice[feyn_pos:]):
            if dm.group(1) == "":
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    insert_rel = feyn_pos + dm.end()
                    break
        if insert_rel is None:
            raise RuntimeError(f"Unclosed <div class='feyn'> in section#{core_id}")
        insert_abs = sec_start + insert_rel
    else:
        # Fallback: right before </section>
        insert_abs = sec_end

    return html_text[:insert_abs] + "\n" + block + "\n" + html_text[insert_abs:]


def process_json(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    theme_file = data.get("theme_file")
    if not theme_file:
        return None
    target_path = find_target_html(theme_file)
    if not target_path:
        print(f"  [SKIP] Target HTML not found for {theme_file}")
        return None

    orig_html = open(target_path, "r", encoding="utf-8").read()
    before = extract_protected_blocks(orig_html)

    new_html = upsert_marker_block(orig_html, HEAD_START, HEAD_END, KATEX_HEAD_BLOCK, "</head>")

    grouped = defaultdict(list)
    for it in data.get("items", []):
        grouped[it["core_id"]].append(it)

    for core_id, items in grouped.items():
        block = render_core_block(core_id, items, data)
        new_html = inject_into_section(new_html, core_id, block)

    new_html = upsert_marker_block(new_html, SCRIPT_START, SCRIPT_END, KATEX_SCRIPT_BLOCK, "</body>")

    after = extract_protected_blocks(new_html)
    if before != after:
        raise RuntimeError(
            f"INTEGRITY ERROR in {theme_file}: protected blocks altered! before={before}, after={after}"
        )

    changed = new_html != orig_html
    if changed:
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(new_html)
    return {
        "theme_file": theme_file,
        "changed": changed,
        "cores": list(grouped.keys()),
        "items": len(data.get("items", [])),
        "protected": after,
    }


def main():
    if not os.path.isdir(GEMINI_DIR):
        print(f"ERROR: Gemini ver. directory not found at {GEMINI_DIR}", file=sys.stderr)
        sys.exit(1)

    json_files = []
    only_theme = None
    if "--theme" in sys.argv:
        ti = sys.argv.index("--theme")
        if ti + 1 < len(sys.argv):
            only_theme = sys.argv[ti + 1].zfill(2)

    for fname in sorted(os.listdir(GEMINI_DIR)):
        nfc = unicodedata.normalize("NFC", fname)
        m = re.match(r"^T(\d+)_.*서술훈련\(Gemini ver\.\)\.json$", nfc)
        if m:
            if only_theme and m.group(1).zfill(2) != only_theme:
                continue
            json_files.append((nfc, os.path.join(GEMINI_DIR, fname)))

    print(f"Found {len(json_files)} Gemini 서술훈련 JSON files.")
    updated = 0
    unchanged = 0
    for nfc, path in json_files:
        res = process_json(path)
        if not res:
            continue
        status = "UPDATED" if res["changed"] else "UNCHANGED (idempotent)"
        if res["changed"]:
            updated += 1
        else:
            unchanged += 1
        p = res["protected"]
        print(
            f"  [{status}] {res['theme_file']} <- {nfc} "
            f"({res['items']} items across {res['cores']} | "
            f"verified mjx={p['mjx_count']}, sheet={p['sheet_count']}, sh-n={p['shn_count']})"
        )

    print(f"\nDone: {updated} updated, {unchanged} unchanged.")


if __name__ == "__main__":
    main()
