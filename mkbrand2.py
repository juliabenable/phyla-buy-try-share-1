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
.nf .r2-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(128px, 1fr)); gap: 12px; }
.nf .r2-post { position: relative; display: block; aspect-ratio: 9 / 16; border-radius: 12px; overflow: hidden; background: #eee; }
.nf .r2-post img { width: 100%; height: 100%; object-fit: cover; display: block; }
.nf .r2-post::after { content: ""; position: absolute; inset: 0; background: linear-gradient(transparent 60%, rgba(0,0,0,.55)); }
.nf .r2-post em { position: absolute; left: 10px; right: 10px; bottom: 9px; z-index: 1; font-style: normal; font-size: 12px; line-height: 16px; font-weight: 500; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.nf .r2-post:hover { outline: 2px solid #7a5cfa; outline-offset: 2px; }
.nf .r2-none { border: 1px dashed #d9d9d9; border-radius: 12px; padding: 28px 20px; text-align: center; font-size: 14px; color: #717171; background: #fff; }
.nf .r2-where { border: 1px solid #e3e3e3; border-radius: 12px; background: #fff; padding: 16px 20px; display: grid; gap: 12px; }
.nf .r2-split { display: flex; flex-wrap: wrap; gap: 24px; font-size: 14px; color: #717171; }
.nf .r2-split b { color: #1a1a1a; font-weight: 600; margin-right: 4px; }
.nf .r2-chips { display: flex; flex-wrap: wrap; gap: 8px; }
.nf .r2-chips span { font-size: 13px; line-height: 18px; color: #1a1a1a; background: #f6f6f7; border-radius: 999px; padding: 5px 12px; }
.nf .r2-chips span i { font-style: normal; color: #717171; margin-left: 6px; }
'''
assert s.count('</style>') >= 1
i = s.rindex('</style>'); s = s[:i] + css + s[i:]

rep("<div class=\"bts-pane\"><div class=\"bts-body\">${stats()}${table()}</div></div>", "<div class=\"bts-pane\"><div class=\"bts-body\">${results()}</div></div>")
rep('function render() {', r'''/* v2: what the brand gets (posts, purchases), with creators only as a handle on each post */
function results() {
  if (S.empty) return zero();
  const R = rowsNow(), got = R.filter(r => r.has), live = R.filter(r => r.st === 'posted');
  const online = got.filter(r => r.store === 'target.com').length, inStore = got.length - online;
  const cities = {}; got.filter(r => r.store !== 'target.com').forEach(r => { cities[r.city] = (cities[r.city] || 0) + 1; });
  const waiting = got.length - live.length;
  return `<section class="r2-sum" aria-label="Results so far">
      <div><b>${live.length}</b><span>Posts live</span></div><div><b>${got.length}</b><span>Bought at Target</span></div><div><b>${R.length}</b><span>Creators in</span></div>
    </section>
    <section class="r2-sec"><div class="r2-h"><h2>Posts</h2><span>${live.length ? 'Each one is a reel plus a story. Click to open the reel on Instagram.' : ''}</span></div>
      ${live.length ? `<div class="r2-grid">${live.map(r => `<a class="r2-post" href="https://www.instagram.com/" target="_blank" rel="noopener" data-live="${r.i}" aria-label="Open the reel by @${r.handle} on Instagram"><img src="${r.poster}" alt=""><em>@${r.handle}</em></a>`).join('')}</div>` : '<div class="r2-none">No posts yet. They show up here as creators post.</div>'}
      ${waiting ? `<p class="bts-foot">${waiting} more ${waiting === 1 ? 'creator has' : 'creators have'} bought and will post within 10 days of buying.</p>` : ''}
    </section>
    ${got.length ? `<section class="r2-sec"><div class="r2-h"><h2>Where they bought</h2></div>
      <div class="r2-where"><div class="r2-split"><span><b>${inStore}</b>in a Target store</span><span><b>${online}</b>on target.com</span></div>
        ${inStore ? `<div class="r2-chips">${Object.entries(cities).sort((a, b) => b[1] - a[1]).map(([c, n]) => `<span>${c}<i>${n}</i></span>`).join('')}</div>` : ''}</div>
    </section>` : ''}
    <p class="bts-foot">Want more creators or a change to the brief? <a data-act="more">Email Katie</a>.</p>`;
}

function render() {''')
(p / 'brand-v2.html').write_text(s, encoding='utf-8')
print('src/brand-v2.html', len(s))
