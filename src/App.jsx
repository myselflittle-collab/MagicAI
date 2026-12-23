import { useState } from 'react'

// Replies and "generated" images are pre-made for this UI concept. No real AI runs here.
const REPLIES = [
  'Here are 3 caption ideas for your café post:\n1. "Brewed slow, served warm ☕"\n2. "Your Monday deserves this."\n3. "Sip. Smile. Repeat."',
  'Sure! A simple 3-day study plan: Day 1 basics and notes, Day 2 practice questions, Day 3 a timed mock test and revision.',
  'Try this subject line: "Your weekend plan just got easier" — short, friendly and clear.',
]
const STYLES = [
  ['Dreamy', ['#A78BFA', '#F472B6', '#FDE68A']],
  ['Neon', ['#22D3EE', '#7C3AED', '#0F172A']],
  ['Sunset', ['#FB923C', '#F43F5E', '#7C2D12']],
  ['Forest', ['#34D399', '#065F46', '#ECFCCB']],
]
const TEMPLATES = [
  ['Instagram caption', 'Catchy captions with hashtags', '#F472B6'],
  ['Email writer', 'Polite, clear emails in seconds', '#60A5FA'],
  ['Study planner', 'A day-by-day plan for any exam', '#34D399'],
  ['Logo ideas', 'Name and logo concepts for a brand', '#FBBF24'],
  ['Resume polish', 'Sharper bullet points for your CV', '#A78BFA'],
  ['Story maker', 'Bedtime stories for kids', '#FB7185'],
]
const SCREENS = [['chat', 'Chat'], ['create', 'Create'], ['templates', 'Templates'], ['me', 'Library']]
const ICONS = {
  chat: 'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z',
  create: 'M12 3l2.5 5.5L20 11l-5.5 2.5L12 19l-2.5-5.5L4 11l5.5-2.5z',
  templates: 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z',
  me: 'M4 19V5a2 2 0 0 1 2-2h12v18H6a2 2 0 0 1-2-2zM8 7h6',
}

function Icon({ d }) {
  return <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={d} /></svg>
}

function Art({ colors, seed = 0 }) {
  const [a, b, c] = colors
  return (
    <svg viewBox="0 0 200 200" width="100%" height="100%" aria-hidden="true">
      <defs>
        <linearGradient id={'bg' + seed} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></linearGradient>
      </defs>
      <rect width="200" height="200" fill={'url(#bg' + seed + ')'} />
      <circle cx={60 + (seed % 3) * 30} cy="70" r="34" fill={c} opacity=".9" />
      <path d={`M0 ${150 - (seed % 4) * 8} Q50 ${110 + (seed % 2) * 20} 100 140 T200 ${125 + (seed % 3) * 10} V200 H0Z`} fill={c} opacity=".55" />
      <path d="M0 175 Q60 150 120 170 T200 160 V200 H0Z" fill={b} opacity=".7" />
    </svg>
  )
}

export default function App() {
  const [screen, setScreen] = useState('chat')
  const [msgs, setMsgs] = useState([{ me: false, t: 'Hi! I am Magic AI. Ask me to write, plan or brainstorm anything.' }])
  const [text, setText] = useState('')
  const [n, setN] = useState(0)
  const [prompt, setPrompt] = useState('A cosy tea stall on a hill at sunrise')
  const [style, setStyle] = useState(0)
  const [busy, setBusy] = useState(false)
  const [images, setImages] = useState([{ id: 1, style: 0, prompt: 'Lotus pond at dawn' }])

  const send = (e) => {
    e.preventDefault()
    if (!text.trim()) return
    setMsgs((m) => [...m, { me: true, t: text.trim() }, { me: false, t: REPLIES[n % REPLIES.length] }])
    setN(n + 1)
    setText('')
  }
  const generate = () => {
    setBusy(true)
    setTimeout(() => { setImages((x) => [{ id: Date.now(), style, prompt }, ...x]); setBusy(false) }, 900)
  }
  const useTemplate = (name) => { setText('Help me with: ' + name.toLowerCase()); setScreen('chat') }

  return (
    <div className="stage">
      <section className="copy">
        <div className="logo"><span className="spark">✦</span>Magic AI</div>
        <h1>Write, plan and create with a little magic.</h1>
        <p>Magic AI is an everyday creative assistant: chat for ideas, turn a sentence into artwork, and start fast with ready-made templates. This is a UI/UX concept with sample replies and artwork.</p>
        <div className="chips">{SCREENS.map(([k, l]) => <button key={k} className={'chip' + (screen === k ? ' on' : '')} onClick={() => setScreen(k)}>{l}</button>)}</div>
        <p className="credit">Concept & art direction: Purnananda Mishra · fictional product</p>
      </section>

      <section className="phone" aria-label="Magic AI app preview">
        <div className="notch" />
        <div className="screen">
          {screen === 'chat' && (
            <div className="chat">
              <div className="pad-top"><h2>Chat</h2></div>
              <div className="msgs">{msgs.map((m, i) => <div key={i} className={'msg' + (m.me ? ' me' : '')}>{m.t}</div>)}</div>
              <form className="composer" onSubmit={send}>
                <input value={text} onChange={(e) => setText(e.target.value)} placeholder="Ask anything…" aria-label="Message" />
                <button type="submit" aria-label="Send">↑</button>
              </form>
            </div>
          )}

          {screen === 'create' && (
            <div className="pad">
              <h2>Create an image</h2>
              <textarea value={prompt} onChange={(e) => setPrompt(e.target.value)} rows="3" aria-label="Describe your image" />
              <div className="styles">{STYLES.map(([name, c], i) => (
                <button key={name} className={'style' + (i === style ? ' on' : '')} onClick={() => setStyle(i)}>
                  <span style={{ background: `linear-gradient(135deg, ${c[0]}, ${c[1]})` }} />{name}
                </button>
              ))}</div>
              <button className="btn wide" onClick={generate} disabled={busy}>{busy ? 'Creating…' : '✦ Generate'}</button>
              <div className={'preview' + (busy ? ' busy' : '')}><Art colors={STYLES[images[0].style][1]} seed={images[0].id % 7} /></div>
              <small className="muted">{images[0].prompt}</small>
            </div>
          )}

          {screen === 'templates' && (
            <div className="pad">
              <h2>Templates</h2>
              <p className="muted">Tap one to start a chat with it.</p>
              <div className="tpls">{TEMPLATES.map(([name, sub, c]) => (
                <button key={name} className="tpl" onClick={() => useTemplate(name)}>
                  <span className="tpl-dot" style={{ background: c }} /><b>{name}</b><small>{sub}</small>
                </button>
              ))}</div>
            </div>
          )}

          {screen === 'me' && (
            <div className="pad">
              <h2>Your library</h2>
              <p className="muted">{images.length} images · {Math.floor(msgs.length / 2)} chats</p>
              <div className="gallery">{images.map((im) => <div key={im.id} className="thumb"><Art colors={STYLES[im.style][1]} seed={im.id % 7} /></div>)}</div>
            </div>
          )}
        </div>
        <nav className="tabbar">{SCREENS.map(([k, l]) => <button key={k} className={screen === k ? 'on' : ''} onClick={() => setScreen(k)}><Icon d={ICONS[k]} /><span>{l}</span></button>)}</nav>
      </section>
    </div>
  )
}
