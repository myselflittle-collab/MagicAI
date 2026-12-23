import { useEffect, useRef, useState } from 'react'
import { ArrowDown, ArrowLeft, ArrowRight, ArrowUp, ArrowUpRight, Bookmark, CalendarRange, Check, Coffee, Copy, Image as ImageIcon, LayoutGrid, Library, Lightbulb, MessageSquare, PenLine, Plus, RotateCcw, Search, Sparkles, Trash2, X } from 'lucide-react'
import { art, EXAMPLE_PROMPT, LIBRARY_SEED, PROMPTS, RATIOS, REPLIES, STYLES, TEMPLATE_CATS, TEMPLATES } from './data.js'

const reduced = () => window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const ICONS = { Coffee, Lightbulb, PenLine, CalendarRange }
const TABS = [['chat', 'Chat', MessageSquare], ['create', 'Create', Sparkles], ['templates', 'Templates', LayoutGrid], ['library', 'Library', Library]]

function Symbol({ size = 28, light }) {
  return (
    <svg width={size} height={size} viewBox="0 0 32 32" aria-hidden="true">
      <path d="M6 20c0-7 5-12 10-12s7 3 7 6-3 5-6 5-5-2-5-5 3-8 9-8" fill="none" stroke={light ? '#FCFBF7' : '#151613'} strokeWidth="3" strokeLinecap="round" />
      <circle cx="25" cy="24" r="3.2" fill="#DFFF45" />
    </svg>
  )
}
const Wordmark = ({ light, size = 28 }) => <span className="wordmark"><Symbol size={size} light={light} /><span>magic<b>AI</b></span></span>

function useReveal() {
  useEffect(() => {
    const els = [...document.querySelectorAll('[data-reveal]')]
    if (!('IntersectionObserver' in window)) { els.forEach((e) => e.classList.add('in')); return }
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) } }), { threshold: 0.18 })
    els.forEach((e) => io.observe(e)); return () => io.disconnect()
  }, [])
}

function Reply({ r }) {
  return (<div className="reply"><p>{r.intro}</p><ul>{r.items.map(([a, b]) => <li key={a}><b>{a}</b> — {b}</li>)}</ul><p>{r.outro}</p></div>)
}

