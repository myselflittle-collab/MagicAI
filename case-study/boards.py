"""The MagicAI Behance boards (3200 px wide): a digital art exhibition. Every board is a gallery room:
white walls, framed artworks, wall labels, 1-3 phones (one wall of five), variable heights."""
from ui import C, ic, mark, logo
from screens import ad

V, VE, K, P, I, W, M, L = C["violet"], C["verm"], C["carbon"], C["peri"], C["ice"], C["white"], C["mute"], C["line"]
N = 15

CSS = f"""
.board{{width:3200px;position:relative;overflow:hidden;background:{W};color:{K};font-family:Man}}
.board.dark{{background:{K};color:#fff}} .board.vio{{background:{V};color:#fff}} .board.ice{{background:{I}}} .board.peri{{background:#E9E4FF}}
.bh{{position:absolute;top:70px;left:160px;right:160px;display:flex;justify-content:space-between;align-items:center;font:600 26px Man;letter-spacing:.14em;text-transform:uppercase;color:{M}}}
.dark .bh,.vio .bh{{color:rgba(255,255,255,.62)}}
.bf{{position:absolute;bottom:64px;left:160px;right:160px;display:flex;justify-content:space-between;font:500 24px Man;color:{M}}}
.dark .bf,.vio .bf{{color:rgba(255,255,255,.55)}}
.k{{font:700 28px Man;letter-spacing:.16em;text-transform:uppercase;color:{V}}}
.dark .k{{color:{P}}} .vio .k{{color:{I}}}
.h1{{font:700 150px/1.0 Unb;letter-spacing:-.055em}}
.h2{{font:700 104px/1.04 Unb;letter-spacing:-.05em}}
.h3{{font:700 54px/1.12 Unb;letter-spacing:-.04em}}
.lead{{font:500 40px/1.5 Man;color:{M}}}
.dark .lead{{color:#B9B2D8}} .vio .lead{{color:rgba(255,255,255,.82)}}
.ph{{position:absolute;border-radius:78px;padding:16px;background:#fff;box-shadow:0 2px 0 #fff inset,0 0 0 2px #E4E0F3,0 70px 120px -30px rgba(27,23,48,.35)}}
.dark .ph{{background:#2A2447;box-shadow:0 0 0 2px #3a3260,0 70px 120px -20px rgba(0,0,0,.6)}}
.ph img{{display:block;border-radius:62px}}
.frame{{position:absolute;background:#fff;padding:28px;box-shadow:0 1px 0 #fff,0 50px 100px -40px rgba(27,23,48,.45),0 0 0 1px #E4E0F3}}
.frame img{{display:block;width:100%;height:100%;object-fit:cover}}
.lbl{{position:absolute;width:440px;background:#fff;padding:28px 30px;border-radius:6px;box-shadow:0 0 0 1px #E4E0F3;font:500 28px/1.45 Man;color:#5B5576}}
.lbl b{{display:block;font:700 32px/1.3 Man;color:{K};margin-bottom:4px}} .lbl i{{display:block;font:600 21px Man;font-style:normal;letter-spacing:.08em;text-transform:uppercase;color:{V};margin-bottom:10px}}
.dark .lbl{{background:#241E40;box-shadow:0 0 0 1px #3a3260;color:#B9B2D8}} .dark .lbl b{{color:#fff}} .dark .lbl i{{color:{P}}}
.num{{display:inline-grid;place-items:center;width:58px;height:58px;border-radius:50%;background:{VE};color:#fff;font:700 26px Unb}}
.chipb{{display:inline-flex;align-items:center;gap:12px;font:700 26px Man;padding:16px 26px;border-radius:999px;background:#fff;box-shadow:0 0 0 2px {L}}}
"""

def board(n, room, inner, h=1800, cls=""):
    return (f'<section class="board {cls}" style="height:{h}px"><div class="bh"><span>MagicAI · An exhibition in {N} rooms</span><span>Room {n:02d} · {room}</span></div>'
            f'{inner}<div class="bf"><span>Concept app · all brands, people and images are fictional</span><span>Concept &amp; art direction: Purnananda Mishra</span></div></section>')

