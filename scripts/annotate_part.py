#!/usr/bin/env python3
"""
CFMOTO 450MT Mobile-First Human-Clarity Tight-Zoom Annotator (v4.2)
===================================================================
Engineered specifically for MOBILE-FIRST viewing (iPhone Gemini ~345 CSS px chat width)
while remaining crisp & balanced on Desktop (~490 x 540 CSS px):
1. STRICT 1-MECHANISM-PER-IMAGE RULE on a MOBILE-FIRST 1080 x 1224 (9:10) CANVAS:
   - Never stitches multiple panels into a wide collage (which shrinks mobile view into a tiny strip).
   - Tightly crops around the active mechanism (`zoom_box`) so bolts/holes/engravings fill the phone screen.
2. MOBILE-FIRST GIANT FONT-TO-WIDTH RATIO (>= 4.8% Title / >= 3.7% Spec):
   - 52 px Bold Title  -> 16.6 CSS px inline on a 345px iPhone bubble (25+ CSS px on desktop)!
   - 40 px Medium/Bold Spec (auto-wrapped cleanly across 1-2 short lines) -> 12.8 CSS px inline on iPhone!
   - Dedicated Top/Bottom docked cards with angled (`lead_dx`) color-coded leader lines ->
     0% occlusion of CAD drawings or `[A]`, `[B]`, `[1]`, `[2]` callout boxes!
3. MOBILE-RESPONSIVE TOUCH HTML VIEWER (`--html-viewer <out.html>`):
   - 44px touch targets, touch drag/pan + zoom modes, zero horizontal overflow on 360px phones.
"""
import argparse
import base64
import io
import json
import math
import os
import subprocess
import sys
from collections import OrderedDict
from PIL import Image, ImageDraw, ImageFont


def get_font_paths():
    bold_p, med_p = None, None
    try:
        out = subprocess.check_output(["fc-list", ":lang=zh", "file"]).decode("utf-8").splitlines()
        for line in out:
            p = line.split(":")[0].strip()
            if "NotoSansCJK-Bold" in p:
                bold_p = p
            elif "NotoSansCJK-Medium" in p:
                med_p = p
            elif "NotoSansCJK-Regular" in p and not med_p:
                med_p = p
        if not bold_p and out:
            bold_p = out[0].split(":")[0].strip()
    except Exception:
        pass
    return bold_p, (med_p or bold_p)


def hex_rgb(hex_str):
    h = hex_str.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def fit_font(draw, text, font_path, start_px, min_px, max_w):
    sz = start_px
    while sz > min_px:
        f = ImageFont.truetype(font_path, sz)
        if draw.textbbox((0, 0), text, font=f)[2] <= max_w:
            return f
        sz -= 2
    return ImageFont.truetype(font_path, min_px)


def wrap_spec_lines(draw, text, font, max_w):
    """Wraps spec text cleanly onto 1-2 balanced lines so 44px mobile-first text stays huge on 345px phones."""
    if draw.textbbox((0, 0), text, font=font)[2] <= max_w * 0.82 and len(text) <= 20:
        return [text]
    # Prefer natural delimiter splits (' · ', ' / ', ' ')
    for sep in (" · ", " / "):
        if sep in text:
            parts = text.split(sep)
            best = None
            for i in range(1, len(parts)):
                l1 = sep.join(parts[:i])
                l2 = sep.join(parts[i:])
                w1 = draw.textbbox((0, 0), l1, font=font)[2]
                w2 = draw.textbbox((0, 0), l2, font=font)[2]
                if w1 <= max_w and w2 <= max_w:
                    best = [l1, l2]
                    break
            if best:
                return best
    # Character wrap fallback
    lines, cur = [], ""
    for ch in text:
        test = cur + ch
        if draw.textbbox((0, 0), test, font=font)[2] > max_w and cur:
            lines.append(cur)
            cur = ch
        else:
            cur = test
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        lines = [lines[0], "".join(lines[1:])]
    return lines



