// Every reply and image in MagicAI is prepared in advance. No model runs in this concept.
export const art = (n) => `/art/${n}.webp`

export const PROMPTS = [
  { id: 'names', label: 'Give me three names for a minimal coffee brand.', short: 'Name a coffee brand', icon: 'Coffee' },
  { id: 'concept', label: 'Brainstorm a concept.', short: 'Brainstorm a concept.', icon: 'Lightbulb' },
  { id: 'sharper', label: 'Make my writing sharper.', short: 'Make my writing sharper.', icon: 'PenLine' },
  { id: 'plan', label: 'Plan a creative project.', short: 'Plan a creative project.', icon: 'CalendarRange' },
]

export const REPLIES = {
  names: {
    intro: 'Three directions to explore:',
    items: [['Still', 'Quiet rituals and a slower morning.'], ['First Light', 'Fresh energy with a warm, optimistic tone.'], ['Grounded', 'Honest, approachable and rooted in craft.']],
    outro: 'Still is the strongest fit for a minimal identity.',
    alt: { intro: 'Another set, a little warmer:', items: [['Kiln', 'Small-batch, hand-made, unhurried.'], ['Common Cup', 'Neighbourly and easy to say.'], ['Ninth Hour', 'For the late-afternoon reset.']], outro: 'Kiln pairs well with a ceramic-inspired identity.' },
  },
  concept: {
    intro: 'A concept to start from: “Rooftop Atlas”.',
    items: [['The idea', 'A zine mapping the hidden rooftops of one city, one issue per neighbourhood.'], ['The format', 'Risograph print, fold-out map, 24 pages.'], ['The hook', 'Readers submit a rooftop; the best one becomes the next cover.']],
    outro: 'Want me to turn this into a one-page brief?',
  },
  sharper: {
    intro: 'Here is a sharper version of a typical sentence:',
    items: [['Before', '“We are a company that is passionate about helping people be more creative.”'], ['After', '“We help people make the thing they keep putting off.”'], ['Why it works', 'Shorter, concrete, and it names the real problem.']],
    outro: 'Paste your own line and I can show the same approach. (In this demo, replies are prepared.)',
  },
  plan: {
    intro: 'A four-week plan for a small creative project:',
    items: [['Week 1', 'Define the idea in one sentence and collect 20 references.'], ['Week 2', 'Make three rough directions; pick one.'], ['Week 3', 'Build the real thing, imperfectly.'], ['Week 4', 'Polish, share with two people, publish.']],
    outro: 'Keep each week to one clear decision.',
  },
  brief: {
    intro: 'Creative brief: Rooftop Atlas.',
    items: [['Goal', 'Launch a first issue that people want to collect.'], ['Tone', 'Curious, local, a little playful.'], ['Audience', 'Walkers, photographers and people new to the city.'], ['First step', 'Shortlist five rooftops and photograph them at golden hour.']],
    outro: 'Saved drafts stay in your Library.',
  },
}

export const STYLES = [
  { id: 'glass', name: 'Glass', thumb: 'flower-glass' },
  { id: 'chrome', name: 'Chrome', thumb: 'flower-chrome' },
  { id: 'soft', name: 'Soft form', thumb: 'flower-soft' },
  { id: 'editorial', name: 'Editorial', thumb: 'flower-editorial' },
]
export const EXAMPLE_PROMPT = 'A sculptural glass flower with folded chrome petals.'
export const RATIOS = [['1:1', 1], ['4:5', 0.8], ['16:9', 16 / 9]]

export const TEMPLATE_CATS = ['All', 'Writing', 'Ideas', 'Planning', 'Visual']
export const TEMPLATES = [
  { id: 'names', title: 'Brand name ideas', cat: 'Ideas', art: 's-pebble', reply: 'names' },
  { id: 'caption', title: 'Social caption', cat: 'Writing', art: 's-ribbon', reply: 'sharper' },
  { id: 'rewrite', title: 'Rewrite clearly', cat: 'Writing', art: 's-transition', reply: 'sharper' },
  { id: 'outline', title: 'Project outline', cat: 'Planning', art: 's-ceramic', reply: 'plan' },
  { id: 'mood', title: 'Moodboard prompt', cat: 'Visual', art: 's-knot', reply: 'create' },
  { id: 'campaign', title: 'Campaign concept', cat: 'Ideas', art: 's-chrome', reply: 'concept' },
]

export const LIBRARY_SEED = [
  { id: 'ex1', kind: 'image', title: 'Glass flower', meta: 'Image · Chrome', img: 'flower-chrome', example: true, at: 3 },
  { id: 'ex2', kind: 'text', title: 'Coffee brand names', meta: 'Text · Brainstorm', body: 'Still · First Light · Grounded', example: true, at: 2 },
  { id: 'ex3', kind: 'text', title: 'Creative brief', meta: 'Text · Template', body: 'Rooftop Atlas — a zine mapping hidden rooftops, one neighbourhood per issue.', example: true, at: 1 },
]