def ph(name, x, y, w=560, rot=0, z=2):
    return (f'<div class="ph" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<img src="out/screens/{name}.png" width="{w}" height="{w*844/390:.0f}"></div>')

def fr(src, x, y, w, h, pos="center", z=1, pad=28, rot=0):
    return (f'<div class="frame" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:{pad}px;z-index:{z};transform:rotate({rot}deg)">'
            f'<img src="img/{src}" style="object-position:{pos}"></div>')

def lbl(x, y, tag, title, text, w=440, z=3):
    return f'<div class="lbl" style="left:{x}px;top:{y}px;width:{w}px;z-index:{z}"><i>{tag}</i><b>{title}</b>{text}</div>'

def txt(x, y, w, html, z=2):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;z-index:{z}">{html}</div>'

def frh(html, x, y, w, h, pad=28, z=1, extra=""):
    return f'<div class="frame" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:{pad}px;z-index:{z};{extra}">{html}</div>'

def crop(name, x, y, sx, sy, sw, sh, scale=2.4, z=2):
    W, H = sw * scale, sh * scale
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{W:.0f}px;height:{H:.0f}px;border-radius:36px;overflow:hidden;z-index:{z};'
            f'box-shadow:0 0 0 2px #3a3260,0 50px 100px -30px rgba(0,0,0,.6)">'
            f'<img src="out/screens/{name}.png" style="position:absolute;width:{390*scale:.0f}px;left:{-sx*scale:.0f}px;top:{-sy*scale:.0f}px"></div>')

# 01 cover -------------------------------------------------------------------
def b01():
    wall = [("pt-park.jpg", 1660, 170, 660, 820, "50% 40%"), ("hz-photo.jpg", 2360, 170, 680, 470, "50% 50%"), ("in-v3.jpg", 2360, 680, 680, 470, "50% 50%"),
            ("hero-night.jpg", 1660, 1030, 660, 910, "50% 40%"), ("sn2.jpg", 2360, 1190, 330, 330, "50% 50%"), ("rg-poster.jpg", 2710, 1190, 330, 330, "50% 50%"),
            ("bir.jpg", 2360, 1560, 680, 380, "50% 55%")]
    w = "".join(fr(s, x, y, ww, hh, pos, 1, 20) for s, x, y, ww, hh, pos in wall)
    return board(1, "Opening", f'''
{txt(160, 250, 1400, f"""<div style="display:flex;align-items:center;gap:30px">{mark(110)}<span style="font:700 76px Unb;letter-spacing:-.05em">magicai</span></div>
<div class="h1" style="margin-top:100px;font-size:190px;line-height:.98">Ideas in.<br>Anything<br><span style="color:{V}">out.</span></div>
<p class="lead" style="margin-top:56px;width:1180px">Product and brand design for an AI creative studio: portraits, products, food, rooms, posters and animals, briefed, refined, resized and kept in one place.</p>
<div style="display:flex;gap:16px;margin-top:56px">{''.join(f'<span class="chipb">{t}</span>' for t in ('25 screens', 'Brief → image → refine → export', 'iOS concept'))}</div>""")}
{w}
{ph("S14-final", 1440, 1040, 440, -3, 3)}
{lbl(160, 1640, "Artworks 01–07", "Seven projects, one studio", "A portrait, a horse, a living room, a perfume, sneakers, a travel poster and a biryani, all made and refined in the app.", 1100)}
''', 2100)

