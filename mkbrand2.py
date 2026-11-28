"""Build src/brand-v2.html from src/brand.html: a results-first page (posts and purchases), no row per creator.
Answers Tony's Nov 27 note: simpler, less about the creators. Run before build.py."""
import pathlib
p = pathlib.Path(__file__).parent / 'src'
s = (p / 'brand.html').read_text(encoding='utf-8')
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)

rep('<title>Buy, Try, Share · Phyla · Benable</title>', '<title>Buy, Try, Share · Phyla · results view</title>')
rep('<a href="brand-v2.html">Simpler version</a><a href="index.html">Study</a><a href="creator.html">Creator app</a></div>', '<a href="brand.html">Version with creator table</a></div>')

css = r'''
/* ================= v2: results first, no row per creator ================= */
.nf .r2-sum { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border: 1px solid #e3e3e3; border-radius: 12px; background: #fff; }
.nf .r2-sum > div { padding: 18px 24px; display: grid; gap: 2px; min-width: 0; }
.nf .r2-sum > div + div { border-left: 1px solid #eeeeee; }
.nf .r2-sum b { font-size: 28px; line-height: 34px; font-weight: 600; color: #1a1a1a; font-variant-numeric: tabular-nums; }
.nf .r2-sum span { font-size: 14px; line-height: 20px; color: #717171; }
.nf .r2-sec { display: grid; gap: 12px; }
.nf .r2-h { display: flex; align-items: baseline; gap: 10px; }
.nf .r2-h h2 { margin: 0; font-size: 16px; line-height: 22px; font-weight: 600; color: #1a1a1a; }
.nf .r2-h span { font-size: 13px; line-height: 18px; color: #717171; }
.nf .r2-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px; }
.nf .r2-card { border: 1px solid #e3e3e3; border-radius: 12px; background: #fff; padding: 8px 8px 12px; display: grid; gap: 10px; min-width: 0; }
.nf .r2-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.nf .r2-post { position: relative; display: block; aspect-ratio: 9 / 16; border-radius: 8px; overflow: hidden; background: #eee; }
.nf .r2-post img { width: 100%; height: 100%; object-fit: cover; display: block; }
.nf .r2-post::after { content: ""; position: absolute; inset: 0; background: linear-gradient(transparent 62%, rgba(0,0,0,.5)); }
.nf .r2-post em { position: absolute; left: 8px; bottom: 7px; z-index: 1; font-style: normal; font-size: 11px; line-height: 14px; font-weight: 600; color: #fff; }
.nf a.r2-post:hover { outline: 2px solid #7a5cfa; outline-offset: 2px; }
.nf .r2-post.is-static { cursor: default; }
.nf .r2-due { grid-column: 1 / -1; min-height: 76px; border: 1px dashed #d9d9d9; border-radius: 8px; display: grid; place-content: center; justify-items: center; gap: 2px; font-size: 12px; color: #8a8a8a; background: #fafafa; }
.nf .r2-due b { font-size: 14px; font-weight: 600; color: #1a1a1a; }
.nf .r2-meta { display: grid; gap: 2px; padding: 0 4px; min-width: 0; }
.nf .r2-meta b { font-size: 14px; line-height: 20px; font-weight: 600; color: #1a1a1a; }
.nf .r2-meta span { font-size: 12px; line-height: 16px; color: #717171; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.nf .r2-none { border: 1px dashed #d9d9d9; border-radius: 12px; padding: 28px 20px; text-align: center; font-size: 14px; color: #717171; background: #fff; }
'''
assert s.count('</style>') >= 1
i = s.rindex('</style>'); s = s[:i] + css + s[i:]

rep("<div class=\"bts-pane\"><div class=\"bts-body\">${stats()}${table()}</div></div>", "<div class=\"bts-pane\"><div class=\"bts-body\">${results()}</div></div>")
rep('function render() {', r"""/* v2: top cards as in v1, then one card per purchase: reel, story, date and place bought. No table. */
function results() {
  if (S.empty) return stats() + zero();
  const R = rowsNow(), got = R.filter(r => r.has), live = got.filter(r => r.st === 'posted'), wait = got.filter(r => r.st !== 'posted');
  const where = (r) => r.store === 'target.com' ? 'target.com' : r.city;
  const card = (r) => `<div class="r2-card"><div class="r2-pair">${r.st === 'posted'
      ? `<a class="r2-post" href="https://www.instagram.com/" target="_blank" rel="noopener" data-live="${r.i}" aria-label="Open the reel by @${r.handle} on Instagram" title="Opens the reel on Instagram"><img src="${r.poster}" alt=""><em>Reel</em></a><span class="r2-post is-static" aria-label="Story by @${r.handle}"><img src="${r.av}" alt=""><em>Story</em></span>`
      : `<span class="r2-due">Posting by<b>${dec(r.bought + 10)}</b></span>`}</div>
      <div class="r2-meta"><b>Bought ${dec(r.bought)}</b><span>${where(r)} · @${r.handle}</span></div></div>`;
  return `${stats()}
    <section class="r2-sec"><div class="r2-h"><h2>Posts</h2><span>${live.length ? 'A reel and a story each. Click a reel to open it on Instagram.' : ''}</span></div>
      ${live.length ? `<div class="r2-grid">${live.map(card).join('')}</div>` : '<div class="r2-none">No posts yet. They show up here as creators post.</div>'}
    </section>
    ${wait.length ? `<section class="r2-sec"><div class="r2-h"><h2>Bought, posting soon</h2></div><div class="r2-grid">${wait.map(card).join('')}</div></section>` : ''}
    <p class="bts-foot">Dates and places come from each receipt. Want a change to the brief? <a data-act="more">Email Katie</a>.</p>`;
}

function render() {""")
(p / 'brand-v2.html').write_text(s, encoding='utf-8')
print('src/brand-v2.html', len(s))
