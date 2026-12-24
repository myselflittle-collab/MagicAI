"""MagicAI app screens (390 x 844). The story: Ananya Rao, founder of the fictional fragrance brand After Rain,
takes her monsoon launch from a one-line idea to finished campaign images."""
from ui import C, ic, screen, logo, mark

V, VE, K, P, I, M, L = C["violet"], C["verm"], C["carbon"], C["peri"], C["ice"], C["mute"], C["line"]

def art(src, h, r=20, pos="center", extra="", style=""):
    return (f'<div class="art" style="height:{h}px;border-radius:{r}px;{style}"><img src="img/{src}" style="object-position:{pos}">{extra}</div>')

def top(title, sub="", left="back", right=None, dark=False):
    l = f'<div class="ib">{ic(left, 20)}</div>' if left else ""
    r = right if right is not None else ""
    return (f'<div class="top"><div style="display:flex;align-items:center;gap:12px">{l}<div><h1>{title}</h1>'
            f'{f"<div class=sub>{sub}</div>" if sub else ""}</div></div>{r}</div>')

def pill(txt, bg=None, col=None, icn=None):
    bg = bg or C["soft"]; col = col or K
    return (f'<span style="display:inline-flex;align-items:center;gap:6px;background:{bg};color:{col};font:700 11.5px Man;'
            f'padding:6px 10px;border-radius:999px">{ic(icn, 13, col, 2.2) if icn else ""}{txt}</span>')

CRED = lambda n=86: pill(f"{n} credits", C["soft"], V, "bolt")

# ---------------------------------------------------------------- onboarding
def s01():
    tiles = [("r-cafe.jpg", -8, 10, 30, 190), ("st-clay.jpg", 6, 190, 0, 170), ("r-sweets.jpg", 5, 20, 230, 175), ("d3.jpg", -5, 196, 210, 180)]
    t = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w}px;border-radius:26px;overflow:hidden;transform:rotate({r}deg);'
                f'box-shadow:0 18px 40px rgba(27,23,48,.18);border:5px solid #fff"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover"></div>'
                for s, r, x, y, w in tiles)
    return screen(f'''
<div style="position:relative;height:440px;margin:6px 18px 0">{t}
  <span style="position:absolute;left:150px;top:182px;width:54px;height:54px;border-radius:50%;background:{VE};display:grid;place-items:center;box-shadow:0 10px 24px rgba(255,113,77,.4)">{ic("brush",24,"#fff",2.2)}</span></div>
<div style="padding:16px 26px 0;flex:1">
  {logo(30)}
  <div class="u" style="font:700 33px/1.08 Unb;letter-spacing:-.04em;margin-top:18px">Make the thing<br>you can <span class="vi">picture.</span></div>
  <p class="mu" style="font:500 14.5px/1.5 Man;margin-top:12px">Write a brief in plain words. Get images you can refine, resize and use for your brand.</p>
</div>
<div style="padding:0 22px 40px;display:flex;flex-direction:column;gap:10px"><div class="btn">Get started</div>
<div style="text-align:center;font:600 13.5px Man" class="mu">I already have an account</div></div>''')

def s02():
    opts = [("tag", "Brand & product", "Campaigns, packshots, launches", True), ("image", "Social posts", "Daily posts and stories", False),
            ("brush", "Illustration", "Characters, scenes, books", False), ("spark", "Just exploring", "Play first, decide later", False)]
    o = "".join(f'''<div class="card" style="display:flex;gap:14px;align-items:center;padding:16px;{f"border:2px solid {V};background:#F3F0FF" if on else ""}">
<span style="width:46px;height:46px;border-radius:15px;background:{V if on else C["soft"]};display:grid;place-items:center">{ic(i,22,"#fff" if on else V,2)}</span>
<div style="flex:1"><div style="font:700 15.5px Man">{t}</div><div class="mu" style="font:500 12.5px Man;margin-top:2px">{s}</div></div>
<span style="width:24px;height:24px;border-radius:50%;{f"background:{V}" if on else f"border:2px solid {L}"};display:grid;place-items:center">{ic("check",14,"#fff",3) if on else ""}</span></div>''' for i, t, s, on in opts)
    return screen(f'''
<div style="padding:8px 22px 0"><div class="row"><div class="ib">{ic("back")}</div><span class="lab">Step 1 of 2</span><span style="width:40px"></span></div>
<div style="display:flex;gap:6px;margin-top:18px"><i style="flex:1;height:5px;border-radius:3px;background:{V}"></i><i style="flex:1;height:5px;border-radius:3px;background:{L}"></i></div>
<div class="u" style="font:700 27px/1.15 Unb;letter-spacing:-.035em;margin-top:24px">What are you<br>making first?</div>
<p class="mu" style="font:500 13.5px/1.5 Man;margin-top:8px">We use this to suggest templates. You can change it any time.</p></div>
<div class="body" style="margin-top:20px">{o}</div>
<div style="padding:12px 22px 40px"><div class="btn">Continue</div></div>''')

def s24():
    sw = [("#C9BCEB", "Lilac"), ("#4A4F63", "Slate"), ("#F4F1EC", "Mist"), ("#E9E3D2", "Jasmine")]
    s = "".join(f'<div style="flex:1"><div style="height:62px;border-radius:14px;background:{c};border:1px solid {L}"></div><div style="font:700 11.5px Man;margin-top:6px">{n}</div><div class="mu" style="font:500 10.5px Man">{c}</div></div>' for c, n in sw)
    return screen(f'''
<div style="padding:8px 22px 0"><div class="row"><div class="ib">{ic("back")}</div><span class="lab">Step 2 of 2</span><span class="mu" style="font:700 13px Man;width:40px">Skip</span></div>
<div style="display:flex;gap:6px;margin-top:18px"><i style="flex:1;height:5px;border-radius:3px;background:{V}"></i><i style="flex:1;height:5px;border-radius:3px;background:{V}"></i></div>
<div class="u" style="font:700 27px/1.15 Unb;letter-spacing:-.035em;margin-top:24px">Add your<br>brand kit</div>
<p class="mu" style="font:500 13.5px/1.5 Man;margin-top:8px">Every image starts from your colours and product, not from zero.</p></div>
<div class="body" style="margin-top:18px">
 <div class="card"><div class="lab">Brand</div><div class="row" style="margin-top:10px"><div style="display:flex;gap:12px;align-items:center">
  <span style="width:48px;height:48px;border-radius:14px;background:#4A4F63;color:#F4F1EC;display:grid;place-items:center;font:600 13px Unb;letter-spacing:-.02em">AR</span>
  <div><div style="font:700 15px Man">After Rain</div><div class="mu" style="font:500 12px Man">Fragrance · Pune</div></div></div>{ic("chev",18,M)}</div></div>
 <div class="card"><div class="row"><span class="lab">Colours</span><span class="vi" style="font:700 12px Man">Pick from photo</span></div><div style="display:flex;gap:8px;margin-top:12px">{s}</div></div>
 <div class="card" style="display:flex;gap:12px;align-items:center">
  <div style="width:66px;height:66px;border-radius:14px;overflow:hidden;flex:none"><img src="img/hero-day.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 38%;transform:scale(1.7)"></div>
  <div style="flex:1"><div style="font:700 14px Man">Product photo</div><div class="mu" style="font:500 12px/1.4 Man;margin-top:2px">After Rain 50 ml · used to keep the bottle accurate</div></div>
  {pill("Added", I, K, "check")}</div>
</div>
<div style="padding:12px 22px 40px"><div class="btn">Open my studio</div></div>''')