# 02 problem -----------------------------------------------------------------
def b02():
    probs = [("Prompts are guesswork", "People know the feeling they want, not the words an image model needs. Ten tries give ten unrelated pictures.", P),
             ("Every edit starts over", "Asking for a new background redraws the whole picture, and the face or product that was right changes.", I),
             ("Sizes break the image", "A post, a story and a banner need three crops. Stretching or cropping cuts the subject in half.", "#FFD9CE")]
    cards = "".join(f'''<div style="position:absolute;left:{160+k*640}px;top:1090px;width:600px;height:520px;border-radius:40px;background:{c};padding:48px">
<span class="num" style="background:{K}">{k+1}</span><div class="h3" style="font-size:44px;margin-top:36px">{t}</div><p style="font:500 30px/1.5 Man;margin-top:22px;color:#3a3452">{d}</p></div>''' for k, (t, d, c) in enumerate(probs))
    return board(2, "The visitor", f'''
{txt(160, 220, 1900, f"""<div class="k">Who this is for</div><div class="h2" style="margin-top:34px">Every small brand needs new pictures every week. Few can afford a studio.</div>
<p class="lead" style="margin-top:44px;width:1700px">Coffee roasters, restaurants, sneaker labels, jewellers, interior designers and creators post every day. They know the feeling they want, but not the words, the software or the budget to get there.</p>""")}
{cards}
{ph("S05-chat-brief", 2280, 260, 560, 4)}
{lbl(2280, 1560, "Screen 05", "It starts with a conversation", "A coffee roaster's vague idea becomes a usable brief in three questions.", 620)}
''', 1900)

# 03 identity ------------------------------------------------------------------
def b03():
    pal = [("Studio White", W, K, "#F8F7FF", "Walls, canvas"), ("Carbon Violet", K, "#fff", "#1B1730", "Type, dark rooms"), ("Electric Violet", V, "#fff", "#6B4EFF", "Actions, focus"),
           ("Periwinkle", P, K, "#BDB0FF", "Selection"), ("Vermilion", VE, "#fff", "#FF714D", "Finals, warmth"), ("Ice Blue", I, K, "#CDEBFF", "Calm notes")]
    sw = "".join(f'<div style="position:absolute;left:{160+k*480}px;top:1260px;width:450px;height:420px;border-radius:36px;background:{b};color:{c};padding:38px;box-shadow:0 0 0 2px {L}">'
                 f'<div style="font:700 34px Man">{n}</div><div style="font:600 26px Man;opacity:.75;margin-top:6px">{hx}</div><div style="position:absolute;left:38px;bottom:36px;font:600 24px Man;opacity:.75">{u}</div></div>' for k, (n, b, c, hx, u) in enumerate(pal))
    return board(3, "Identity", f'''
{txt(160, 220, 1300, f"""<div class="k">The mark</div><div class="h2" style="margin-top:34px">A crown of peaks, and one warm dot.</div>
<p class="lead" style="margin-top:40px;width:1200px">The M reads as hills, a crown or a waveform: a place where ideas rise. The vermilion dot is the spark that marks every finished piece in the app.</p>""")}
<div style="position:absolute;left:1560px;top:220px;width:700px;height:860px;border-radius:48px;background:{K};display:grid;place-items:center">{mark(380)}</div>
<div style="position:absolute;left:2320px;top:220px;width:720px;height:410px;border-radius:48px;background:#fff;box-shadow:0 0 0 2px {L};display:grid;place-items:center">{logo(110)}</div>
<div style="position:absolute;left:2320px;top:670px;width:720px;height:410px;border-radius:48px;background:#fff;box-shadow:0 0 0 2px {L};padding:44px">
 <div style="font:700 92px/1 Unb;letter-spacing:-.05em">Aa</div><div style="font:600 26px Man;margin-top:20px">Unbounded · display</div>
 <div style="font:500 58px/1 Man;margin-top:34px">Aa Bb 0123</div><div style="font:600 26px Man;margin-top:16px;color:{M}">Manrope · interface</div></div>
{sw}''', 1860)