export default function App() {
  const [screen, setScreen] = useState('chat')
  const [dir, setDir] = useState('tab')
  // chat
  const [thread, setThread] = useState([{ me: true, text: PROMPTS[0].label }, { me: false, id: 'names' }])
  const [draft, setDraft] = useState('')
  const [typing, setTyping] = useState(false)
  const [notice, setNotice] = useState(false)
  const [altShown, setAltShown] = useState(false)
  const [confirmNew, setConfirmNew] = useState(false)
  // create
  const [cPrompt, setCPrompt] = useState(EXAMPLE_PROMPT)
  const [cStyle, setCStyle] = useState('chrome')
  const [ratio, setRatio] = useState('1:1')
  const [phase, setPhase] = useState('form')
  const genT = useRef(0)
  // templates
  const [q, setQ] = useState('')
  const [cat, setCat] = useState('All')
  const [tpl, setTpl] = useState(null)
  const [tForm, setTForm] = useState({ name: '', goal: '', tone: 'Playful' })
  // library
  const [lib, setLib] = useState(LIBRARY_SEED)
  const [lFilter, setLFilter] = useState('All')
  const [sort, setSort] = useState('recent')
  const [item, setItem] = useState(null)
  // shared
  const [toast, setToast] = useState(null)
  const toastT = useRef(0)
  const stage = useRef(null)
  const scrollRef = useRef(null)
  useReveal()

  const go = (s, d = 'tab') => { setDir(d); setScreen(s); setToast(null) }
  const say = (msg, action, ms = 3200) => { setToast({ msg, action }); clearTimeout(toastT.current); toastT.current = setTimeout(() => setToast(null), ms) }
  const toPhone = (s) => { go(s); stage.current?.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'start' }) }
  useEffect(() => { const el = scrollRef.current; if (el && screen === 'chat') el.scrollTo({ top: el.scrollHeight, behavior: reduced() ? 'auto' : 'smooth' }) }, [thread, typing, notice, screen])

  const ask = (pid, text) => {
    setNotice(false); setAltShown(false)
    setThread((t) => [...t, { me: true, text }]); setTyping(true)
    setTimeout(() => { setTyping(false); setThread((t) => [...t, { me: false, id: pid }]) }, reduced() ? 0 : 900)
  }
  const send = (e) => {
    e.preventDefault(); const v = draft.trim(); if (!v) return
    const hit = PROMPTS.find((p) => p.label.toLowerCase() === v.toLowerCase())
    if (hit) { setDraft(''); ask(hit.id, hit.label) } else setNotice(true)   // keep the draft, never fake an answer
  }
  const lastReply = [...thread].reverse().find((m) => !m.me)
  const saveText = (id) => {
    const r = REPLIES[id]; const key = 'chat-' + id + (altShown ? '-alt' : '')
    if (lib.some((x) => x.id === key)) { say('Already in your Library.'); return }
    setLib((l) => [{ id: key, kind: 'text', title: r.intro.replace(/[:.]$/, ''), meta: 'Text · Chat', body: r.items.map((i) => i[0]).join(' · '), at: Date.now() }, ...l])
    say('Saved to Library.', { label: 'View', fn: () => { setLFilter('All'); go('library') } })
  }
  const newChat = () => { if (draft.trim()) { setConfirmNew(true); return } setThread([]); setNotice(false) }

  const generate = () => { setPhase('gen'); genT.current = setTimeout(() => setPhase('result'), reduced() ? 0 : 1600) }
  const cancelGen = () => { clearTimeout(genT.current); setPhase('form') }
  const styleObj = STYLES.find((s) => s.id === cStyle)
  const imgKey = 'img-' + cStyle + '-' + ratio
  const imgSaved = lib.some((x) => x.id === imgKey)
  const saveImg = () => {
    if (imgSaved) return
    setLib((l) => [{ id: imgKey, kind: 'image', title: 'Glass flower', meta: `Image · ${styleObj.name}`, img: styleObj.thumb, ratio, at: Date.now() }, ...l]); say('Image saved.')
  }
  const promptOk = cPrompt.trim().toLowerCase() === EXAMPLE_PROMPT.toLowerCase()

  const shownTpl = TEMPLATES.filter((t) => (cat === 'All' || t.cat === cat) && t.title.toLowerCase().includes(q.toLowerCase()))
  const useTemplate = () => {
    const n = tForm.name || 'Rooftop Atlas', g = tForm.goal || 'a zine people want to collect'
    setTpl(null); go('chat', 'fwd'); ask('brief', `Write a creative brief for “${n}”. Goal: ${g}. Tone: ${tForm.tone.toLowerCase()}.`)
  }
  const openTemplate = (t) => { if (t.reply === 'create') { setCPrompt(EXAMPLE_PROMPT); setPhase('form'); go('create', 'fwd'); return } if (t.id === 'outline' || t.id === 'campaign' || t.id === 'names' || t.id === 'caption' || t.id === 'rewrite') { setTpl(t); setDir('fwd') } }

  const shownLib = lib.filter((x) => lFilter === 'All' || (lFilter === 'Images' ? x.kind === 'image' : x.kind === 'text')).sort((a, b) => (sort === 'recent' ? b.at - a.at : a.at - b.at))
  const del = (x) => {
    const idx = lib.findIndex((y) => y.id === x.id)
    setLib((l) => l.filter((y) => y.id !== x.id)); setItem(null)
    say('Item deleted.', { label: 'Undo', fn: () => setLib((l) => { const c = [...l]; c.splice(idx, 0, x); return c }) }, 5000)
  }

  const [onb, setOnb] = useState(null)   // null | 'welcome' | 'intent'
  const [intent, setIntent] = useState('words')
  const finishOnb = () => { setOnb(null); go(intent === 'words' ? 'chat' : intent === 'visual' ? 'create' : 'templates', 'fwd') }

  return (
    <div className="page">
      <header className="top">
        <div className="wrap top-in">
          <a href="#" aria-label="magicAI home"><Wordmark /></a>
          <nav className="nav"><a href="#explore">Explore</a><a href="#how">How it works</a><a href="#about">About</a></nav>
          <button className="demo" onClick={() => toPhone('chat')}>Try the demo <ArrowUpRight size={16} /></button>
        </div>
      </header>

      <section className="wrap hero">
        <div className="hcopy">
          <img className="h-ribbon" src={art('s-ribbon')} alt="" />
          <h1><span className="ln"><span>Make</span></span><span className="ln"><span>something</span></span><span className="ln"><span>from <em className="outline">nothing.</em></span></span></h1>
          <p className="intro">Write, explore and turn an unfinished thought into something worth keeping.</p>
          <div className="hcta"><button className="btn citron-on-carbon" onClick={() => toPhone('chat')}>Explore the app <ArrowRight size={18} /></button><a href="#how" className="tlink">How it works <ArrowDown size={16} /></a></div>
        </div>
        <div className="stage" ref={stage}>
          <img className="h-liquid" src={art('s-liquid')} alt="" />
          <div className="phone" aria-label="MagicAI interactive prototype">
            <div className={'view ' + dir} key={(onb || screen) + (screen === 'create' ? phase : '') + (tpl ? tpl.id : '') + (item ? item.id : '')} ref={scrollRef}>

              {onb === 'welcome' && (<div className="scr onb">
                <Wordmark light size={20} />
                <img className="welcome-art" src={art('flower-chrome')} alt="" />
                <h2 className="disp">Ideas are just the <span className="cit">beginning.</span></h2>
                <p className="sub">A place to explore, create and make things your own.</p>
                <button className="btn citron wide" onClick={() => { setDir('fwd'); setOnb('intent') }}>Get started</button>
                <button className="tlink light" onClick={() => setOnb(null)}>Skip</button>
              </div>)}
              {onb === 'intent' && (<div className="scr onb">
                <button className="icon" aria-label="Back" onClick={() => { setDir('back'); setOnb('welcome') }}><ArrowLeft size={20} /></button>
                <h2 className="disp sm">What do you want to make?</h2>
                <div className="intents" role="radiogroup">{[['words', 'Words and ideas.', 's-ribbon'], ['visual', 'Something visual.', 's-chrome'], ['plan', 'A plan to get started.', 's-ceramic']].map(([k, l, a]) => (
                  <button key={k} role="radio" aria-checked={intent === k} className={'intent' + (intent === k ? ' on' : '')} onClick={() => setIntent(k)}><img src={art(a)} alt="" /><span>{l}</span>{intent === k && <i className="chk"><Check size={12} strokeWidth={3} /></i>}</button>))}</div>
                <button className="btn citron wide" onClick={finishOnb}>Let’s make it</button>
              </div>)}

              {!onb && screen === 'chat' && (<div className="scr chat">
                <div className="ahead"><Wordmark light size={20} /><button className="icon" aria-label="New conversation" onClick={newChat}><Plus size={20} /></button></div>
                {thread.length === 0 ? (<div className="empty-chat">
                  <span className="disc-art"><img src={art('s-ribbon')} alt="" /></span>
                  <h2 className="disp sm">What’s on your mind?</h2>
                  <p className="sub">Start with an idea, even if it’s unfinished.</p>
                  {PROMPTS.slice(1).map((p) => { const I = ICONS[p.icon]; return <button key={p.id} className="pcard" onClick={() => ask(p.id, p.label)}><I size={18} />{p.short}</button> })}
                </div>) : (<div className="thread">
                  {thread.map((m, i) => m.me ? <div key={i} className="bubble">{m.text}</div> : (
                    <div key={i} className="ai"><div className="ai-id"><Symbol size={20} light /> magicAI <span className="samp">Sample conversation</span></div>
                      <Reply r={altShown && i === thread.length - 1 && REPLIES[m.id].alt ? REPLIES[m.id].alt : REPLIES[m.id]} />
                      {i === thread.length - 1 && (<div className="acts">
                        <button onClick={() => { navigator.clipboard?.writeText(REPLIES[m.id].items.map((x) => x.join(' — ')).join('\n')).catch(() => {}); say('Copied.') }}><Copy size={16} /> Copy</button>
                        <button onClick={() => saveText(m.id)}><Bookmark size={16} /> Save</button>
                        {REPLIES[m.id].alt && <button onClick={() => setAltShown((a) => !a)}><RotateCcw size={16} /> {altShown ? 'Original' : 'Another variation'}</button>}
                      </div>)}
                    </div>))}
                  {typing && <div className="typing" aria-label="Preparing sample response"><i /><i /><i /></div>}
                  {!typing && lastReply && (<div className="next">{PROMPTS.filter((p) => p.id !== lastReply.id).slice(0, 3).map((p) => <button key={p.id} onClick={() => ask(p.id, p.label)}>{p.short}</button>)}</div>)}
                </div>)}
                {notice && <p className="notice" role="status">This demo uses prepared responses. Choose an example to preview a conversation.</p>}
                <form className="composer" onSubmit={send}><input value={draft} onChange={(e) => { setDraft(e.target.value); setNotice(false) }} placeholder="Start with an idea…" aria-label="Message" /><button className="send" disabled={!draft.trim()} aria-label="Send"><ArrowUp size={18} strokeWidth={2.4} /></button></form>
                {confirmNew && (<div className="scrim"><div className="sheet" role="dialog" aria-modal="true"><h3>Start a new conversation?</h3><p>Your unsent draft will be cleared.</p><button className="btn citron wide" onClick={() => { setDraft(''); setThread([]); setConfirmNew(false); setNotice(false) }}>Start new</button><button className="btn ghost wide" onClick={() => setConfirmNew(false)}>Keep my draft</button></div></div>)}
              </div>)}

              {!onb && screen === 'create' && phase === 'form' && (<div className="scr">
                <div className="ahead"><h3 className="hdr">Create image</h3><button className="icon" aria-label="Recent images" onClick={() => { setLFilter('Images'); go('library') }}><ImageIcon size={19} /></button></div>
                <p className="sub">Give your imagination a visual direction.</p>
                <label className="lbl" htmlFor="cp">Prompt</label>
                <textarea id="cp" className="prompt" value={cPrompt} onChange={(e) => setCPrompt(e.target.value)} />
                {!promptOk && <p className="hint">Prepared artwork exists for one prompt. <button className="tlink cit" onClick={() => setCPrompt(EXAMPLE_PROMPT)}>Try an example</button></p>}
                {promptOk && <button className="tlink cit sm" onClick={() => setCPrompt(EXAMPLE_PROMPT)}>Try an example</button>}
                <p className="lbl">Visual style</p>
                <div className="styles" role="radiogroup">{STYLES.map((s) => (
                  <button key={s.id} role="radio" aria-checked={cStyle === s.id} className={'stile' + (cStyle === s.id ? ' on' : '')} onClick={() => setCStyle(s.id)}><img src={art(s.thumb)} alt="" /><span>{s.name}</span>{cStyle === s.id && <i className="chk"><Check size={12} strokeWidth={3} /></i>}</button>))}</div>
                <p className="lbl">Aspect ratio</p>
                <div className="ratios">{RATIOS.map(([r, v]) => <button key={r} className={ratio === r ? 'on' : ''} aria-pressed={ratio === r} onClick={() => setRatio(r)}><i style={{ width: v >= 1 ? 16 : 16 * v, height: v >= 1 ? 16 / v : 16 }} />{r}</button>)}</div>
                <div className="sticky-act"><button className="btn citron wide" disabled={!promptOk} onClick={generate}>Generate preview</button><small>Preview uses prepared artwork.</small></div>
              </div>)}
              {!onb && screen === 'create' && phase === 'gen' && (<div className="scr gen">
                <div className="gen-art"><img src={art(styleObj.thumb)} alt="" /></div>
                <h2 className="disp sm">Taking shape…</h2>
                <p className="sub">Preparing your sample preview.</p>
                <div className="prog"><i /></div>
                <button className="btn ghost" onClick={cancelGen}>Cancel</button>
              </div>)}
              {!onb && screen === 'create' && phase === 'result' && (<div className="scr">
                <div className="ahead"><button className="icon" aria-label="Back to Create" onClick={() => { setDir('back'); setPhase('form') }}><ArrowLeft size={20} /></button><h3 className="hdr">Your preview</h3><span className="sp" /></div>
                <div className={'result r' + ratio.replace(':', '-')}><img src={art(styleObj.thumb)} alt={`Glass flower with folded chrome petals, ${styleObj.name} style`} /></div>
                <h3 className="rtitle">Glass flower</h3>
                <p className="meta">{styleObj.name.toUpperCase()} · {ratio} · SAMPLE ARTWORK</p>
                <details className="pdet"><summary>Prompt</summary><p>{EXAMPLE_PROMPT}</p></details>
                <button className={'btn wide ' + (imgSaved ? 'saved' : 'citron')} onClick={saveImg} aria-live="polite">{imgSaved ? <>Saved to library <Check size={16} /></> : 'Save to library'}</button>
                <button className="btn ghost wide" onClick={() => { setDir('back'); setPhase('form') }}>Try another style</button>
              </div>)}

              {!onb && screen === 'templates' && !tpl && (<div className="scr">
                <h2 className="disp sm">Start with a direction.</h2>
                <label className="search"><Search size={18} /><input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Find a template" aria-label="Find a template" /></label>
                <div className="pills">{TEMPLATE_CATS.map((c) => <button key={c} className={cat === c ? 'on' : ''} aria-pressed={cat === c} onClick={() => setCat(c)}>{c}</button>)}</div>
                {cat === 'All' && !q && (<article className="featured"><div><b>Creative brief</b><p>Turn a rough idea into a clear direction.</p><button className="btn citron sm" onClick={() => { setTpl({ id: 'brief', title: 'Creative brief' }); setDir('fwd') }}>Use template</button></div><img src={art('s-ceramic')} alt="" /></article>)}
                {shownTpl.length ? (<div className="tgrid">{shownTpl.map((t) => (<button key={t.id} className="tcard" onClick={() => (t.reply === 'create' ? openTemplate(t) : (setTpl({ ...t, id: t.reply === 'plan' || t.reply === 'concept' ? 'brief' : t.id }), setDir('fwd')))}><img src={art(t.art)} alt="" /><b>{t.title}</b><small>{t.cat}</small></button>))}</div>)
                  : (<div className="empty"><p>No templates match your search.</p><button className="btn ghost sm" onClick={() => { setQ(''); setCat('All') }}>Clear filters</button></div>)}
              </div>)}
              {!onb && screen === 'templates' && tpl && (<div className="scr">
                <div className="ahead"><button className="icon" aria-label="Back to templates" onClick={() => { setDir('back'); setTpl(null) }}><ArrowLeft size={20} /></button><span className="samp">Template</span><span className="sp" /></div>
                <h2 className="disp sm">{tpl.title}</h2>
                <p className="sub">Answer three questions; MagicAI turns them into a structured prompt.</p>
                <label className="field"><span>Project name</span><input value={tForm.name} onChange={(e) => setTForm((f) => ({ ...f, name: e.target.value }))} placeholder="e.g. Rooftop Atlas" /></label>
                <label className="field"><span>Goal</span><input value={tForm.goal} onChange={(e) => setTForm((f) => ({ ...f, goal: e.target.value }))} placeholder="What should it achieve?" /></label>
                <p className="lbl">Desired tone</p>
                <div className="pills">{['Playful', 'Calm', 'Bold'].map((t) => <button key={t} className={tForm.tone === t ? 'on' : ''} aria-pressed={tForm.tone === t} onClick={() => setTForm((f) => ({ ...f, tone: t }))}>{t}</button>)}</div>
                <button className="tlink cit sm" onClick={() => setTForm({ name: 'Rooftop Atlas', goal: 'a zine people want to collect', tone: 'Playful' })}>Use sample project</button>
                <button className="btn citron wide" onClick={useTemplate}>Use in Chat</button>
              </div>)}

              {!onb && screen === 'library' && !item && (<div className="scr">
                <h2 className="disp sm">Worth keeping.</h2>
                <p className="sub">Your saved words, ideas and images.</p>
                <div className="lctl"><div className="pills">{['All', 'Images', 'Text'].map((f) => <button key={f} className={lFilter === f ? 'on' : ''} aria-pressed={lFilter === f} onClick={() => setLFilter(f)}>{f}</button>)}</div>
                  <button className="tlink light sm" onClick={() => setSort((s) => (s === 'recent' ? 'oldest' : 'recent'))}>{sort === 'recent' ? 'Most recent' : 'Oldest first'}</button></div>
                {shownLib.length === 0 ? (<div className="empty"><span className="disc-art"><img src={art('s-glass')} alt="" /></span><h3>Room for your next idea.</h3><p>Save a response or artwork to find it here.</p><button className="btn citron sm" onClick={() => go('create')}>Explore Create</button></div>) : (
                  <div className="lgrid">{shownLib.map((x) => (<button key={x.id} className={'lcard ' + x.kind} onClick={() => { setItem(x); setDir('fwd') }}>
                    {x.kind === 'image' ? <img src={art(x.img)} alt="" /> : <p className="lbody">{x.body}</p>}
                    <b>{x.title}</b><small>{x.meta}{x.example && <em>Example</em>}</small></button>))}</div>)}
              </div>)}
              {!onb && screen === 'library' && item && (<div className="scr">
                <div className="ahead"><button className="icon" aria-label="Back to library" onClick={() => { setDir('back'); setItem(null) }}><ArrowLeft size={20} /></button><span className="samp">{item.example ? 'Example' : 'Saved'}</span><button className="icon" aria-label="Delete" onClick={() => del(item)}><Trash2 size={18} /></button></div>
                {item.kind === 'image' ? <div className="result"><img src={art(item.img)} alt="" /></div> : <div className="lfull"><p>{item.body}</p></div>}
                <h3 className="rtitle">{item.title}</h3><p className="meta">{item.meta.toUpperCase()}</p>
                {item.kind === 'image' && <details className="pdet" open><summary>Prompt</summary><p>{EXAMPLE_PROMPT}</p></details>}
                <button className="btn ghost wide" onClick={() => { navigator.clipboard?.writeText(item.body || EXAMPLE_PROMPT).catch(() => {}); say('Copied.') }}><Copy size={16} /> Copy {item.kind === 'image' ? 'prompt' : 'text'}</button>
              </div>)}
            </div>

            {toast && <div className="toast" role="status">{toast.msg}{toast.action && <button onClick={() => { toast.action.fn(); setToast(null) }}>{toast.action.label}</button>}</div>}
            {!onb && (<nav className="tabbar" aria-label="App">{TABS.map(([k, l, I]) => (
              <button key={k} className={screen === k ? 'on' : ''} aria-current={screen === k ? 'page' : undefined} onClick={() => { setTpl(null); setItem(null); go(k) }}><span className="ti"><I size={21} strokeWidth={1.75} /></span>{l}</button>))}</nav>)}
          </div>
          <div className="pctl" role="tablist" aria-label="Prototype screens">{TABS.map(([k, l]) => <button key={k} role="tab" aria-selected={!onb && screen === k} className={!onb && screen === k ? 'on' : ''} onClick={() => { setOnb(null); setTpl(null); setItem(null); go(k) }}>{l}</button>)}</div>
          <p className="disc">Interactive concept · Prepared replies and images</p>
        </div>
      </section>

      <section className="wrap explore" id="explore">
        <h2 className="sh" data-reveal>Every idea needs somewhere to go.</h2>
        <div className="egrid">
          {[['chat', 'Think out loud.', 'Find a direction, shape a sentence or explore an idea.', 's-ribbon', 'f-chat'], ['create', 'Give it form.', 'Explore different visual interpretations of a thought.', 'flower-chrome', 'f-create'], ['templates', 'Skip the blank page.', 'Start with a useful structure and make it your own.', 's-ceramic', 'f-tpl'], ['library', 'Keep what clicks.', 'Revisit the words and images worth holding on to.', 's-glass', 'f-lib']].map(([k, t, d, a, c], i) => (
            <article key={k} className={'feat ' + c} data-reveal style={{ '--d': i * 80 + 'ms' }}>
              <div className="ftxt"><span className="mono">{TABS.find((x) => x[0] === k)[1]}</span><h3>{t}</h3><p>{d}</p><button className="flink" onClick={() => toPhone(k)}>Open {TABS.find((x) => x[0] === k)[1]} <ArrowRight size={16} /></button></div>
              <div className="fart"><img src={art(a)} alt="" loading="lazy" /></div>
            </article>))}
        </div>
      </section>

      <section className="thought" id="how">
        <div className="wrap">
          <h2 data-reveal>A thought becomes a <span className="cit">thing.</span></h2>
          <div className="stages">
            <svg className="conn" viewBox="0 0 1000 10" preserveAspectRatio="none" aria-hidden="true"><path d="M0 5 H1000" pathLength="1" /></svg>
            <div className="stg" data-reveal><span className="mono">01 · The prompt</span><div className="spanel ptext">“A sculptural glass flower with folded chrome petals.”</div><p>Start with the image in your head, however rough.</p></div>
            <div className="stg" data-reveal style={{ '--d': '120ms' }}><span className="mono">02 · The direction</span><div className="spanel pdir"><div className="pgrid">{STYLES.map((s) => <div key={s.id} className={'pv' + (s.id === 'chrome' ? ' on' : '')}><img src={art(s.thumb)} alt="" /><span>{s.name}</span></div>)}</div><span className="ratio-ind"><i /> 1:1</span></div><p>Choose a material and a format.</p></div>
            <div className="stg" data-reveal style={{ '--d': '240ms' }}><span className="mono">03 · The result</span><div className="spanel"><img className="full" src={art('flower-chrome')} alt="Glass flower with folded chrome petals, chrome style" /></div><p>A prepared sample artwork for that exact prompt.</p></div>
          </div>
          <button className="btn citron" onClick={() => { setCPrompt(EXAMPLE_PROMPT); setCStyle('chrome'); setRatio('1:1'); setPhase('form'); toPhone('create') }}>Try this prompt <ArrowRight size={18} /></button>
        </div>
      </section>

      <section className="wrap philo" id="about">
        <div data-reveal>
          <h2 className="big-st"><span className="l1">Less blank page.</span><em className="outline l2">More possibility.</em></h2>
          <p>MagicAI is a fictional creative assistant designed to explore expressive interfaces, visual storytelling and the interaction between ideas and tools.</p>
          <div className="row"><button className="btn carbon" onClick={() => toPhone('chat')}>Explore the prototype again</button><button className="tlink" onClick={() => { setOnb('welcome'); setDir('fwd'); stage.current?.scrollIntoView({ behavior: 'smooth', block: 'start' }) }}>View onboarding</button></div>
        </div>
        <img src={art('s-knot')} alt="" loading="lazy" data-reveal />
      </section>

      <footer className="foot">
        <div className="wrap">
          <p className="fwm" data-reveal>magic<b>AI</b></p>
          <div className="frow"><nav><a href="#explore">Explore</a><a href="#how">How it works</a><a href="#about">About</a></nav><a href="#" className="totop">Back to top <ArrowUp size={15} /></a></div>
          <p className="credit">Concept & art direction — Purnananda Mishra · Fictional product · Interactive UI/UX concept · 2026</p>
        </div>
      </footer>
    </div>
  )
}