# ---------------------------------------------------------------- studio home
def s03():
    q = [("chat", "Write a brief", V, "#fff"), ("image", "New image", C["soft"], V), ("brush", "Edit a photo", "#FFE4DB", VE), ("upscale", "Resize", I, K)]
    qq = "".join(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:7px"><span style="width:62px;height:62px;border-radius:20px;background:{b};display:grid;place-items:center">{ic(i,24,c,2)}</span><span style="font:600 11.5px Man;text-align:center">{t}</span></div>' for i, t, b, c in q)
    tm = "".join(f'<div style="width:118px;flex:none"><div style="height:118px;border-radius:18px;overflow:hidden"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover"></div><div style="font:700 12px Man;margin-top:7px">{t}</div><div class="mu" style="font:500 11px Man">{d}</div></div>'
                 for s, t, d in [("r-sweets.jpg", "Festive box", "Packaging"), ("r-cafe.jpg", "Shop at dusk", "Illustration"), ("r-mug.jpg", "Clean packshot", "Product")])
    return screen(f'''
<div class="top"><div><div class="sub" style="margin:0">Good evening, Ananya</div><h1 class="u" style="font:700 22px Unb;letter-spacing:-.035em;margin-top:2px">Your studio</h1></div>
<div style="display:flex;gap:8px;align-items:center">{CRED()}<div class="ib">{ic("bell",19)}</div></div></div>
<div class="body">
 <div style="border-radius:24px;overflow:hidden;position:relative;height:238px">
  <img src="img/hero-night.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 40%">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(27,23,48,0) 35%,rgba(27,23,48,.85))"></div>
  <div style="position:absolute;left:16px;right:16px;bottom:14px;color:#fff">
   <div style="font:700 10.5px Man;letter-spacing:.1em;text-transform:uppercase;opacity:.8">Continue project</div>
   <div class="row" style="margin-top:4px"><div><div style="font:700 19px Man">After Rain · Monsoon launch</div><div style="font:500 12.5px Man;opacity:.85;margin-top:2px">3 of 5 assets final · edited 12 min ago</div></div>
   <span style="width:44px;height:44px;border-radius:15px;background:#fff;display:grid;place-items:center">{ic("chev",20,K,2.4)}</span></div>
   <div style="height:5px;border-radius:3px;background:rgba(255,255,255,.25);margin-top:12px"><i style="display:block;width:60%;height:100%;border-radius:3px;background:{VE}"></i></div>
  </div></div>
 <div style="display:flex;gap:8px;margin-top:4px">{qq}</div>
 <div class="row" style="margin-top:6px"><span style="font:700 16px Man">Start from a template</span><span class="vi" style="font:700 12.5px Man">See all</span></div>
 <div style="display:flex;gap:12px">{tm}</div>
</div>''', "Studio")

# ---------------------------------------------------------------- chat brief
def s04():
    return screen(f'''
{top("Brief assistant", "After Rain · Monsoon launch", right=f'<div class="ib">{ic("dots",20)}</div>')}
<div class="body" style="gap:10px;background:#F3F1FC;padding-top:14px;padding-bottom:12px">
 <div class="bub me">I'm launching a perfume called After Rain next month. It smells like wet earth and jasmine. I need an Instagram campaign.</div>
 <div style="display:flex;gap:8px;align-items:flex-end">{mark(28)}<div class="bub ai">Lovely idea. Three quick questions so the first images land close to what you imagine:</div></div>
 <div class="card" style="margin-left:36px;padding:12px;display:flex;flex-direction:column;gap:10px">
  <div><div class="lab">1 · Mood</div><div style="display:flex;gap:6px;margin-top:7px"><span class="chip on">Calm</span><span class="chip">Dramatic</span><span class="chip">Playful</span></div></div>
  <div><div class="lab">2 · Time of day</div><div style="display:flex;gap:6px;margin-top:7px"><span class="chip">Morning</span><span class="chip on">Dusk</span><span class="chip">Night</span></div></div>
  <div><div class="lab">3 · People in the image?</div><div style="display:flex;gap:6px;margin-top:7px"><span class="chip on">No, product only</span><span class="chip">Hands only</span></div></div>
 </div>
 <div class="bub me">Calm, at dusk, just the bottle. Keep it feeling fresh, not dark.</div>
 <div style="display:flex;gap:8px;align-items:center;margin-left:36px" class="mu">
  <span style="display:flex;gap:4px">{"".join(f"<i style='width:7px;height:7px;border-radius:50%;background:{c}'></i>" for c in (V,P,P))}</span><span style="font:600 12.5px Man">Writing your brief…</span></div>
</div>
<div style="padding:10px 14px 30px;background:#fff;border-top:1px solid {L}"><div style="display:flex;gap:8px;align-items:center;background:{C["soft"]};border-radius:18px;padding:8px 8px 8px 14px">
 {ic("clip",20,M)}<span class="mu" style="flex:1;font:500 14px Man">Reply or add a reference…</span>{ic("mic",20,M)}
 <span style="width:38px;height:38px;border-radius:13px;background:{V};display:grid;place-items:center">{ic("send",18,"#fff",2.2)}</span></div></div>''')

def s05():
    sw = "".join(f'<i style="width:30px;height:30px;border-radius:10px;background:{c};border:1px solid {L}"></i>' for c in ("#C9BCEB", "#4A4F63", "#F4F1EC", "#E9E3D2"))
    rows = [("Product", "After Rain eau de parfum, 50 ml frosted glass, silver collar"), ("Feeling", "Calm, fresh, the minute after a storm"),
            ("Scene", "Wet stone at dusk, jasmine petals, soft mist"), ("Avoid", "People, text inside the image, dark or heavy shadows")]
    r = "".join(f'<div class="li" style="align-items:flex-start;padding:9px 0"><span class="lab" style="width:70px;flex:none;padding-top:2px">{a}</span><span style="font:600 13px/1.45 Man">{b}</span></div>' for a, b in rows)
    return screen(f'''
{top("Brief assistant", "After Rain · Monsoon launch", right=f'<div class="ib">{ic("dots",20)}</div>')}
<div class="body" style="gap:10px;background:#F3F1FC;padding-top:14px">
 <div style="display:flex;gap:8px;align-items:flex-end">{mark(28)}<div class="bub ai">Here's the brief. Edit anything before we make images; I'll keep it for the whole project.</div></div>
 <div class="card" style="padding:0;overflow:hidden;border:2px solid {V}">
  <div style="background:{V};color:#fff;padding:14px 16px" class="row"><div><div style="font:700 10.5px Man;letter-spacing:.1em;opacity:.8;text-transform:uppercase">Campaign brief</div>
   <div class="u" style="font:700 19px Unb;letter-spacing:-.03em;margin-top:3px">After Rain, at dusk</div></div>{ic("copy",20,"#fff")}</div>
  <div style="padding:6px 16px 14px">{r}
   <div class="row" style="padding-top:10px"><span class="lab" style="width:70px">Palette</span><div style="display:flex;gap:6px;flex:1">{sw}</div></div>
   <div class="row" style="padding-top:12px"><span class="lab" style="width:70px">Sizes</span><div style="display:flex;gap:6px;flex:1"><span class="chip" style="padding:6px 9px;font-size:11.5px">Post 4:5</span><span class="chip" style="padding:6px 9px;font-size:11.5px">Story 9:16</span><span class="chip" style="padding:6px 9px;font-size:11.5px">Banner 16:9</span></div></div>
  </div></div>
 <div class="note p" style="font-size:12px">{ic("info",18,V)}<span>Uses your product photo so the bottle shape and collar stay true to the real one.</span></div>
</div>
<div style="padding:12px 18px 36px;background:#F3F1FC;display:flex;gap:10px"><div class="btn w" style="flex:1">Edit</div><div class="btn" style="flex:2">Create first looks {ic("chev",18,"#fff",2.4)}</div></div>''')

# ---------------------------------------------------------------- create
def s06():
    st = "".join(f'<div style="width:74px;flex:none"><div style="height:74px;border-radius:16px;overflow:hidden;{f"outline:3px solid {V};outline-offset:2px" if on else ""}"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover"></div><div style="font:600 11px Man;margin-top:7px;text-align:center;{f"color:{V}" if on else ""}">{t}</div></div>'
                 for s, t, on in [("st-photo.jpg", "Photo", True), ("st-clay.jpg", "Clay 3D", False), ("st-water.jpg", "Watercolour", False), ("st-riso.jpg", "Risograph", False)])
    return screen(f'''
{top("New image", "From brief · After Rain", left="x", right=CRED())}
<div class="body">
 <div class="card" style="padding:14px 16px"><div class="row"><span class="lab">Prompt</span><span style="display:flex;gap:6px">{pill("From brief", I, K, "check")}{pill("Brand kit applied", C["soft"], V, "lock")}</span></div>
  <p style="font:500 14.5px/1.55 Man;margin-top:9px">A frosted glass perfume bottle with a silver collar on <b class="vi">wet dark stone at dusk</b>, scattered <b class="vi">jasmine petals</b>, raindrops on the glass, soft lilac mist, calm and fresh.</p>
  <div style="display:flex;gap:8px;margin-top:12px;align-items:center;padding-top:12px;border-top:1px solid {L}">
   <div style="width:40px;height:40px;border-radius:11px;overflow:hidden"><img src="img/hero-day.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 38%;transform:scale(1.7)"></div>
   <div style="flex:1"><div style="font:700 12.5px Man">Product reference</div><div class="mu" style="font:500 11.5px Man">Keeps bottle shape · strength high</div></div>{ic("x",18,M)}</div></div>
 <div><div class="row"><span style="font:700 15px Man">Look</span><span class="mu" style="font:600 12px Man">Swipe for 12 more</span></div><div style="display:flex;gap:12px;margin-top:10px">{st}</div></div>
 <div class="row" style="gap:10px">
  <div class="card" style="flex:1;padding:12px"><div class="lab">Ratio</div><div style="display:flex;gap:6px;margin-top:8px"><span class="chip on" style="padding:6px 10px">4:5</span><span class="chip" style="padding:6px 10px">1:1</span><span class="chip" style="padding:6px 10px">9:16</span></div></div>
  <div class="card" style="width:118px;padding:12px"><div class="lab">Images</div><div class="row" style="margin-top:8px;font:700 17px Man"><span class="mu">−</span>4<span class="vi">+</span></div></div></div>
</div>
<div style="padding:12px 18px 36px"><div class="btn">{ic("wand",20,"#fff",2)} Create 4 drafts · 4 credits</div></div>''')

def s07():
    cells = [("st-photo.jpg", "Photographic", "Real light, real glass", True), ("st-clay.jpg", "Soft clay 3D", "Playful, tactile", False),
             ("st-water.jpg", "Watercolour", "Hand-painted, airy", False), ("st-riso.jpg", "Risograph", "Grainy, two-colour print", False)]
    g = "".join(f'''<div style="position:relative"><div style="height:166px;border-radius:20px;overflow:hidden;{f"outline:3px solid {V};outline-offset:3px" if on else ""}"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover"></div>
{f'<span style="position:absolute;top:10px;right:10px;width:28px;height:28px;border-radius:50%;background:{V};display:grid;place-items:center">{ic("check",15,"#fff",3)}</span>' if on else ""}
<div style="font:700 13.5px Man;margin-top:9px">{t}</div><div class="mu" style="font:500 11.5px Man">{d}</div></div>''' for s, t, d, on in cells)
    return screen(f'''
{top("Choose a look", "Free low-res style previews", right=CRED(86))}
<div class="body"><div style="display:grid;grid-template-columns:1fr 1fr;gap:16px 14px">{g}</div>
 <div class="note" style="margin-top:4px">{ic("info",18,K)}<span>Style previews are free. Credits are spent only when you create full-size drafts in the look you pick.</span></div></div>
<div style="padding:12px 18px 36px;display:flex;gap:10px"><div class="btn w" style="flex:1">{ic("shuffle",18)} Mix two</div><div class="btn" style="flex:1.6">Use Photographic</div></div>''')

def s08():
    tiles = "".join(f'<div style="height:212px;border-radius:20px;overflow:hidden;position:relative;background:#2a2346"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover;filter:blur({b}px) saturate(.8);transform:scale(1.15);opacity:{o}">'
                    f'<span style="position:absolute;left:10px;bottom:10px;font:700 11px Man;color:#fff;background:rgba(27,23,48,.6);padding:5px 9px;border-radius:999px">{p}</span></div>'
                    for s, b, o, p in [("d1.jpg", 6, .9, "82%"), ("d2.jpg", 10, .8, "64%"), ("d3.jpg", 5, .95, "88%"), ("d4.jpg", 14, .6, "41%")])
    steps = [("Composition", True, False), ("Light and glass", True, False), ("Fine detail", False, True)]
    st = "".join(f'<div class="row" style="padding:7px 0"><span style="display:flex;gap:10px;align-items:center;font:600 13.5px Man;color:{"#fff" if d or a else "#8f88b0"}">'
                 f'<span style="width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:{V if d else ("transparent")};{"border:2px solid "+VE if a else ""}">{ic("check",13,"#fff",3) if d else ""}</span>{t}</span>'
                 f'<span style="font:600 12px Man;color:#A9A2C8">{"done" if d else ("working" if a else "")}</span></div>' for t, d, a in steps)
    return screen(f'''
{top("Creating drafts", "Photographic · 4:5 · 4 images", left="x", dark=True)}
<div class="body"><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{tiles}</div>
 <div class="card" style="padding:12px 16px">{st}</div>
 <div class="row" style="font:600 12.5px Man;color:#A9A2C8"><span>About 9 seconds left</span><span>Cancel returns all 4 credits</span></div></div>
<div style="padding:10px 18px 36px"><div class="btn o">Cancel</div></div>''', dark=True)

def s09():
    ds = [("d1.jpg", False), ("d2.jpg", False), ("d3.jpg", True), ("d4.jpg", False)]
    g = "".join(f'<div style="position:relative;height:{232 if on else 232}px;border-radius:20px;overflow:hidden;{f"outline:3px solid {V};outline-offset:3px" if on else ""}"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover">'
                f'<span style="position:absolute;top:9px;left:9px;font:800 11px Man;background:#fff;color:{K};padding:4px 8px;border-radius:999px">{k+1}</span>'
                f'<span style="position:absolute;top:8px;right:8px;width:30px;height:30px;border-radius:50%;background:{VE if on else "rgba(255,255,255,.85)"};display:grid;place-items:center">{ic("star",15,"#fff" if on else K,2,"#fff" if on else "none")}</span></div>'
                for k, (s, on) in enumerate(ds))
    return screen(f'''
{top("4 drafts", "Photographic · 4:5", right=CRED(82))}
<div class="body"><div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">{g}</div>
 <div class="card" style="padding:12px 14px"><div class="row"><span style="font:700 13.5px Man">Draft 3 against your brief</span>{pill("3 of 3", I, K)}</div>
  <div style="display:flex;gap:6px;margin-top:9px;flex-wrap:wrap">{"".join(pill(t, C["soft"], V, "check") for t in ("Jasmine petals", "Rain on glass", "No people"))}</div></div></div>
<div style="padding:12px 18px 36px;display:flex;gap:8px"><div class="btn w" style="flex:1;font-size:14px">{ic("shuffle",18)} More like 3</div><div class="btn" style="flex:1.3;font-size:14px">{ic("brush",18,"#fff")} Refine draft 3</div></div>''')

# ---------------------------------------------------------------- refine
def s10():
    mask = (f'<svg style="position:absolute;inset:0" width="100%" height="100%" viewBox="0 0 354 352" preserveAspectRatio="none"><defs><mask id="pm">'
            f'<rect width="354" height="352" fill="#fff"/><ellipse cx="171" cy="51" rx="74" ry="41" fill="#000"/><ellipse cx="169" cy="190" rx="98" ry="142" fill="#000"/></mask></defs>'
            f'<path d="M0 0H354V168Q177 150 0 168Z" fill="rgba(107,78,255,.45)" mask="url(#pm)"/>'
            f'<path d="M0 168Q177 150 354 168" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="6 5" mask="url(#pm)"/>'
            f'<ellipse cx="171" cy="51" rx="74" ry="41" fill="none" stroke="#fff" stroke-width="1.6" stroke-dasharray="3 4" opacity=".9"/>'
            f'<ellipse cx="169" cy="190" rx="98" ry="142" fill="none" stroke="#fff" stroke-width="1.6" stroke-dasharray="3 4" opacity=".9"/></svg>'
            f'<span style="position:absolute;left:276px;top:52px;width:46px;height:46px;border-radius:50%;border:2.5px solid #fff;box-shadow:0 0 0 2px {V}"></span>')
    return screen(f'''
{top("Refine", "V2 · brush the area to change", right=f'<div class="ib">{ic("undo",19)}</div>')}
<div class="body" style="gap:10px">
 {art("hero-day.jpg", 352, 22, "50% 30%", mask + f'<span style="position:absolute;left:12px;bottom:12px">{pill("Bottle protected", "#fff", K, "lock")}</span>')}
 <div class="card row" style="padding:10px 14px"><div style="display:flex;gap:10px;align-items:center">{ic("lock",18,V,2.1)}<div><div style="font:700 13.5px Man">Protect product</div><div class="mu" style="font:500 11.5px Man">Bottle pixels are copied back from V2 after the edit</div></div></div><span class="toggle on"></span></div>
 <div style="display:flex;gap:6px"><span class="chip on">{ic("brush",15,"#fff")} Brush</span><span class="chip">{ic("eye",15)} Show mask</span><span class="chip">Size</span>
  <div style="flex:1;display:flex;align-items:center"><div style="height:5px;flex:1;border-radius:3px;background:{L};position:relative"><i style="position:absolute;left:0;width:55%;height:100%;border-radius:3px;background:{V}"></i><i style="position:absolute;left:52%;top:-6px;width:17px;height:17px;border-radius:50%;background:#fff;border:2px solid {V}"></i></div></div></div>
 <div class="card" style="padding:12px 14px"><div class="lab">Change only the brushed area</div>
  <p style="font:600 14px/1.5 Man;margin-top:6px">Turn the sky into a deep night violet with faint warm city lights far away. Keep the bottle exactly as it is.</p></div>
</div>
<div style="padding:10px 18px 34px"><div class="btn">{ic("wand",20,"#fff")} Apply · 1 credit</div></div>''')

def s11():
    return screen(f'''
{top("Compare", "Version 2 → Version 3")}
<div class="body" style="gap:12px">
 <div style="position:relative;height:500px;border-radius:24px;overflow:hidden">
  <img src="img/hero-day.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%">
  <div style="position:absolute;inset:0;clip-path:inset(0 0 0 50%)"><img src="img/hero-night.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>
  <div style="position:absolute;top:0;bottom:0;left:50%;width:3px;margin-left:-1.5px;background:#fff"></div>
  <span style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:46px;height:46px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 6px 18px rgba(0,0,0,.3)">
   <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{K}" stroke-width="2.4" stroke-linecap="round"><path d="M9 6l-5 6 5 6M15 6l5 6-5 6"/></svg></span>
  <span style="position:absolute;left:12px;top:12px;font:700 11.5px Man;background:rgba(255,255,255,.9);padding:6px 10px;border-radius:999px">V2 · Dusk</span>
  <span style="position:absolute;right:12px;top:12px;font:700 11.5px Man;background:{V};color:#fff;padding:6px 10px;border-radius:999px">V3 · Night violet</span></div>
 <div class="note p">{ic("check",18,V)}<span>Only the brushed sky changed. The protected bottle is composited back from version 2, so its shape, collar and droplets stay the same.</span></div>
</div>
<div style="padding:10px 18px 34px;display:flex;gap:10px"><div class="btn w" style="flex:1">Keep V2</div><div class="btn" style="flex:1">Keep V3</div></div>''')

def s12():
    vs = [("d3.jpg", "V1 · Draft 3", "Photographic draft", "50% 50%", 0, False), ("hero-day.jpg", "V2 · Dusk", "Cleaner stone, more mist", "50% 30%", 0, False),
          ("hero-night.jpg", "V3 · Night violet", "Sky only · current", "50% 30%", 0, True), ("hero-day.jpg", "V2b · Warmer light", "Branch from V2 · not used", "50% 30%", 1, False)]
    rows = "".join(f'''<div style="display:flex;gap:12px;align-items:center;margin-left:{ind*34}px;position:relative">
<div style="width:64px;height:78px;border-radius:14px;overflow:hidden;flex:none;{f"outline:3px solid {V};outline-offset:2px" if cur else ""}"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};{"filter:sepia(.35) saturate(1.2)" if ind else ""}"></div>
<div style="flex:1"><div style="font:700 14px Man">{t}</div><div class="mu" style="font:500 12px Man;margin-top:2px">{d}</div></div>
{pill("Current", V, "#fff") if cur else ic("dots",18,M)}</div>''' for s, t, d, pos, ind, cur in vs)
    return screen(f'''
{top("Versions", "After Rain · Hero image", right=f'<div class="ib">{ic("branch",19)}</div>')}
<div class="body" style="gap:16px;position:relative">
 
 {rows}
 <div class="note" style="margin-top:2px">{ic("branch",18,K)}<span>Branches keep every idea. Nothing is overwritten, so you can always go back to a version that worked.</span></div>
</div>
<div style="padding:10px 18px 34px;display:flex;gap:10px"><div class="btn w" style="flex:1">{ic("eye",18)} Compare two</div><div class="btn w" style="flex:1">{ic("plus",18)} Branch V3</div></div>''')

# ---------------------------------------------------------------- finish
def s13():
    return screen(f'''
<div style="position:absolute;inset:0"><img src="img/hero-night.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 40%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(27,23,48,.55),rgba(27,23,48,0) 22%,rgba(27,23,48,0) 58%,rgba(27,23,48,.92))"></div></div>
<div style="position:relative;display:flex;flex-direction:column;flex:1;color:#fff">
 <div class="top"><div class="ib" style="background:rgba(255,255,255,.16);border:0">{ic("back",20,"#fff")}</div>{pill("Final", VE, "#fff", "star")}<div class="ib" style="background:rgba(255,255,255,.16);border:0">{ic("dots",20,"#fff")}</div></div>
 <div style="flex:1"></div>
 <div style="padding:0 20px">
  <div style="font:700 11px Man;letter-spacing:.1em;text-transform:uppercase;opacity:.8">Hero image · V3</div>
  <div class="u" style="font:700 25px/1.15 Unb;letter-spacing:-.035em;margin-top:6px">After Rain, at night</div>
  <div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap">{pill("2048 × 2560", "rgba(255,255,255,.16)", "#fff")}{pill("Content credentials", "rgba(255,255,255,.16)", "#fff", "check")}{pill("Commercial use", "rgba(255,255,255,.16)", "#fff", "check")}</div>
 </div>
 <div style="padding:18px 18px 36px;display:flex;gap:10px"><div class="btn w" style="flex:1;border:0">{ic("share",18)} Share</div><div class="btn" style="flex:1.4;background:{VE}">{ic("download",18,"#fff")} Export sizes</div></div>
</div>''', style="background:#1B1730")

def s14():
    fm = [("Post", "4:5", "1080 × 1350", 92, 115, "50% 40%", "Ready"), ("Story", "9:16", "1080 × 1920", 72, 128, "50% 40%", "Ready"), ("Banner", "16:9", "1920 × 1080", 150, 84, "50% 52%", "+2 credits")]
    f = "".join(f'''<div class="card" style="display:flex;gap:14px;align-items:center;padding:12px">
<div style="width:150px;height:128px;display:grid;place-items:center;background:{C["soft"]};border-radius:14px;flex:none"><div style="width:{w}px;height:{h}px;border-radius:8px;overflow:hidden;box-shadow:0 6px 14px rgba(27,23,48,.2)"><img src="img/hero-night.jpg" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div></div>
<div style="flex:1"><div style="font:700 15px Man">{n} <span class="mu" style="font-weight:600">{r}</span></div><div class="mu" style="font:500 12px Man;margin-top:2px">{px}</div>
<div style="margin-top:8px">{pill(st, I if st=="Ready" else "#FFE4DB", K, "check" if st=="Ready" else "layers")}</div></div>
<span style="width:24px;height:24px;border-radius:7px;background:{V};display:grid;place-items:center">{ic("check",14,"#fff",3)}</span></div>''' for n, r, px, w, h, pos, st in fm)
    return screen(f'''
{top("Export", "Hero image · V3")}
<div class="body">{f}
 <div class="note o" style="font-size:12px">{ic("layers",18,VE)}<span>The banner is wider than the original. We'll extend the stone and sky at the sides; the bottle is not regenerated.</span></div>
 <div class="row"><span class="mu" style="font:600 13px Man">File</span><div class="seg" style="width:180px"><span class="on">PNG</span><span>JPG</span></div></div></div>
<div style="padding:10px 18px 34px"><div class="btn">{ic("download",19,"#fff")} Download 3 files · 2 credits</div></div>''')

def s15():
    return screen(f'''
{top("Share for review", "After Rain · Monsoon launch")}
<div class="body" style="gap:12px">
 <div class="card row" style="padding:12px 14px"><div style="display:flex;gap:10px;align-items:center">{ic("lock",18,V)}<div><div style="font:700 13.5px Man">Anyone with the link can comment</div><div class="mu" style="font:500 11.5px Man">Expires in 7 days · no download</div></div></div>{pill("Copy", V, "#fff", "copy")}</div>
 {art("hero-night.jpg", 250, 20, "50% 35%", f'<span style="position:absolute;left:176px;top:192px;width:30px;height:30px;border-radius:50% 50% 50% 4px;background:{VE};color:#fff;font:800 13px Man;display:grid;place-items:center">1</span>')}
 <div class="card" style="padding:14px">
  <div style="display:flex;gap:10px"><span style="width:32px;height:32px;border-radius:50%;background:{I};display:grid;place-items:center;font:800 12px Man;flex:none">KM</span>
   <div><div style="font:700 13px Man">Kabir Mehta <span class="mu" style="font-weight:500">· designer · 1</span></div><p style="font:500 13px/1.5 Man;margin-top:3px">Love the night sky. Can we add "After Rain" small at the bottom for the post?</p></div></div>
  <div style="display:flex;gap:10px;margin-top:12px;padding-top:12px;border-top:1px solid {L}">{mark(32)}
   <div><div style="font:700 13px Man">MagicAI suggestion</div><p style="font:500 13px/1.5 Man;margin-top:3px">Add the name as an <b>editable text layer</b> in your brand font, so it stays sharp and spelled right.</p>
    <div style="display:flex;gap:6px;margin-top:9px"><span class="chip on" style="padding:6px 10px">Add text layer</span><span class="chip" style="padding:6px 10px">Reply</span></div></div></div></div>
</div>''')

# ---------------------------------------------------------------- projects
def s16():
    pr = [("hero-night.jpg", "After Rain · Monsoon launch", "5 assets · 3 final", "In progress", True), ("dw-closed.jpg", "Mithai box · Diwali", "8 assets · all final", "Done", False),
          ("r-cafe.jpg", "Chai corner menu art", "4 assets · 1 in review", "Review", False), ("r-mug.jpg", "Glaze & Co. shop photos", "12 assets", "Done", False), ("r-robot.jpg", "Pip the robot · kids book", "6 assets · 2 drafts", "Drafts", False)]
    rows = "".join(f'''<div class="li" style="padding:10px 0"><div style="width:62px;height:62px;border-radius:16px;overflow:hidden;flex:none"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover;object-position:50% 35%"></div>
<div style="flex:1"><div style="font:700 14.5px Man">{t}</div><div class="mu" style="font:500 12px Man;margin-top:2px">{d}</div></div>{pill(st, V if hot else C["soft"], "#fff" if hot else K)}</div>''' for s, t, d, st, hot in pr)
    return screen(f'''
<div class="top"><div><h1 class="u" style="font:700 22px Unb;letter-spacing:-.035em">Projects</h1><div class="sub">5 projects · 35 assets</div></div><div style="display:flex;gap:8px"><div class="ib">{ic("search",19)}</div><div class="ib" style="background:{K};border-color:{K}">{ic("plus",20,"#fff",2.2)}</div></div></div>
<div class="body" style="gap:8px"><div class="seg"><span class="on">All</span><span>Brand</span><span>Social</span><span>Shared</span></div><div class="card" style="padding:2px 14px">{rows}</div></div>''', "Projects")

def s17():
    a = [("hero-night.jpg", "Hero · post", "Final", "50% 35%"), ("hero-day.jpg", "Hero · dusk", "Final", "50% 35%"), ("d1.jpg", "Window rain", "Final", "50% 50%"),
         ("d4.jpg", "Ripple story", "In review", "50% 50%"), ("st-water.jpg", "Watercolour teaser", "Draft", "50% 50%")][:5]
    g = "".join(f'<div><div style="height:{160 if k<2 else 112}px;border-radius:16px;overflow:hidden;position:relative"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">'
                f'<span style="position:absolute;left:8px;bottom:8px">{pill(st, "#fff" if st!="Final" else VE, K if st!="Final" else "#fff")}</span></div><div style="font:700 12px Man;margin-top:6px">{t}</div></div>'
                for k, (s, t, st, pos) in enumerate(a))
    sw = "".join(f'<i style="width:22px;height:22px;border-radius:7px;background:{c};border:1px solid {L}"></i>' for c in ("#C9BCEB", "#4A4F63", "#F4F1EC", "#E9E3D2"))
    return screen(f'''
{top("After Rain", "Monsoon launch · launches 12 Jan", right=f'<div class="ib">{ic("share",19)}</div>')}
<div class="body" style="gap:12px">
 <div class="card row" style="padding:10px 14px"><div style="display:flex;gap:10px;align-items:center"><span class="lab">Brand kit</span><div style="display:flex;gap:5px">{sw}</div></div><span class="vi" style="font:700 12px Man">Brief</span></div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">{g}<div style="height:112px;border-radius:16px;border:2px dashed {P};display:grid;place-items:center;color:{V};font:700 12.5px Man;margin-bottom:22px"><span style="display:flex;flex-direction:column;align-items:center;gap:6px">{ic("plus",22,V,2.2)}New asset</span></div></div>
</div>''', "Projects")

def s18():
    cats = ["For you", "Packaging", "Product", "Illustration", "Characters"]
    c = "".join(f'<span class="chip {"on" if k==0 else ""}">{t}</span>' for k, t in enumerate(cats))
    big = [("r-sweets.jpg", "Festive gift box", "Packaging · 1.2k uses", 250), ("r-cafe.jpg", "Shopfront at dusk", "Illustration", 180), ("r-robot.jpg", "Soft clay mascot", "Characters", 180), ("r-mug.jpg", "Clean packshot", "Product · on brand colour", 250)]
    col = lambda items: "".join(f'<div><div style="height:{h}px;border-radius:18px;overflow:hidden"><img src="img/{s}" style="width:100%;height:100%;object-fit:cover"></div><div style="font:700 12.5px Man;margin-top:7px">{t}</div><div class="mu" style="font:500 11px Man">{d}</div></div>' for s, t, d, h in items)
    return screen(f'''
<div class="top"><div><h1 class="u" style="font:700 22px Unb;letter-spacing:-.035em">Explore</h1><div class="sub">Start from something that already works</div></div><div class="ib">{ic("search",19)}</div></div>
<div style="display:flex;gap:7px;padding:0 18px 12px;overflow:hidden">{c}</div>
<div class="body" style="flex-direction:row;gap:12px"><div style="flex:1;display:flex;flex-direction:column;gap:14px">{col(big[:2])}</div><div style="flex:1;display:flex;flex-direction:column;gap:14px">{col(big[2:])}</div></div>''', "Studio")

# ---------------------------------------------------------------- trust
def s19():
    costs = [("chat", "Brief chat and style previews", "Free"), ("image", "One full-size draft", "1"), ("brush", "Brush edit", "1"), ("download", "Export standard sizes", "Free"), ("layers", "Extend to a wider size", "2")]
    r = "".join(f'<div class="li"><span style="width:34px;height:34px;border-radius:11px;background:{C["soft"]};display:grid;place-items:center">{ic(i,17,V)}</span><span style="flex:1;font:600 13.5px Man">{t}</span><span style="font:800 13.5px Man">{c}</span></div>' for i, t, c in costs)
    return screen(f'''
{top("Credits", "Plus plan")}
<div class="body">
 <div style="border-radius:24px;background:{K};color:#fff;padding:20px">
  <div class="row"><span style="font:700 11px Man;letter-spacing:.1em;text-transform:uppercase;color:#A9A2C8">This month</span>{pill("Resets 1 Jan", "rgba(255,255,255,.12)", "#fff")}</div>
  <div style="display:flex;align-items:baseline;gap:8px;margin-top:10px"><span class="u" style="font:700 44px Unb;letter-spacing:-.04em">79</span><span style="font:600 15px Man;color:#A9A2C8">of 200 left</span></div>
  <div style="height:8px;border-radius:4px;background:#352d57;margin-top:12px;overflow:hidden"><i style="display:block;width:39.5%;height:100%;background:linear-gradient(90deg,{V},{P})"></i></div>
  <div style="font:500 12.5px Man;color:#A9A2C8;margin-top:10px">About 11 more campaigns like After Rain (7 credits ≈ ₹17 each)</div></div>
 <div class="card" style="padding:4px 14px"><div class="lab" style="padding:10px 0 2px">What costs what</div>{r}</div>
 <div class="note p" style="font-size:12px">{ic("undo",18,V)}<span>Cancel before an image finishes, or if it fails on our side, and its credit returns within a minute.</span></div></div>
<div style="padding:10px 18px 34px"><div class="btn w">Plus · ₹499/month · Manage</div></div>''')

def s20():
    t = [("Don't train on my uploads", "Your product photos and brand kit are never used to train models", True),
         ("Attach content credentials", "C2PA label in PNG and JPG exports saying the image was made with AI", True),
         ("Delete uploads after 30 days", "Product photos are removed 30 days after the project closes", True),
         ("Keep prompts private", "Visible only to you and people you share with", True)]
    rows = "".join(f'<div class="li" style="align-items:flex-start;padding:13px 0"><div style="flex:1"><div style="font:700 14px Man">{a}</div><div class="mu" style="font:500 12px/1.45 Man;margin-top:3px">{b}</div></div><span class="toggle {"on" if on else ""}" style="margin-top:2px"></span></div>' for a, b, on in t)
    return screen(f'''
{top("Privacy & rights", "Applies to every project")}
<div class="body"><div class="card" style="padding:2px 16px">{rows}</div>
 <div class="card row" style="padding:12px 16px"><div><div style="font:700 14px Man;color:{VE}">Delete uploaded references now</div><div class="mu" style="font:500 11.5px/1.4 Man;margin-top:2px">Generated images and versions stay until you delete the project</div></div>{ic("chev",18,VE,2.2)}</div>
 <div class="card" style="background:{I};border-color:{I};padding:14px 16px"><div style="display:flex;gap:10px">{ic("check",20,K,2.2)}<div><div style="font:700 14px Man">You own what you make</div>
  <div style="font:500 12.5px/1.5 Man;margin-top:3px">Commercial use is included on Plus. You need the rights to any logo, product photo or reference you upload.</div></div></div></div></div>''', "You")

def s21():
    sug = ["Soft window light, airy, pale", "High-contrast film look, deep blacks", "Editorial still life, muted colours"]
    s = "".join(f'<div class="card row" style="padding:12px 14px"><span style="font:600 13.5px Man">{t}</span>{ic("chev",18,V,2.2)}</div>' for t in sug)
    return screen(f'''
{top("New image", "After Rain · story", left="x", right=CRED(79))}
<div class="body">
 <div class="card" style="padding:14px 16px"><div class="lab">Prompt</div><p style="font:500 14.5px/1.55 Man;margin-top:8px">The bottle on a rooftop at night <span style="background:#FFE4DB;border-bottom:2px solid {VE};padding:0 2px">in the style of a famous living photographer</span></p></div>
 <div class="note o" style="padding:14px">{ic("alert",20,VE,2)}<div><b style="font:800 13.5px Man">We can't copy a living artist by name</b><div style="font:500 12.5px/1.5 Man;margin-top:3px">Describe the look you love instead. Nothing was generated and no credits were used.</div></div></div>
 <div class="lab" style="margin-top:4px">Try one of these</div>{s}</div>
<div style="padding:10px 18px 34px"><div class="btn">Rewrite prompt for me</div></div>''')

def s22():
    return screen(f'''
{top("Creating drafts", "Photographic · 9:16 · 4 images", left="x")}
<div class="body" style="justify-content:center;align-items:center;text-align:center;gap:14px;padding:0 34px">
 <span style="width:88px;height:88px;border-radius:30px;background:#FFE4DB;display:grid;place-items:center">
  <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{VE}" stroke-width="2" stroke-linecap="round"><path d="M2 8.8a15 15 0 0120 0M5 12.6a10 10 0 0114 0M8.5 16.1a5 5 0 017 0M12 20h.01M3 3l18 18"/></svg></span>
 <div class="u" style="font:700 22px/1.2 Unb;letter-spacing:-.03em">Connection lost<br>while drafting</div>
 <p class="mu" style="font:500 14px/1.5 Man">Your prompt and settings are saved. The 4 credits went back to your balance.</p>
 <div class="card row" style="width:100%;padding:12px 14px;text-align:left"><span style="font:600 13px Man">Retry automatically when back online</span><span class="toggle on"></span></div></div>
<div style="padding:10px 18px 34px;display:flex;flex-direction:column;gap:10px"><div class="btn">Try again</div><div class="btn o">Back to project</div></div>''')

def s23():
    st = [("chat", "Write a brief", "Chat for 2 minutes, get a plan", V, "#fff"), ("image", "Start from a template", "Packaging, packshots, scenes", C["soft"], V), ("brush", "Edit a photo you have", "Clean up, extend or restyle", "#FFE4DB", VE)]
    s = "".join(f'<div class="card" style="display:flex;gap:14px;align-items:center;padding:14px;text-align:left"><span style="width:44px;height:44px;border-radius:14px;background:{b};display:grid;place-items:center;flex:none">{ic(i,21,c,2)}</span><div style="flex:1"><div style="font:700 14.5px Man">{t}</div><div class="mu" style="font:500 12px Man;margin-top:2px">{d}</div></div>{ic("chev",18,M)}</div>' for i, t, d, b, c in st)
    shapes = (f'<div style="position:relative;width:200px;height:150px;margin:6px auto 0">'
              f'<i style="position:absolute;left:20px;top:30px;width:96px;height:110px;border-radius:22px;background:{P};transform:rotate(-10deg)"></i>'
              f'<i style="position:absolute;left:86px;top:12px;width:96px;height:118px;border-radius:22px;background:{I};transform:rotate(8deg)"></i>'
              f'<i style="position:absolute;left:64px;top:44px;width:74px;height:74px;border-radius:50%;background:{VE}"></i>'
              f'<span style="position:absolute;left:84px;top:64px">{ic("plus",34,"#fff",2.6)}</span></div>')
    return screen(f'''
{top("Wedding stationery", "New project · 0 assets", right=f'<div class="ib">{ic("dots",20)}</div>')}
<div class="body" style="text-align:center;gap:12px">{shapes}
 <div class="u" style="font:700 21px/1.2 Unb;letter-spacing:-.03em">Nothing here yet</div>
 <p class="mu" style="font:500 13.5px/1.5 Man;margin:-4px 10px 6px">Pick how you'd like to start. Everything you make lands in this project.</p>{s}</div>''', "Projects")

def ad(w, h, src="hero-night.jpg", pos="50% 40%", sc=1.0, align="left"):
    """A finished After Rain advert: image plus brand typography as separate layers."""
    u = w / 1080 * sc
    return (f'<div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;background:#1B1730">'
            f'<img src="img/{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,40,.55) 0%,rgba(20,16,40,0) 26%,rgba(20,16,40,0) 58%,rgba(20,16,40,.82) 100%)"></div>'
            f'<div style="position:absolute;left:{70*u:.0f}px;right:{70*u:.0f}px;top:{64*u:.0f}px;color:#F4F1EC;font:700 {30*u:.0f}px Man;letter-spacing:.42em;text-align:{align}">AFTER RAIN</div>'
            f'<div style="position:absolute;left:{70*u:.0f}px;right:{70*u:.0f}px;bottom:{70*u:.0f}px;color:#F4F1EC;text-align:{align}">'
            f'<div style="font:500 {78*u:.0f}px/1.08 Man;letter-spacing:-.025em">The minute<br>after the storm.</div>'
            f'<div style="font:500 {28*u:.0f}px Man;margin-top:{24*u:.0f}px;opacity:.85;letter-spacing:.04em">Eau de parfum · 50 ml · from 12 January</div></div></div>')

def s25():
    layers = [("tag", "AFTER RAIN", "Wordmark · Manrope 700", True), ("layers", "The minute after the storm.", "Headline · Manrope 500", False), ("image", "Hero V3", "Image · locked", False)]
    l = "".join(f'<div class="li" style="padding:9px 0"><span style="width:32px;height:32px;border-radius:10px;background:{V if on else C["soft"]};display:grid;place-items:center">{ic(i,16,"#fff" if on else V)}</span><div style="flex:1"><div style="font:700 13px Man">{t}</div><div class="mu" style="font:500 11px Man">{d}</div></div>{ic("lock" if i=="image" else "eye",17,M)}</div>' for i, t, d, on in layers)
    return screen(f'''
{top("Text layers", "Post 4:5 · After Rain", right=f'<div class="ib">{ic("undo",19)}</div>')}
<div class="body" style="gap:10px">
 <div style="position:relative;width:286px;height:358px;margin:0 auto;border-radius:14px;overflow:hidden;box-shadow:0 10px 30px rgba(27,23,48,.25)">{ad(286, 358)}
  <div style="position:absolute;left:12px;top:10px;width:118px;height:24px;border:2px solid {VE};border-radius:3px"></div>
  {"".join(f'<i style="position:absolute;left:{x}px;top:{y}px;width:8px;height:8px;background:#fff;border:2px solid {VE}"></i>' for x, y in ((8,6),(126,6),(8,30),(126,30)))}</div>
 <div class="seg"><span class="on">Brand font</span><span>Size</span><span>Colour</span><span>Align</span></div>
 <div class="card" style="padding:2px 14px">{l}</div></div>
<div style="padding:8px 18px 32px"><div class="btn">Save post · text stays editable</div></div>''')

SCREENS = [("S01-welcome", s01), ("S02-goal", s02), ("S03-brand-kit", s24), ("S04-studio", s03), ("S05-chat-brief", s04), ("S06-brief-card", s05),
           ("S07-create", s06), ("S08-choose-look", s07), ("S09-generating", s08), ("S10-drafts", s09), ("S11-refine", s10), ("S12-compare", s11),
           ("S13-versions", s12), ("S14-final", s13), ("S15-export", s14), ("S16-review", s15), ("S17-projects", s16), ("S18-project", s17),
           ("S19-explore", s18), ("S20-credits", s19), ("S21-privacy", s20), ("S22-blocked", s21), ("S23-offline", s22), ("S24-empty", s23), ("S25-text-layers", s25)]