# 04 the journey (signature) ----------------------------------------------------
def b04():
    s = "".join(fr(f, 160 + (k % 2) * 330, 760 + (k // 2) * 330, 300, 300, pad=14) for k, f in enumerate(["st-photo.jpg", "st-clay.jpg", "st-water.jpg", "st-riso.jpg"]))
    d = "".join(fr(f, 940 + (k % 2) * 330, 760 + (k // 2) * 330, 300, 300, pad=14, z=2 if f == "d3.jpg" else 1) for k, f in enumerate(["d1.jpg", "d2.jpg", "d3.jpg", "d4.jpg"]))
    hi = f'<div style="position:absolute;left:926px;top:1076px;width:328px;height:328px;border:8px solid {VE};border-radius:6px;z-index:3"></div>'
    arrow = lambda x: f'<svg style="position:absolute;left:{x}px;top:1010px" width="90" height="60" viewBox="0 0 90 60"><path d="M4 30h76M58 8l22 22-22 22" fill="none" stroke="{V}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    mask = f'<div style="position:absolute;left:1760px;top:760px;width:560px;height:840px;z-index:2;pointer-events:none"><div style="position:absolute;left:28px;right:28px;top:28px;height:330px;background:rgba(107,78,255,.42);border-radius:0 0 50% 50%/0 0 30% 30%;border-bottom:5px dashed #fff"></div></div>'
    steps = [(160, "1 · Style", "Free previews of one prompt"), (940, "2 · Drafts", "Four full-size takes, 4 credits"), (1760, "3 · Refine", "Brush only the sky"), (2420, "4 · Final", "One credit later")]
    st = "".join(f'<div style="position:absolute;left:{x}px;top:640px;font:700 30px Man;letter-spacing:.04em"><span style="color:{VE}">{a}</span><span style="color:{M};font-weight:500;margin-left:14px">{b}</span></div>' for x, a, b in steps)
    return board(4, "The After Rain series", f'''
{txt(160, 210, 2200, f"""<div class="k">One project, start to finish · a perfume launch</div><div class="h2" style="margin-top:30px">One sentence. Four steps. One campaign.</div>
<div style="margin-top:44px;display:inline-flex;gap:20px;align-items:center;background:#fff;border-radius:28px;padding:26px 36px;box-shadow:0 0 0 2px {L};font:500 34px/1.4 Man">
<span style="color:{V};font-weight:800">Brief</span>“A frosted glass perfume on wet stone at dusk, jasmine petals, calm and fresh.”</div>""")}
{st}{s}{arrow(810)}{d}{hi}{arrow(1630)}
{fr("hero-day.jpg", 1760, 760, 560, 840, "50% 30%")}{mask}{arrow(2320)}
{fr("hero-night.jpg", 2420, 760, 620, 930, "50% 30%", 1)}
<span style="position:absolute;left:2960px;top:730px;z-index:4" class="num">★</span>
{lbl(160, 1460, "Artworks 02–09", "Explore before committing", "Style previews are free and low-res. The founder sees the idea in four languages before spending a credit.", 600)}
{lbl(940, 1460, "Artwork 10", "Draft 3", "Picked because it matched every line of the brief: petals, rain on glass, no people.", 600)}
{lbl(1760, 1660, "Artworks 11–12", "Change the sky, keep the bottle", "The brush limits the edit; Protect product copies the bottle back.", 560)}
{lbl(2420, 1740, "Artwork 13", "Final, V3", "Exported as post, story and banner.", 620)}
''', 2080)

# 05 first minutes ----------------------------------------------------------------
def b05():
    return board(5, "First five minutes", f'''
{txt(160, 220, 1300, f"""<div class="k">Onboarding</div><div class="h2" style="margin-top:34px">Two questions, then straight to making.</div>
<p class="lead" style="margin-top:40px;width:1220px">No tour, no wall of features. MagicAI asks what you're making and for your brand kit, so the first image already uses your colours and your real product.</p>""")}
{ph("S01-welcome", 160, 760, 520, -3)}{ph("S02-goal", 800, 700, 520, 0)}{ph("S03-brand-kit", 1440, 640, 520, 3)}
{lbl(2160, 760, "Screen 01", "A promise in one line", "Real outputs on the welcome screen, not stock gradients or robots.", 840)}
{lbl(2160, 1010, "Screen 02", "Intent, not settings", "The goal decides which templates and starting prompts appear first. It can be changed later.", 840)}
{lbl(2160, 1290, "Screen 03 · optional", "A brand kit that does real work", "Colours, name and a product photo. The photo becomes a reference so the product stays accurate in every image.", 840)}
''', 2080)

# 06 studio and brief ----------------------------------------------------------------
def b06():
    return board(6, "Studio and brief", f'''
{ph("S04-studio", 160, 300, 560, -2)}{ph("S05-chat-brief", 840, 240, 560, 0)}{ph("S06-brief-card", 1520, 300, 560, 2)}
{txt(2240, 300, 800, f"""<div class="k">Brief assistant</div><div class="h3" style="margin-top:30px;font-size:64px">The chat writes the brief, not the picture.</div>
<p class="lead" style="margin-top:34px;font-size:34px">Instead of a blank prompt box, a coffee roaster chats for two minutes. The assistant asks only what changes the image: mood, light, people.</p>""")}
{lbl(2240, 1050, "Screen 06", "A brief she can read and edit", "Product, feeling, scene, what to avoid, palette and sizes. It stays attached to the project and feeds every image.", 800)}
{lbl(2240, 1350, "Screen 04", "The studio picks up where she stopped", "Project progress and credits are visible without opening anything.", 800)}
''', 1860, "peri")

# 07 choose a look ----------------------------------------------------------------
def b07():
    arts = "".join(fr(f, 1660 + (k % 2) * 720, 600 + (k // 2) * 700, 660, 660, pad=22) for k, f in enumerate(["hz-photo.jpg", "hz-clay.jpg", "hz-water.jpg", "hz-riso.jpg"]))
    names = "".join(f'<span style="position:absolute;left:{1660 + (k % 2) * 720 + 30}px;top:{600 + (k // 2) * 700 + 590}px;z-index:3;font:700 26px Man;background:#fff;padding:10px 18px;border-radius:999px">Style · {t}</span>'
                    for k, t in enumerate(["Photographic", "Soft clay 3D", "Watercolour", "Risograph"]))
    return board(7, "Choose a look", f'''
{txt(160, 220, 2600, f"""<div class="k">Create · a horse for a book cover</div><div class="h2" style="margin-top:34px">See the idea in four styles<br>before you commit.</div>""")}
{ph("S07-create", 160, 620, 560, -2)}{ph("S08-choose-look", 840, 580, 560, 2)}{arts}{names}
{lbl(160, 1940, "Screen 07", "Prompt from the brief", "Key words highlighted, brand kit applied, cost on the button.", 600)}
{lbl(840, 1940, "Screen 08 · Artworks 03–06", "Styles are free previews", "Credits are spent only on full-size drafts.", 700)}
''', 2280)

# 08 honest generation ----------------------------------------------------------------
def b08():
    return board(8, "While it works", f'''
{txt(160, 220, 1260, f"""<div class="k">Generation · a sneaker launch</div><div class="h2" style="margin-top:34px">Waiting you can trust.</div>
<p class="lead" style="margin-top:40px">Previews sharpen as each draft forms, steps are named, and the time left is honest. Cancel before a draft finishes and its credit comes back.</p>
<p class="lead" style="margin-top:30px">When drafts land, each is checked against the brief, so choosing is about taste, not about spotting mistakes.</p>""")}
{ph("S09-generating", 1500, 260, 600, -2)}{ph("S10-drafts", 2240, 340, 600, 2)}
{lbl(160, 1080, "Screen 09", "Named steps, real progress", "Composition, light and glass, fine detail. Percentages per draft.", 560)}
{lbl(780, 1080, "Screen 10", "Checked against the brief", "Violet heel tab, vermilion stripe, no logos: three ticks for draft 3.", 560)}
<div style="position:absolute;left:160px;top:1400px;width:1180px;border-radius:36px;background:#241E40;box-shadow:0 0 0 1px #3a3260;padding:36px 40px">
 <div style="font:600 24px Man;letter-spacing:.12em;text-transform:uppercase;color:{P}">A typical launch, start to finish</div>
 <div style="display:flex;align-items:baseline;gap:22px;margin-top:14px"><span style="font:700 84px Unb;letter-spacing:-.05em;color:{VE}">7</span><span style="font:600 34px Man;color:#fff">credits ≈ ₹17 on Plus</span></div>
 <div style="font:500 28px/1.5 Man;color:#B9B2D8;margin-top:8px">4 drafts · 1 brush edit · 2 to extend a banner. Brief, style previews and standard exports are free.</div></div>
''', 1900, "dark")

# 09 refine ----------------------------------------------------------------
def b09():
    split = (f'<div class="frame" style="left:1440px;top:640px;width:880px;height:1040px;padding:30px;z-index:1"><div style="position:relative;width:100%;height:100%;overflow:hidden">'
             f'<img src="img/pt-street.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%">'
             f'<div style="position:absolute;inset:0;clip-path:inset(0 0 0 50%)"><img src="img/pt-park.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 40%"></div>'
             f'<div style="position:absolute;top:0;bottom:0;left:50%;width:6px;margin-left:-3px;background:#fff"></div>'
             f'<span style="position:absolute;left:24px;top:24px;font:700 28px Man;background:#fff;padding:12px 20px;border-radius:999px">V1 · Street</span>'
             f'<span style="position:absolute;right:24px;top:24px;font:700 28px Man;background:{V};color:#fff;padding:12px 20px;border-radius:999px">V2 · Golden park</span></div></div>')
    tag = lambda t, c, col: f'<span style="position:absolute;left:20px;bottom:20px;font:700 24px Man;background:{c};color:{col};padding:9px 16px;border-radius:999px">{t}</span>'
    cell = lambda src, t, c, col, x: frh(f'<div style="position:relative;width:100%;height:100%"><img src="img/{src}">{tag(t, c, col)}</div>', x, 1780, 380, 420, 18)
    return board(9, "Refine, don't restart", f'''
{txt(160, 220, 1200, f"""<div class="k">Refine and filters</div><div class="h2" style="margin-top:34px">Change the background.<br>Keep the person.</div>
<p class="lead" style="margin-top:40px">Most image tools redraw everything, and the face you liked changes. In MagicAI you brush what should change; the protected face and hair keep their original pixels.</p>""")}
{ph("S11-refine", 160, 1000, 540, -2)}{ph("S12-compare", 800, 920, 540, 2)}
{split}
{txt(2420, 660, 620, f"""<div class="lbl" style="position:relative;width:620px"><i>Artworks 08–09</i><b>The edit, side by side</b>Drag the handle to compare. The busy street became a park; her face did not change.</div>
<div style="margin-top:30px;border-radius:36px;background:{K};color:#fff;padding:40px"><div style="font:700 92px Unb;letter-spacing:-.05em;color:{VE}">1</div>
<div style="font:600 32px/1.45 Man;margin-top:10px">credit for the edit, instead of 4 for a whole new set of drafts.</div></div>
<div class="lbl" style="position:relative;width:620px;margin-top:30px"><i>Below · close-ups and filters</i><b>Same face, then one tap</b>The face from both versions, then film and black-and-white filters, which are free.</div>""")}
{cell("crop-f1.jpg", "V1 · face", "#fff", K, 1440)}{cell("crop-f2.jpg", "V2 · same face", V, "#fff", 1840)}
{cell("pt-film.jpg", "Filter · Film", "#fff", K, 2240)}{cell("pt-bw.jpg", "Filter · B&W", "#fff", K, 2640)}
''', 2420)

# 10 versions ----------------------------------------------------------------
def b10():
    nodes = [("in-v1.jpg", "V1", "Empty room", 1440, 760), ("in-v2.jpg", "V2", "Styled", 1980, 760),
             ("in-v3.jpg", "V3", "Evening · current", 2520, 760), ("in-v2b.jpg", "V2b", "Terracotta · kept", 1980, 1320)]
    nd = "".join(f'''<div style="position:absolute;left:{x}px;top:{y}px;width:420px;z-index:2"><div class="frame" style="position:relative;width:420px;height:420px;padding:18px;{f"box-shadow:0 0 0 8px {V}" if t=="V3" else ""}"><img src="img/{s}"></div>
<div style="font:700 34px Man;margin-top:24px"><span style="color:{V}">{t}</span> · {d}</div></div>''' for s, t, d, x, y in nodes)
    lines = (f'<svg style="position:absolute;left:0;top:0;z-index:1" width="3200" height="1900"><g fill="none" stroke="{P}" stroke-width="6" stroke-linecap="round">'
             f'<path d="M1860 970H1980"/><path d="M2400 970H2520"/><path d="M2190 1180V1320"/></g></svg>')
    return board(10, "Every idea kept", f'''
{txt(160, 220, 1180, f"""<div class="k">Versions · a living room</div><div class="h2" style="margin-top:34px">Nothing is ever overwritten.</div>
<p class="lead" style="margin-top:40px">Every edit becomes a version and any version can branch. An interior designer styled an empty room, tried terracotta walls as a branch, and lost nothing.</p>""")}
{ph("S13-versions", 300, 720, 520, -2)}{lines}{nd}
''', 2000, "ice")

# 11 every channel ----------------------------------------------------------------
def b11():
    B = lambda w, h, src="bir.jpg", pos="50% 50%", sc=1.0, align="left": ad(w, h, src, pos, sc, align, "ZAFRAAN KITCHEN", "Slow-cooked.<br>Sunday only.", "Hyderabadi dum biryani · Indiranagar")
    return board(11, "Every channel", f'''
{txt(160, 220, 2200, f"""<div class="k">Export · a biryani restaurant</div><div class="h2" style="margin-top:34px">One dish, three finished ads.</div>""")}
{ph("S15-export", 160, 600, 560, -2)}
{frh(B(576, 1024, sc=1.45, align="center"), 880, 560, 620, 1068, 22)}
{frh(B(824, 1030, sc=1.0), 1580, 560, 880, 1086, 28)}
{lbl(2540, 560, "Artwork 11 · Story 9:16", "Centred for thumbs", "Wordmark and headline re-set in the middle, clear of the reply bar.", 500)}
{lbl(2540, 900, "Artwork 12 · Post 4:5", "Left-aligned, editorial", "Headline sits on the dark slate; the food is untouched.", 500)}
{lbl(2540, 1220, "Free", "Standard sizes", "Only extending to a wider frame costs credits.", 500)}
{frh(B(1544, 868, "bir-wide.jpg", "50% 50%", .82), 880, 1760, 1600, 924, 28)}
{lbl(2540, 1760, "Artwork 13 · Banner 16:9 · 1920 × 1080", "Extended, then protected", "Table and cloth are extended at the sides for 2 credits; the handi is pasted back from the original. Type is live text, never generated pixels.", 500)}
''', 2840)

# 12 finish and review ----------------------------------------------------------------
def b12():
    poster = (f'<div style="position:relative;width:844px;height:1055px;overflow:hidden"><img src="img/rg-poster.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 60%">'
              f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,20,60,.55),rgba(40,20,60,0) 30%,rgba(40,20,60,0) 75%,rgba(40,20,60,.6))"></div>'
              f'<div style="position:absolute;left:60px;right:60px;top:64px;color:#FFF4E6;font:700 92px/1.0 Unb;letter-spacing:-.045em">Sunsets<br>that stay.</div>'
              f'<div style="position:absolute;left:60px;bottom:56px;color:#FFF4E6;font:600 28px Man;letter-spacing:.18em">COASTLINE TRAVELS · SUMMER 2027</div></div>')
    return board(12, "Finish and review", f'''
{txt(160, 220, 2600, f"""<div class="k">Final and review · a travel poster</div><div class="h2" style="margin-top:34px;font-size:96px">Finished with real type, reviewed in place.</div>""")}
{ph("S16-review", 160, 560, 560, -2)}{ph("S25-text-layers", 840, 520, 560, 2)}
{frh(poster, 1600, 560, 900, 1111, 28)}
{lbl(2580, 560, "Screen 16", "AI that knows its weak spot", "A travel client asks for a tagline. Text inside generated images often comes out misspelled, so MagicAI adds a text layer instead.", 460)}
{lbl(2580, 1040, "Screen 25", "Editable, on brand", "A restaurant post: wordmark and headline in Manrope, image locked.", 460)}
{lbl(2580, 1360, "Artwork 14 · Poster", "Exactly what was asked", "The tagline, spelled right, in the agency's type.", 460)}
''', 2000)

# 13 projects and explore ----------------------------------------------------------------
def b13():
    return board(13, "Projects and explore", f'''
{txt(160, 220, 1400, f"""<div class="k">Library</div><div class="h2" style="margin-top:34px">One studio, every kind of brand.</div>
<p class="lead" style="margin-top:40px;width:1300px">Projects keep briefs, brand kits and versions together. Explore offers starting points that already work for packaging, product, illustration and characters.</p>""")}
{ph("S17-projects", 160, 780, 520, -2)}{ph("S18-project", 800, 740, 520, 0)}{ph("S19-explore", 1440, 780, 520, 2)}
{fr("dw-closed.jpg", 2160, 220, 420, 420, pad=18)}{fr("dw-open.jpg", 2640, 220, 420, 420, pad=18)}
{fr("dw-bag.jpg", 2160, 700, 420, 420, pad=18)}{fr("dw-close.jpg", 2640, 700, 420, 420, pad=18)}
{lbl(2160, 1200, "Artworks 19–22 · Mithai box, Diwali", "A second brand, kept consistent", "One brand kit and one product reference: the same vermilion-and-gold box across a packshot, a festive scene, a carry bag and a close-up.", 900)}
''', 2120)

# 14 honest by design ----------------------------------------------------------------
def b14():
    names = ["S20-credits", "S21-privacy", "S22-blocked"]
    p = "".join(ph(n, 160 + k * 660, 560, 600, 0) for k, n in enumerate(names))
    labels = [("Credits", "Every cost is listed before you spend it. Cancelled or failed images are refunded."), ("Privacy", "Uploads never train models and are deleted 30 days after a project closes."),
              ("Limits", "No copying living artists by name. Nothing is charged and better prompts are offered.")]
    lb = "".join(lbl(160 + k * 660, 1930, f"Screen {20+k}", t, d, 632) for k, (t, d) in enumerate(labels))
    return board(14, "Honest by design", f'''
{txt(160, 220, 2400, f"""<div class="k">Trust and edge cases</div><div class="h2" style="margin-top:34px">The rooms most AI apps skip.</div>""")}
{p}{crop("S23-offline", 2180, 560, 24, 255, 342, 320, 2.5)}{crop("S24-empty", 2180, 1400, 24, 150, 342, 200, 2.5)}
{lbl(2180, 1930, "Screens 23–24", "Offline and empty", "Prompt saved and credits returned when the connection drops; three clear starts in an empty project.", 855)}
{lb}''', 2320, "dark")

# 15 closing ----------------------------------------------------------------
def b15():
    wall = ["hero-night.jpg", "hz-photo.jpg", "pt-park.jpg", "sn2.jpg", "bir.jpg", "in-v3.jpg", "rg-poster.jpg", "rg-jhumka.jpg"]
    w = "".join(f'<div class="frame" style="left:{1320 + (k % 4) * 440}px;top:{300 + (k // 4) * 600}px;width:400px;height:560px;padding:18px;background:#2A2447;box-shadow:0 0 0 2px #3a3260,0 50px 90px -30px rgba(0,0,0,.6)"><img src="img/{s}"></div>' for k, s in enumerate(wall))
    return board(15, "Exit", f'''
{txt(160, 300, 1080, f"""<div style="display:flex;align-items:center;gap:28px">{mark(96)}<span style="font:700 64px Unb;letter-spacing:-.05em;color:#fff">magicai</span></div>
<div class="h1" style="color:#fff;margin-top:90px;font-size:140px">Thanks for<br>visiting.</div>
<p class="lead" style="color:#CFC8EA;margin-top:50px">MagicAI is a concept by Purnananda Mishra: product strategy, brand identity, interface design and art direction for 25 screens and 15 boards.</p>""", 3)}
{w}
{txt(1320, 1520, 1720, f"""<div style="font:600 28px Man;letter-spacing:.12em;text-transform:uppercase;color:{P}">The exhibition wall · eight projects, one studio</div>
<div style="font:500 30px/1.5 Man;color:#B9B2D8;margin-top:12px">Perfume, horse, portrait, sneakers, biryani, a living room, a travel poster and jewellery.</div>""")}
''', 1800, "dark")

BOARDS = [(f"{k+1:02d}-{n}", f) for k, (n, f) in enumerate([
    ("cover", b01), ("the-visitor", b02), ("identity", b03), ("after-rain-series", b04), ("first-minutes", b05), ("studio-and-brief", b06),
    ("choose-a-look", b07), ("while-it-works", b08), ("refine", b09), ("versions", b10), ("every-channel", b11), ("finish-and-review", b12),
    ("projects-and-explore", b13), ("honest-by-design", b14), ("thank-you", b15)])]