def format_provenance(hotspots, sources_db, custom_source_note=""):
    """Builds ultra-low-weight watermark text, HTML link, and clickable Markdown footnote."""
    if not hotspots:
        return "", "", ""
    hs0 = hotspots[0]
    src_key = hs0.get("source")
    if src_key and src_key in sources_db:
        s_info = sources_db[src_key]
        page = hs0.get("page")
        t_page = hs0.get("torque_page")
        url = f"{s_info['url']}#page={page}" if page else s_info["url"]
        p_str = f" P.{page}" if page else ""
        watermark = f"出处：{s_info['short']} ({s_info['code']}){p_str}"
        md_parts = [f"[{s_info['short']}{p_str} ↗]({url})"]
        html_parts = [f'<a href="{url}" target="_blank" rel="noopener">{s_info["short"]}{p_str} ↗</a>']
        if t_page:
            t_url = f"{s_info['url']}#page={t_page}"
            md_parts.append(f"[扭矩表 P.{t_page} ↗]({t_url})")
            html_parts.append(f'<a href="{t_url}" target="_blank" rel="noopener">扭矩表 P.{t_page} ↗</a>')
        extra_src = hs0.get("extra_source")
        extra_note = hs0.get("extra_note")
        if extra_src and extra_src in sources_db:
            es = sources_db[extra_src]
            label = extra_note or es["short"]
            md_parts.append(f"[{label} ↗]({es['url']})")
            html_parts.append(f'<a href="{es["url"]}" target="_blank" rel="noopener">{label} ↗</a>')
        elif extra_note:
            md_parts.append(extra_note)
            html_parts.append(extra_note)
        return watermark, "*出处：" + " · ".join(md_parts) + "*", "出处：" + " · ".join(html_parts)
    if custom_source_note:
        return f"出处：{custom_source_note}", f"*出处：{custom_source_note}*", f"出处：{custom_source_note}"
    return "出处：车主实车拍摄实时标定", "*出处：车主实车拍摄实时标定*", "出处：车主实车拍摄实时标定"


def clean_manual_border(im, margin=24):
    """Erases only full-span outer manual frame border lines (>70% dark span) without clipping CAD arrows."""
    im = im.copy()
    gray = im.convert("L")
    w, h = im.size
    px = gray.load()
    d = ImageDraw.Draw(im)
    for y in list(range(min(margin, h))) + list(range(max(0, h - margin), h)):
        dark = sum(1 for x in range(w) if px[x, y] < 190)
        if dark > w * 0.55:
            for dy in (-1, 0, 1):
                if 0 <= y + dy < h:
                    d.line([(0, y + dy), (w - 1, y + dy)], fill=(255, 255, 255))
    for x in list(range(min(margin, w))) + list(range(max(0, w - margin), w)):
        dark = sum(1 for y in range(h) if px[x, y] < 190)
        if dark > h * 0.55:
            for dx in (-1, 0, 1):
                if 0 <= x + dx < w:
                    d.line([(x + dx, 0), (x + dx, h - 1)], fill=(255, 255, 255))
    return im


def crop_padded(im, box, bg=(255, 255, 255)):
    x0, y0, x1, y1 = [int(round(v)) for v in box]
    cw, ch = max(1, x1 - x0), max(1, y1 - y0)
    out_im = Image.new("RGB", (cw, ch), bg)
    sx0, sy0 = max(0, x0), max(0, y0)
    sx1, sy1 = min(im.width, x1), min(im.height, y1)
    if sx1 > sx0 and sy1 > sy0:
        sub = im.crop((sx0, sy0, sx1, sy1))
        out_im.paste(sub, (sx0 - x0, sy0 - y0))
    return out_im


def auto_zoom_box(im_size, hotspots, pad_ratio=0.36):
    w, h = im_size
    xs, ys = [], []
    for hs in hotspots:
        if "zoom_box" in hs and hs["zoom_box"]:
            zx0, zy0, zx1, zy1 = hs["zoom_box"]
            xs.extend([zx0, zx1])
            ys.extend([zy0, zy1])
        else:
            for ax, ay, ar in [a[:3] for a in hs["anchors"]]:
                span = max(180, ar * 3.2)
                xs.extend([ax - span, ax + span])
                ys.extend([ay - span, ay + span])
    if not xs:
        return [0, 0, w, h]
    x0, x1 = min(xs), max(xs)
    y0, y1 = min(ys), max(ys)
    if not any("zoom_box" in hs for hs in hotspots):
        px = (x1 - x0) * pad_ratio
        py = (y1 - y0) * pad_ratio
        x0, x1 = max(0, x0 - px), min(w, x1 + px)
        y0, y1 = max(0, y0 - py), min(h, y1 + py)
    return [x0, y0, x1, y1]


def measure_card_height(draw, hs, bold_p, med_p, max_text_w):
    f_t = fit_font(draw, hs["title"], bold_p, 52, 40, max_text_w)
    f_s = ImageFont.truetype(bold_p, 43)
    lines = wrap_spec_lines(draw, hs["spec"], f_s, max_text_w)
    longest = max(lines, key=lambda x: draw.textbbox((0, 0), x, font=f_s)[2])
    if draw.textbbox((0, 0), longest, font=f_s)[2] > max_text_w:
        f_s = fit_font(draw, longest, bold_p, 42, 34, max_text_w)
    card_h = 172 if len(lines) == 1 else 232
    return card_h, f_t, f_s, lines


