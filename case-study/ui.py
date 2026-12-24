"""MagicAI design system: light creative-studio UI, chromatic accents."""
C = dict(white="#F8F7FF", carbon="#1B1730", violet="#6B4EFF", peri="#BDB0FF", verm="#FF714D", ice="#CDEBFF",
         card="#FFFFFF", line="#E6E2F5", mute="#6E6888", soft="#EFECFF", dark2="#262040")

FONTS = "".join(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(fonts/{f}-latin-{w}-normal.woff2) format('woff2')}}"
                for fam, f in (("Unb", "unbounded"), ("Man", "manrope")) for w in (400, 500, 600, 700, 800))

BASE_CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#dcd8ee;font-family:Man,sans-serif;color:{C['carbon']};-webkit-font-smoothing:antialiased}}
.u{{font-family:Unb,sans-serif;letter-spacing:-.03em}}
.mu{{color:{C['mute']}}} .vi{{color:{C['violet']}}} .ve{{color:{C['verm']}}}
.screen{{width:390px;height:844px;background:{C['white']};position:relative;overflow:hidden;display:flex;flex-direction:column}}
.screen.dark{{background:{C['carbon']};color:#fff}}
.sb{{height:47px;flex:none;display:flex;align-items:center;justify-content:space-between;padding:6px 26px 0 34px;font:700 15px Man}}
.sb i{{display:flex;gap:6px;align-items:center}}
.top{{display:flex;align-items:center;justify-content:space-between;padding:4px 18px 12px}}
.top h1{{font:700 22px Man;letter-spacing:-.02em}}
.top .sub{{font:500 12.5px Man;color:{C['mute']};margin-top:1px}}
.dark .top .sub{{color:#A9A2C8}}
.ib{{width:40px;height:40px;border-radius:13px;background:#fff;border:1px solid {C['line']};display:grid;place-items:center;flex:none;position:relative}}
.dark .ib{{background:{C['dark2']};border-color:#352d57}}
.body{{flex:1;overflow:hidden;padding:0 18px;display:flex;flex-direction:column;gap:12px}}
.card{{background:#fff;border:1px solid {C['line']};border-radius:20px;padding:14px}}
.dark .card{{background:{C['dark2']};border-color:#352d57}}
.row{{display:flex;align-items:center;justify-content:space-between;gap:10px}}
.lab{{font:700 10.5px Man;letter-spacing:.1em;text-transform:uppercase;color:{C['mute']}}}
.dark .lab{{color:#A9A2C8}}
.chip{{display:inline-flex;align-items:center;gap:6px;font:600 12.5px Man;padding:8px 12px;border-radius:12px;background:#fff;border:1px solid {C['line']};white-space:nowrap}}
.chip.on{{background:{C['violet']};color:#fff;border-color:{C['violet']}}}
.chip.p{{background:{C['peri']};border-color:{C['peri']}}} .chip.i{{background:{C['ice']};border-color:{C['ice']}}} .chip.o{{background:{C['verm']};color:#fff;border-color:{C['verm']}}}
.dark .chip{{background:{C['dark2']};border-color:#352d57;color:#fff}}
.btn{{height:52px;border-radius:16px;display:flex;align-items:center;justify-content:center;gap:8px;font:700 15.5px Man;background:{C['violet']};color:#fff}}
.btn.k{{background:{C['carbon']}}} .btn.o{{background:transparent;border:1.5px solid {C['line']};color:{C['carbon']}}} .btn.w{{background:#fff;color:{C['carbon']};border:1px solid {C['line']}}}
.dark .btn.o{{color:#fff;border-color:#3d3466}}
.nav{{height:86px;flex:none;background:#fff;border-top:1px solid {C['line']};display:flex;justify-content:space-around;padding:10px 4px 0}}
.dark .nav{{background:#15112a;border-color:#2c2549}}
.nav div{{display:flex;flex-direction:column;align-items:center;gap:4px;font:600 10.5px Man;color:{C['mute']};width:62px}}
.nav div.on{{color:{C['violet']}}}
.nav .mk{{width:52px;height:52px;border-radius:17px;background:{C['carbon']};display:grid;place-items:center;margin-top:-4px}}
.home{{position:absolute;bottom:8px;left:50%;transform:translateX(-50%);width:134px;height:5px;border-radius:3px;background:{C['carbon']}}}
.dark .home{{background:#fff}}
.art{{border-radius:20px;overflow:hidden;position:relative;background:#ddd}}
.art img{{width:100%;height:100%;object-fit:cover;display:block}}
.seg{{display:flex;background:{C['soft']};border-radius:14px;padding:4px;gap:2px}}
.seg span{{flex:1;text-align:center;font:600 13px Man;padding:8px 0;border-radius:11px;color:{C['mute']}}}
.seg span.on{{background:#fff;color:{C['carbon']};box-shadow:0 1px 3px rgba(27,23,48,.1)}}
.li{{display:flex;align-items:center;gap:12px;padding:11px 0;border-bottom:1px solid {C['line']}}} .li:last-child{{border-bottom:0}}
.note{{display:flex;gap:10px;font:500 12.5px/1.45 Man;padding:12px 14px;border-radius:16px;background:{C['ice']}}}
.note.o{{background:#FFE4DB}} .note.p{{background:{C['soft']}}}
.toggle{{width:44px;height:26px;border-radius:13px;background:{C['line']};position:relative;flex:none}}
.toggle::after{{content:'';position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#fff}}
.toggle.on{{background:{C['violet']}}} .toggle.on::after{{left:21px}}
.bub{{max-width:280px;padding:11px 14px;border-radius:18px;font:500 13.5px/1.45 Man}}
.bub.me{{align-self:flex-end;background:{C['violet']};color:#fff;border-bottom-right-radius:6px}}
.bub.ai{{align-self:flex-start;background:#fff;border:1px solid {C['line']};border-bottom-left-radius:6px}}
"""

_I = {
 "home": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>', "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/>', "grid": '<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>',
 "folder": '<path d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2z"/>', "user": '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>', "back": '<path d="M15 5l-7 7 7 7"/>', "x": '<path d="M6 6l12 12M18 6L6 18"/>', "chev": '<path d="M9 5l7 7-7 7"/>',
 "check": '<path d="M5 12l5 5 9-10"/>', "clip": '<path d="M20 11l-8 8a5 5 0 01-7-7l8-8a3.5 3.5 0 015 5l-8 8a2 2 0 01-3-3l7-7"/>',
 "send": '<path d="M5 12h14M13 6l6 6-6 6"/>', "brush": '<path d="M14 4l6 6-8 8H6v-6z"/><path d="M4 20l2-2"/>', "wand": '<path d="M5 19L17 7M15 5l1-2 1 2 2 1-2 1-1 2-1-2-2-1zM19 13l.6-1.4L21 11l-1.4-.6L19 9l-.6 1.4L17 11l1.4.6z"/>',
 "layers": '<path d="M12 4l9 5-9 5-9-5z"/><path d="M3 14l9 5 9-5"/>', "download": '<path d="M12 4v12M7 11l5 5 5-5M4 20h16"/>', "share": '<path d="M12 4v11M7 9l5-5 5 5M5 14v6h14v-6"/>',
 "branch": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="9" r="2"/><path d="M6 7v10M18 11c0 4-6 3-11 6"/>',
 "image": '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>', "ratio": '<rect x="5" y="3" width="14" height="18" rx="2"/>',
 "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>', "bolt": '<path d="M13 3L5 13h6l-1 8 8-10h-6z"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>', "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
 "alert": '<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17h.01"/>', "undo": '<path d="M9 7L4 12l5 5M4 12h11a5 5 0 010 10h-2"/>', "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "dots": '<circle cx="5" cy="12" r="1.4"/><circle cx="12" cy="12" r="1.4"/><circle cx="19" cy="12" r="1.4"/>', "copy": '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 00-1-1H5a1 1 0 00-1 1v10a1 1 0 001 1h3"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>', "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3"/>',
 "shuffle": '<path d="M4 7h3c5 0 5 10 10 10h3M4 17h3c2 0 3-1.5 4-3.5M15 9.5C16 8 17 7 20 7M17 4l3 3-3 3M17 14l3 3-3 3"/>', "upscale": '<path d="M4 14v6h6M20 10V4h-6M4 20l7-7M20 4l-7 7"/>',
 "bell": '<path d="M6 16V11a6 6 0 1112 0v5l2 2H4zM10 20h4"/>', "star": '<path d="M12 4l2.5 5.2 5.7.8-4.1 4 1 5.7L12 17l-5.1 2.7 1-5.7-4.1-4 5.7-.8z"/>',
}
def ic(name, s=20, c="currentColor", w=1.9, fill="none"):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{_I[name]}</svg>'

def statusbar(dark=False):
    col = "#fff" if dark else C["carbon"]
    return (f'<div class="sb" style="color:{col}"><span>9:41</span><i>'
            f'<svg width="18" height="12" viewBox="0 0 18 12" fill="{col}"><rect y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" width="3" height="12" rx="1"/></svg>'
            f'<svg width="16" height="12" viewBox="0 0 16 12" fill="{col}"><path d="M8 12l2.6-3.2a4 4 0 00-5.2 0zM8 6a7 7 0 014.5 1.7l1.6-2A9.6 9.6 0 008 3.4 9.6 9.6 0 001.9 5.7l1.6 2A7 7 0 018 6zm0-6A13 13 0 000 2.9l1.6 2A10.4 10.4 0 018 2.6c2.4 0 4.6.8 6.4 2.3l1.6-2A13 13 0 008 0z"/></svg>'
            f'<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="{col}" opacity=".4"/><rect x="2" y="2" width="17" height="9" rx="2" fill="{col}"/></svg></i></div>')

def mark(s=40, bg=None, fg="#fff"):
    bg = bg or C["violet"]
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 48 48"><rect width="48" height="48" rx="15" fill="{bg}"/>'
            f'<path d="M11 33V16l7 9 6-9 6 9 7-9v17" fill="none" stroke="{fg}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="37" cy="11" r="3.4" fill="{C["verm"]}"/></svg>')

def logo(s=40, col=None, bg=None):
    col = col or C["carbon"]
    return f'<span style="display:inline-flex;align-items:center;gap:{s*.28:.0f}px">{mark(s, bg)}<span class="u" style="font-weight:700;font-size:{s*.62:.0f}px;color:{col}">magicai</span></span>'

def nav(on, dark=False):
    it = [("home", "Studio"), ("chat", "Chat"), (None, "Create"), ("folder", "Projects"), ("user", "You")]
    out = []
    for i, n in it:
        if i is None:
            out.append(f'<div class="{"on" if on==n else ""}"><span class="mk" style="background:{C["violet"] if on==n else C["carbon"]}">{ic("plus",26,"#fff",2.4)}</span></div>')
        else:
            col = C["violet"] if on == n else (C["mute"] if not dark else "#8f88b0")
            out.append(f'<div class="{"on" if on==n else ""}">{ic(i,23,col,2 if on==n else 1.8)}<span>{n}</span></div>')
    return '<div class="nav">' + "".join(out) + '</div><div class="home"></div>'

def screen(inner, navon=None, dark=False, style=""):
    return f'<section class="screen {"dark" if dark else ""}" style="{style}">{statusbar(dark)}{inner}{nav(navon, dark) if navon else "<div class=home></div>"}</section>'
