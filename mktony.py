"""Tony's Buy, Try, Share page (his Claude artifact, Nov 27), copied into this prototype.
src/tony-source.html is his file, untouched. This writes:
  src/brand-tony-original.html  his page as is, with image paths made local
  src/brand-tony.html           the same page cleaned to the Brand Portal look and Julia's decisions
Run before build.py."""
import pathlib
p = pathlib.Path(__file__).parent / 'src'
s = (p / 'tony-source.html').read_text(encoding='utf-8')
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

# ---- make it run outside claude.ai: local images, no artifact database ----
rep('const IMG = { target: "assets/target-logo.png", mark: "assets/target-mark.png", product: "assets/phyla-serum.png", productTall: "assets/phyla-serum-tall.png" };',
    'const IMG = { target: "assets/t-target-logo.png", mark: "assets/t-target-mark.png", product: "assets/t-phyla-serum.png", productTall: "assets/t-phyla-serum-tall.png" };')
rep('const photoSrc = (c) => "assets/creator-" + ((c.i % 5) + 1) + ".jpg";',
    'const PHOTOS = ["assets/t-creator-1.jpg", "assets/t-creator-2.jpg", "assets/t-creator-3.jpg", "assets/t-creator-4.jpg", "assets/t-creator-5.jpg"];\n  const photoSrc = (c) => PHOTOS[c.i % 5];')
rep('<title>Buy, Try, Share (Copy)</title>', '<title>Buy, Try, Share · Tony\'s version</title>')
(p / 'brand-tony-original.html').write_text(s, encoding='utf-8')
print('src/brand-tony-original.html', len(s))

# =====================================================================
# Cleaned version: Brand Portal look, Julia's decisions, no review scaffolding
# =====================================================================
rep("<title>Buy, Try, Share · Tony's version</title>", "<title>Buy, Try, Share · Tony's version, cleaned</title>")
# real logo
rep('<div class="logo"><span class="logo-mark">b</span>Benable</div>', '<div class="logo"><img src="assets/t-benable-logo.svg" alt="Benable" style="height:28px"></div>')
# review layer out: numbered pins, Questions for Tony, the artifact database
rep('const pin = (qid) => { if (isAnswered(qid)) return "";', 'const pin = (qid) => { return "";')
rep("""'<span class="sep"></span><button data-action="pins">' + (S.showPins ? "Hide pins" : "Show pins") + '</button><button class="qbtn" data-action="q">Questions for Tony <span class="tnum" style="opacity:.6">' + answeredCount() + "/" + QS.length + "</span></button>";""",
    """'<span class="sep"></span><a href="brand-tony-original.html">Tony\\'s original</a><a href="brand-v2.html">Julia\\'s version</a>';""")
rep('  render();\n  initDb();', '  render();')
# emoji kept, plain and label-sized, no circle (tinted circles REJECTED by Julia, Nov 30); no confetti
s = s.replace('<span class="emo" aria-hidden="true">🎉</span>', '<span class="emo eb ok" aria-hidden="true">🎉</span>').replace('<span class="emo" aria-hidden="true">✈️</span>', '<span class="emo eb fl" aria-hidden="true">✈️</span>')
assert s.count('emo eb ok') >= 2 and s.count('emo eb fl') == 2
rep('(c.done ? CONFETTI : "")', '""')
rep('if (!el || reduceMotion()) return;', 'return; /* no confetti in the portal */')
# portal wording
rep('<span class="pill live"><span class="dot"></span>Live</span>', '<span class="pill live"><span class="dot"></span>Active</span>')
rep('"View brief</button>', '"See brief</button>')
# completed cards: reel and story both shown (Julia, Nov 28); Tony's "Verified purchase and post" line kept
rep("""'<span class="vp-post">' + thumb(x, "reel") + "</span>" +""",
    """'<span class="vp-posts"><span class="vp-post">' + thumb(x, "reel") + "</span>" + (x.platform === "tiktok" ? "" : '<span class="vp-post">' + thumb(x, "story") + "</span>") + "</span>" +""")

# "Queued up" row of creator faces: removed Nov 30, then brought back the same day (Julia kept refining it)

# Done / In flight: no box. The numbers sit in the header next to the product picture, under the description (Julia, Nov 30)
rep("""and get paid back.</p></div></div>" + stripHtml(c);""", """and get paid back.</p>" + stripHtml(c) + "</div></div>";""")

# header actions together, top right: See brief (secondary) + Add creators (primary). The stats row carries no button. (Julia, Nov 30)
rep("""<button class="btn brief-btn" data-action="brief">""", """<div class="head-actions"><button class="btn brief-btn" data-action="brief">""")
rep('"See brief</button></div>"', '"See brief</button>" + \'<button class="btn primary" data-action="open-add">\' + ic("plus") + "Add creators</button></div></div>"')
rep("""'<div class="strip-cta"><button class="btn primary lg" data-action="open-add">' + ic("plus") + "Add creators</button></div>" +""", "")