def render_single_zoom_card(im, hotspots, is_manual_panel=True, full_frame=False, watermark='', W=1080, H=1224):
    """
    Renders ONE focused mechanism onto a Mobile-First 1080 x 1224 (9:10) card:
    - 50px Bold Title (= 16.0 CSS px on 345px iPhone inline, 23+ CSS px on desktop)
    - 38px Medium/Bold Spec across 1-2 lines (= 12.2 CSS px on 345px iPhone inline, 18+ CSS px on desktop)
    - Docked Top/Bottom cards with angled direct leader lines -> 0% occlusion of CAD parts/labels!
    """
    bold_p, med_p = get_font_paths()
    work_im = clean_manual_border(im) if is_manual_panel else im.copy()
    bg_col = (255, 255, 255) if is_manual_panel else (248, 250, 252)

    canvas = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(canvas)

    pad = 20
    card_w = W - pad * 2
    max_text_w = card_w - 64
    active_hs = list(hotspots[:2])
    zbox = [0, 0, work_im.width, work_im.height] if full_frame else auto_zoom_box(work_im.size, active_hs)
    zy_mid = (zbox[1] + zbox[3]) / 2.0

    if len(active_hs) == 1:
        hs0 = active_hs[0]
        dock = hs0.get("dock")
        if dock not in ("top", "bottom"):
            avg_y = sum(a[1] for a in hs0["anchors"]) / len(hs0["anchors"])
            dock = "top" if avg_y < zy_mid else "bottom"
        ch0, ft0, fs0, lines0 = measure_card_height(draw, hs0, bold_p, med_p, max_text_w)
        card_layouts = [(ch0, ft0, fs0, lines0)]
        if dock == "top":
            card_rects = [(pad, pad, W - pad, pad + ch0)]
            stage_y0 = pad + ch0 + 12
            bot_pad = pad + (26 if watermark else 0)
            stage_y1 = H - bot_pad
        else:
            bot_pad = pad + (26 if watermark else 0)
            stage_y0 = pad
            stage_y1 = H - ch0 - bot_pad - 12
            card_rects = [(pad, H - ch0 - bot_pad, W - pad, H - bot_pad)]
    else:
        if active_hs[0].get("dock") == "bottom" or active_hs[1].get("dock") == "top":
            active_hs = [active_hs[1], active_hs[0]]
        elif not active_hs[0].get("dock") and not active_hs[1].get("dock"):
            y0 = sum(a[1] for a in active_hs[0]["anchors"]) / len(active_hs[0]["anchors"])
            y1 = sum(a[1] for a in active_hs[1]["anchors"]) / len(active_hs[1]["anchors"])
            if y0 > y1:
                active_hs = [active_hs[1], active_hs[0]]
        ch0, ft0, fs0, lines0 = measure_card_height(draw, active_hs[0], bold_p, med_p, max_text_w)
        ch1, ft1, fs1, lines1 = measure_card_height(draw, active_hs[1], bold_p, med_p, max_text_w)
        card_layouts = [(ch0, ft0, fs0, lines0), (ch1, ft1, fs1, lines1)]
        bot_pad = pad + (26 if watermark else 0)
        card_rects = [
            (pad, pad, W - pad, pad + ch0),
            (pad, H - ch1 - bot_pad, W - pad, H - bot_pad),
        ]
        stage_y0 = pad + ch0 + 12
        stage_y1 = H - ch1 - bot_pad - 12

    stage_w = W - pad * 2
    stage_h = stage_y1 - stage_y0
    zx0, zy0, zx1, zy1 = zbox
    zw, zh = max(1.0, zx1 - zx0), max(1.0, zy1 - zy0)
    target_ar = stage_w / stage_h
    cur_ar = zw / zh
    if cur_ar < target_ar:
        new_zw = zh * target_ar
        cx = (zx0 + zx1) / 2.0
        zx0, zx1 = cx - new_zw / 2.0, cx + new_zw / 2.0
    else:
        new_zh = zw / target_ar
        cy = (zy0 + zy1) / 2.0
        zy0, zy1 = cy - new_zh / 2.0, cy + new_zh / 2.0

    cropped = crop_padded(work_im, (zx0, zy0, zx1, zy1), bg=bg_col)
    scale = stage_w / cropped.width
    resized = cropped.resize((stage_w, stage_h), Image.Resampling.LANCZOS)
    canvas.paste(resized, (pad, stage_y0))
    draw.rounded_rectangle([pad, stage_y0, pad + stage_w, stage_y1], radius=18, outline=(226, 232, 240), width=3)

    for idx, hs in enumerate(active_hs):
        col = hex_rgb(hs["color"])
        cx0, cy0, cx1, cy1 = card_rects[idx]
        _, f_t, f_s, spec_lines = card_layouts[idx]
        is_top_card = (cy1 <= stage_y0 + 20)

        for anc in hs["anchors"]:
            ax, ay, ar = anc[0], anc[1], anc[2]
            lead_dx = anc[3] if len(anc) > 3 else 0
            sax = pad + (ax - zx0) * scale
            say = stage_y0 + (ay - zy0) * scale
            sar = max(24.0, ar * scale)
            lx_card = max(cx0 + 76, min(cx1 - 76, sax + lead_dx * scale))
            ly_card = cy1 if is_top_card else cy0

            dx, dy = lx_card - sax, ly_card - say
            dist = math.hypot(dx, dy) or 1.0
            rx_edge = sax + (dx / dist) * (sar + 4)
            ry_edge = say + (dy / dist) * (sar + 4)

            draw.line([(rx_edge, ry_edge), (lx_card, ly_card)], fill=(255, 255, 255), width=14)
            draw.line([(rx_edge, ry_edge), (lx_card, ly_card)], fill=col, width=7)
            draw.ellipse([sax - sar - 4, say - sar - 4, sax + sar + 4, say + sar + 4],
                         outline=(255, 255, 255), width=14)
            draw.ellipse([sax - sar, say - sar, sax + sar, say + sar],
                         outline=col, width=7)
            if sar <= 44:
                draw.ellipse([sax - 7, say - 7, sax + 7, say + 7], fill=col)

        draw.rounded_rectangle([cx0, cy0, cx1, cy1], radius=20, fill=(248, 250, 252), outline=col, width=6)
        draw.rounded_rectangle([cx0 + 12, cy0 + 16, cx0 + 28, cy1 - 16], radius=7, fill=col)

        draw.text((cx0 + 44, cy0 + 18), hs["title"], font=f_t, fill=col)
        sy = cy0 + 94
        for line in spec_lines:
            draw.text((cx0 + 44, sy), line, font=f_s, fill=(15, 23, 42))
            sy += 56

    if watermark:
        f_wm = ImageFont.truetype(med_p, 22)
        wb = draw.textbbox((0, 0), watermark, font=f_wm)
        draw.text((W - pad - (wb[2] - wb[0]) - 6, H - 34), watermark, font=f_wm, fill=(148, 163, 184))
    return canvas


def build_standalone_html_viewer(doc_title, panels_list, out_html_path, sources_db=None):
    """Outputs a mobile-first, touch-friendly standalone HTML interactive pan-and-zoom viewer."""
    js_panels = []
    for p in panels_list:
        buf = io.BytesIO()
        clean_im = clean_manual_border(p["image"]) if p.get("is_manual", True) else p["image"]
        clean_im.save(buf, format="WEBP", quality=90, method=6)
        b64 = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
        zbox = auto_zoom_box(clean_im.size, p["hotspots"])
        js_panels.append({
            "tab": p["title"],
            "w": clean_im.width,
            "h": clean_im.height,
            "zoom_box": [round(v, 1) for v in zbox],
            "b64": b64,
            "prov_html": format_provenance(p["hotspots"], sources_db or {})[2],
            "items": p["hotspots"],
        })

    payload_json = json.dumps(js_panels, ensure_ascii=False)
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=5">
  <title>{doc_title}</title>
  <style>
    :root {{
      --bg: #f8fafc; --card: #ffffff; --ink: #0f172a; --muted: #475569;
      --line: #cbd5e1; --primary: #0f172a; --primary-ink: #ffffff;
    }}
    *, *::before, *::after {{ box-sizing: border-box; }}
    body {{
      margin: 0; padding: 12px; background: var(--bg); color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans CJK SC", system-ui, sans-serif;
    }}
    .shell {{
      max-width: 920px; margin: 0 auto; background: var(--card);
      border: 1px solid var(--line); border-radius: 18px; padding: 14px;
      box-shadow: 0 4px 20px rgba(15, 23, 42, 0.06);
    }}
    .hdr-title {{ font-size: 18px; font-weight: 700; margin: 0 0 12px 0; line-height: 1.35; }}
    .controls {{ display: flex; flex-direction: column; gap: 10px; margin-bottom: 12px; }}
    .tabs {{ display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; -webkit-overflow-scrolling: touch; }}
    .tab-btn {{
      flex: 0 0 auto; min-height: 40px; border: 1.5px solid var(--line); background: #f1f5f9;
      color: var(--ink); font-size: 15px; font-weight: 600; padding: 8px 14px; border-radius: 999px; cursor: pointer;
    }}
    .tab-btn.active {{ background: var(--primary); border-color: var(--primary); color: var(--primary-ink); }}
    .zoom-group {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }}
    .z-btn {{
      min-height: 40px; border: 1.5px solid var(--line); background: #ffffff;
      color: var(--ink); font-size: 14px; font-weight: 600; border-radius: 10px; cursor: pointer;
    }}
    .z-btn.active {{ background: #0284c7; border-color: #0284c7; color: #ffffff; }}
    .viewport {{
      position: relative; width: 100%; height: min(62vh, 460px); background: #ffffff;
      border: 1.5px solid var(--line); border-radius: 14px; overflow: hidden;
      touch-action: none; user-select: none; cursor: grab;
    }}
    .svg-stage {{ width: 100%; height: 100%; display: block; }}
    .hint {{
      position: absolute; right: 10px; bottom: 8px; background: rgba(15, 23, 42, 0.78);
      color: #ffffff; font-size: 12px; padding: 4px 10px; border-radius: 999px; pointer-events: none;
    }}
    .cards {{ display: grid; grid-template-columns: 1fr; gap: 10px; margin-top: 12px; }}
    .card {{
      display: flex; align-items: flex-start; gap: 12px; padding: 14px;
      border-radius: 14px; background: #f8fafc; border: 2px solid var(--line);
    }}
    .badge {{
      flex: 0 0 30px; height: 30px; border-radius: 999px; display: flex;
      align-items: center; justify-content: center; color: #ffffff; font-weight: 700; font-size: 15px;
    }}
    .c-title {{ font-size: 17px; font-weight: 700; margin: 0 0 4px 0; line-height: 1.3; }}
    .c-spec {{ font-size: 15px; font-weight: 500; color: #1e293b; margin: 0; line-height: 1.45; }}
    .prov-foot {{ margin-top: 10px; text-align: right; font-size: 12px; color: #94a3b8; line-height: 1.4; }}
    .prov-foot a {{ color: #94a3b8; text-decoration: underline; text-underline-offset: 2px; }}
    .prov-foot a:hover {{ color: #64748b; }}
  </style>
</head>
<body>
  <div class="shell">
    <h1 class="hdr-title">{doc_title}</h1>
    <div class="controls">
      <div class="tabs" id="tabs"></div>
      <div class="zoom-group">
        <button type="button" class="z-btn active" data-mode="focus">特写对焦</button>
        <button type="button" class="z-btn" data-mode="full">全景 1x</button>
        <button type="button" class="z-btn" data-mode="deep">微距 2.5x</button>
      </div>
    </div>
    <div class="viewport" id="viewport">
      <svg id="stage" class="svg-stage" xmlns="http://www.w3.org/2000/svg"></svg>
      <div class="hint">单指拖拽平移 · 滚轮缩放</div>
    </div>
    <div class="cards" id="cards"></div>
    <div class="prov-foot" id="prov-foot"></div>
  </div>
  <script>
    const PANELS = {payload_json};
    let curIdx = 0, vb = [0, 0, 960, 720], dragging = false, lastX = 0, lastY = 0;
    const tabsEl = document.getElementById("tabs"), stageEl = document.getElementById("stage");
    const cardsEl = document.getElementById("cards"), vpEl = document.getElementById("viewport"), provEl = document.getElementById("prov-foot");
    const zBtns = Array.from(document.querySelectorAll(".z-btn"));

    function applyViewBox() {{ stageEl.setAttribute("viewBox", vb.map(v => v.toFixed(1)).join(" ")); }}

    function setZoomMode(mode) {{
      zBtns.forEach(b => b.classList.toggle("active", b.dataset.mode === mode));
      const p = PANELS[curIdx];
      if (mode === "full") vb = [0, 0, p.w, p.h];
      else if (mode === "focus") {{ const [x0, y0, x1, y1] = p.zoom_box; vb = [x0, y0, x1 - x0, y1 - y0]; }}
      else {{ const a = p.items[0].anchors[0], zw = p.w / 2.5, zh = p.h / 2.5; vb = [a[0] - zw / 2, a[1] - zh / 2, zw, zh]; }}
      applyViewBox();
    }}

    function renderTab(idx) {{
      curIdx = idx;
      Array.from(tabsEl.children).forEach((b, i) => b.classList.toggle("active", i === idx));
      const p = PANELS[idx];
      let svgHtml = `<image href="${{p.b64}}" x="0" y="0" width="${{p.w}}" height="${{p.h}}" />`;
      p.items.forEach((hs, i) => {{
        const num = String(i + 1);
        hs.anchors.forEach(([ax, ay, ar]) => {{
          const r = Math.max(20, ar);
          svgHtml += `
            <circle cx="${{ax}}" cy="${{ay}}" r="${{r}}" fill="none" stroke="#ffffff" stroke-width="10"/>
            <circle cx="${{ax}}" cy="${{ay}}" r="${{r}}" fill="none" stroke="${{hs.color}}" stroke-width="5.5"/>
            <circle cx="${{ax + r * 0.78}}" cy="${{ay - r * 0.78}}" r="20" fill="${{hs.color}}" stroke="#ffffff" stroke-width="3.5"/>
            <text x="${{ax + r * 0.78}}" y="${{ay - r * 0.78 + 6}}" text-anchor="middle" fill="#ffffff" font-size="18" font-weight="700">${{num}}</text>
          `;
        }});
      }});
      stageEl.innerHTML = svgHtml;
      cardsEl.innerHTML = p.items.map((hs, i) => `
        <div class="card" style="border-color:${{hs.color}}">
          <div class="badge" style="background:${{hs.color}}">${{i + 1}}</div>
          <div>
            <p class="c-title" style="color:${{hs.color}}">${{hs.title}}</p>
            <p class="c-spec">${{hs.spec}}</p>
          </div>
        </div>
      `).join("");
      provEl.innerHTML = p.prov_html || "";
      setZoomMode("focus");
    }}

    PANELS.forEach((p, i) => {{
      const b = document.createElement("button");
      b.type = "button"; b.className = "tab-btn"; b.textContent = p.tab;
      b.onclick = () => renderTab(i); tabsEl.appendChild(b);
    }});
    zBtns.forEach(b => b.addEventListener("click", () => setZoomMode(b.dataset.mode)));

    vpEl.addEventListener("pointerdown", e => {{ dragging = true; lastX = e.clientX; lastY = e.clientY; vpEl.setPointerCapture(e.pointerId); }});
    vpEl.addEventListener("pointermove", e => {{
      if (!dragging) return;
      const rect = vpEl.getBoundingClientRect();
      vb[0] -= (e.clientX - lastX) * (vb[2] / rect.width);
      vb[1] -= (e.clientY - lastY) * (vb[3] / rect.height);
      lastX = e.clientX; lastY = e.clientY; applyViewBox();
    }});
    vpEl.addEventListener("pointerup", () => {{ dragging = false; }});
    vpEl.addEventListener("wheel", e => {{
      e.preventDefault();
      const factor = e.deltaY > 0 ? 1.15 : 0.87, rect = vpEl.getBoundingClientRect();
      const mx = (e.clientX - rect.left) / rect.width, my = (e.clientY - rect.top) / rect.height;
      const nw = Math.max(140, Math.min(1400, vb[2] * factor)), nh = Math.max(110, Math.min(1100, vb[3] * factor));
      vb[0] += (vb[2] - nw) * mx; vb[1] += (vb[3] - nh) * my; vb[2] = nw; vb[3] = nh; applyViewBox();
    }}, {{ passive: false }});

    renderTab(0);
  </script>
</body>
</html>
"""
    os.makedirs(os.path.dirname(os.path.abspath(out_html_path)), exist_ok=True)
    with open(out_html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Saved Mobile-First HTML Viewer -> {out_html_path} ({os.path.getsize(out_html_path)/1024:.0f} KB)")


def print_library_index(skill_root, db):
    panels_dir = os.path.join(skill_root, "assets", "panels")
    diags_dir = os.path.join(skill_root, "assets", "diagrams")
    refs_dir = os.path.join(skill_root, "references")
    all_panels = sorted(os.listdir(panels_dir)) if os.path.isdir(panels_dir) else []
    all_diags = sorted(os.listdir(diags_dir)) if os.path.isdir(diags_dir) else []
    all_refs = sorted(os.listdir(refs_dir)) if os.path.isdir(refs_dir) else []

    used_panels = set()
    total_hs = 0
    for d_info in db.get("diagrams", {}).values():
        for hs in d_info.get("hotspots", {}).values():
            total_hs += 1
            used_panels.add(os.path.basename(hs["panel_file"]))

    reserve_panels = [p for p in all_panels if p not in used_panels]
    real_photos = [p for p in all_panels if p.startswith("photo_")]

    print(f"=== CFMOTO 450MT Mobile-First Library Index (v{db.get('version', '?')}) ===")
    print(f"Subsystems: {len(db.get('diagrams', {}))} | Calibrated Hotspots: {total_hs}")
    print(f"Master Panels: {len(all_panels)} ({len(used_panels)} active, {len(reserve_panels)} reserve, {len(real_photos)} real-bike photos)")
    print(f"Overview Sheets: {len(all_diags)} | Reference Docs: {len(all_refs)} ({', '.join(all_refs)})")
    print("-" * 72)
    for d_id, d_info in db.get("diagrams", {}).items():
        print(f"[{d_id}] {d_info['title']} ({len(d_info['hotspots'])} hotspots)")
        for k, v in d_info["hotspots"].items():
            zb = v.get("zoom_box", "auto")
            dk = v.get("dock", "auto")
            print(f"  * {k:22s} | {v['panel_file']:34s} | dock={dk:6s} | zoom={zb}")
    if reserve_panels:
        print("-" * 72)
        print("Reserve Unbound Panels:", ", ".join(reserve_panels))


def draw_calib_grid(img_path, out_path, target_w=1200):
    im = Image.open(img_path).convert("RGB")
    w, h = im.size
    if w != target_w:
        nh = int(h * (target_w / w))
        im = im.resize((target_w, nh), Image.Resampling.LANCZOS)
        w, h = im.size
    draw = ImageDraw.Draw(im)
    for x in range(0, w, 50):
        major = (x % 100 == 0)
        draw.line([(x, 0), (x, h)], fill=(220, 38, 38) if major else (59, 130, 246), width=2 if major else 1)
        if major:
            draw.rectangle([x + 2, 2, x + 42, 18], fill=(255, 255, 210))
            draw.text((x + 4, 4), str(x), fill=(180, 0, 0))
    for y in range(0, h, 50):
        major = (y % 100 == 0)
        draw.line([(0, y), (w, y)], fill=(220, 38, 38) if major else (59, 130, 246), width=2 if major else 1)
        if major:
            draw.rectangle([2, y + 2, 42, y + 18], fill=(255, 255, 210))
            draw.text((4, y + 4), str(y), fill=(0, 70, 180))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    im.save(out_path, format="PNG", optimize=True)
    print(f"Saved 1200px calibration grid ({w}x{h}) -> {out_path}")


def save_image(im, out_path):
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    if out_path.lower().endswith((".jpg", ".jpeg")):
        im.save(out_path, format="JPEG", quality=94, subsampling=0, optimize=True)
    else:
        im.save(out_path, format="PNG", optimize=True)
    print(f"Saved 1080x1224 Mobile-First Zoom Card -> {out_path} ({os.path.getsize(out_path)/1024:.0f} KB)")


def main():
    parser = argparse.ArgumentParser(description="CFMOTO 450MT Mobile-First Tight-Zoom Annotator (v4.2)")
    parser.add_argument("--skill-root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    parser.add_argument("--list", action="store_true", help="List available diagrams and hotspot keys")
    parser.add_argument("--index", action="store_true", help="Print full library asset & hotspot audit index")
    parser.add_argument("--diagram", help="Diagram ID in hotspots.json")
    parser.add_argument("--parts", help="Comma-separated hotspot keys (or 'all' with --diagram)")
    parser.add_argument("--image", help="Custom image path (e.g. user-uploaded bike photo)")
    parser.add_argument("--title", default="春风 450MT 部件定位与扭矩图解", help="Title for HTML viewer")
    parser.add_argument("--grid", help="Output a 1200px-wide coordinate calibration grid PNG")
    parser.add_argument("--custom", action="append", default=[],
                        help="Custom callout on 1200px grid: 'x,y,r,Title,Spec|#hexcolor'")
    parser.add_argument("--full-frame", action="store_true", help="Disable auto tight-zoom crop on custom photos")
    parser.add_argument("--source-note", default="", help="Optional provenance note for custom photos")
    parser.add_argument("--out", help="Output image path (if multiple panels match, emits <stem>_01.jpg, ...)")
    parser.add_argument("--html-viewer", help="Optional output path for standalone mobile-first HTML viewer")
    args = parser.parse_args()

    hs_path = os.path.join(args.skill_root, "assets", "hotspots.json")
    db = json.load(open(hs_path, "r", encoding="utf-8")) if os.path.exists(hs_path) else {"diagrams": {}}

    if args.index:
        print_library_index(args.skill_root, db)
        return

    if args.list:
        for d_id, d_info in db["diagrams"].items():
            print(f"[{d_id}] {d_info['title']}")
            for k, v in d_info["hotspots"].items():
                print(f"   - {k}: {v['title']} -> {v['spec']}")
        return

    if args.image and args.grid:
        draw_calib_grid(args.image, args.grid, target_w=1200)
        return

    if not args.out and not args.html_viewer:
        parser.error("At least one of --out or --html-viewer is required")

    panels_list = []
    doc_title = args.title

    if args.parts:
        req_keys = [k.strip() for k in args.parts.split(",") if k.strip()]
        chosen_diag = args.diagram
        if not chosen_diag:
            for d_id, d_info in db["diagrams"].items():
                if any(rk in d_info["hotspots"] for rk in req_keys):
                    chosen_diag = d_id
                    break
        if not chosen_diag or chosen_diag not in db["diagrams"]:
            sys.exit(f"Unknown diagram or hotspot keys: {args.parts}")
        d_info = db["diagrams"][chosen_diag]
        doc_title = d_info["title"]
        if req_keys == ["all"]:
            req_keys = list(d_info["hotspots"].keys())

        panels_map = OrderedDict()
        for rk in req_keys:
            if rk not in d_info["hotspots"]:
                sys.exit(f"Hotspot '{rk}' not in '{chosen_diag}'")
            raw_hs = dict(d_info["hotspots"][rk])
            pf = raw_hs["panel_file"]
            if pf not in panels_map:
                panels_map[pf] = {
                    "slug": os.path.splitext(os.path.basename(pf))[0],
                    "title": raw_hs["panel_title"],
                    "image": Image.open(os.path.join(args.skill_root, pf)).convert("RGB"),
                    "is_manual": True,
                    "hotspots": [],
                }
            panels_map[pf]["hotspots"].append(raw_hs)
        panels_list = list(panels_map.values())

    elif args.image and args.custom:
        src_im = Image.open(args.image).convert("RGB")
        if src_im.size[0] != 1200:
            nh = int(src_im.size[1] * (1200 / src_im.size[0]))
            src_im = src_im.resize((1200, nh), Image.Resampling.LANCZOS)
        palette = ["#be123c", "#0369a1", "#c2410c", "#15803d", "#6d28d9"]
        hotspots = []
        for idx, spec_str in enumerate(args.custom):
            color = palette[idx % len(palette)]
            if "|" in spec_str:
                spec_str, color = spec_str.rsplit("|", 1)
            tokens = spec_str.split(",")
            if len(tokens) >= 7:
                ax, ay, ar = [int(float(v)) for v in tokens[:3]]
                t_str, s_str = tokens[5].strip(), ",".join(tokens[6:]).strip()
            elif len(tokens) >= 5:
                ax, ay, ar = [int(float(v)) for v in tokens[:3]]
                t_str, s_str = tokens[3].strip(), ",".join(tokens[4:]).strip()
            else:
                sys.exit(f"Invalid --custom format: {spec_str}")
            hotspots.append({"title": t_str, "spec": s_str, "color": color.strip(), "anchors": [[ax, ay, ar]]})
        for c_idx in range(0, len(hotspots), 2):
            chunk = hotspots[c_idx:c_idx + 2]
            panels_list.append({"slug": f"photo_{c_idx // 2 + 1}", "title": chunk[0]["title"], "image": src_im, "is_manual": False, "hotspots": chunk})
    else:
        sys.exit("Provide --parts or (--image and --custom)")

    sources_db = db.get("sources", {})
    if args.out:
        if len(panels_list) == 1:
            p = panels_list[0]
            wm, md_prov, _ = format_provenance(p["hotspots"], sources_db, args.source_note)
            card_im = render_single_zoom_card(p["image"], p["hotspots"], is_manual_panel=p["is_manual"], full_frame=args.full_frame, watermark=wm)
            save_image(card_im, args.out)
            print(f"Low-Weight Provenance Markdown: {md_prov}")
        else:
            stem, ext = os.path.splitext(args.out)
            ext = ext or ".jpg"
            for idx, p in enumerate(panels_list, start=1):
                out_p = f"{stem}_{idx:02d}_{p['slug']}{ext}"
                wm, md_prov, _ = format_provenance(p["hotspots"], sources_db, args.source_note)
                card_im = render_single_zoom_card(p["image"], p["hotspots"], is_manual_panel=p["is_manual"], full_frame=args.full_frame, watermark=wm)
                save_image(card_im, out_p)
                print(f"Low-Weight Provenance Markdown ({idx:02d}): {md_prov}")

    if args.html_viewer:
        build_standalone_html_viewer(doc_title, panels_list, args.html_viewer, sources_db=sources_db)


if __name__ == "__main__":
    main()