# creator pop-up: the story gets its own "View on Instagram" link, like the reel (Julia, Nov 30)
rep('tile("story", "Instagram story", "A screenshot, since stories disappear after 24 hours", false)', 'tile("story", "Instagram story", "A screenshot, since stories disappear after 24 hours", true)')

css = r'''
/* ================= cleaned to the Brand Portal look ================= */
.card, .done-hero { border-radius: 12px; box-shadow: none; }
.done-hero, .done-hero.lit { background: #fff; border-color: var(--line); padding: 24px; }
/* pop-up: both View on Instagram buttons sit on the same line, whatever the caption length */
.pp-tile .pp-link { margin-top: auto; }
/* emoji: plain, no circle, sized like the label text and sitting just before it */
.eb { font-size: 15px; line-height: 1; flex: none; }
.done-top, .done-hero .done-top, .done-hero:not(.lit) .done-top, .flight-top, .strip-label { font-size: 13px; font-weight: 500; color: var(--muted); gap: 8px; }
.done-big, .done-hero:not(.lit) .done-big { font-size: 44px; font-weight: 600; letter-spacing: -.02em; line-height: 1.1; color: var(--ink); }
.done-hero:not(.lit) .done-big { color: #C4C7CE; }
.done-label { font-size: 16px; font-weight: 500; color: var(--ink-2); letter-spacing: 0; }
.done-sub { color: var(--muted); }
.flight-num { font-size: 44px; font-weight: 600; letter-spacing: -.02em; line-height: 1.1; }
.strip { background: none; border: 0; border-radius: 0; padding: 0; margin-top: 20px; gap: 28px; }
.strip-div { background: var(--line-soft); }
.head-id > div:last-child { flex: 1; }
/* header lines up with the content below: same 1136px column, so See brief and Add creators end where the cards end */
.head-top, .head-id, .head-row { max-width: 1136px; }
.strip { align-items: center; row-gap: 16px; }
/* creator pop-up: small ticks sit centered under the big tick, text lines up with the heading */
.vp-list { padding-left: 7px; } .vp-list li { gap: 19px; }
@media (max-width: 520px) { .vp-list { padding-left: 7px; } }
.strip-num, .strip-stat.done .strip-num { font-size: 28px; font-weight: 600; color: var(--ink); }
.strip-stat.done.zero .strip-num { color: #C4C7CE; }
.stage-num, .mini-stat b, .choice b { font-weight: 600; }
.fan-item { box-shadow: 0 4px 12px rgba(0,0,0,.10); }
.btn { border-radius: 10px; border-color: var(--line); } .btn.lg { border-radius: 10px; padding: 11px 20px; font-size: 14px; }
.brief-btn { border-color: var(--line); color: var(--ink); font-weight: 500; } .brief-btn:hover { background: #F7F7F8; }
.vps { grid-template-columns: repeat(auto-fill, minmax(400px, 1fr)); }
.vp-check { white-space: nowrap; }
@media (max-width: 520px) { .vps { grid-template-columns: minmax(0, 1fr); } .vp-check { white-space: normal; } }
.vp { border-radius: 12px; align-items: center; }
.vp-posts { display: flex; gap: 6px; flex: none; }
.modal { border-radius: 16px; } .choice, .paybox, .camp { border-radius: 12px; }
/* creator faces: the check was drawn at 13px inside an 11px badge, so it sat low and right. Size it to the badge and center it. */
.batches { gap: 32px; }
.spot { width: 36px; height: 36px; }
.spot .ok { right: -3px; bottom: -3px; width: 16px; height: 16px; border: 2px solid #fff; box-sizing: border-box; display: grid; place-items: center; line-height: 0; }
.spot.done .ok .ico, .spot .ok .ico { width: 8px; height: 8px; stroke-width: 3.4; display: block; }
.spot .dotb { right: -2px; bottom: -2px; width: 12px; height: 12px; box-sizing: border-box; }
/* story thumbnails: drop the imitation Instagram progress bar, which reads as a stray grey line at this size */
.thumb .story-bar { display: none; }
.thumb.story .tag { top: 8px; } .vp-post .thumb.story .tag { top: 6px; }
.sim a { color: var(--sim-muted); font-size: 12.5px; font-weight: 600; border-radius: 999px; padding: 6px 11px; white-space: nowrap; text-decoration: none; }
.sim a:hover { color: #fff; background: rgba(255,255,255,.16); }
'''
i = s.rindex('</style>'); s = s[:i] + css + s[i:]
(p / 'brand-tony.html').write_text(s, encoding='utf-8')
print('src/brand-tony.html', len(s))
