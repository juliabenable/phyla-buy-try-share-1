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
# emoji kept, plain and label-sized, no circle (tinted circles REJECTED by Julia, Nov 30); confetti kept, both the static shapes on the Done card and the burst (Julia, Nov 30)
s = s.replace('<span class="emo" aria-hidden="true">🎉</span>', '<span class="emo eb ok" aria-hidden="true">🎉</span>').replace('<span class="emo" aria-hidden="true">✈️</span>', '<span class="emo eb fl" aria-hidden="true">✈️</span>')
assert s.count('emo eb ok') >= 2 and s.count('emo eb fl') == 2
# portal wording
rep('<span class="pill live"><span class="dot"></span>Live</span>', '<span class="pill live"><span class="dot"></span>Active</span>')
rep('"View brief</button>', '"See brief</button>')
# completed cards: reel and story both shown (Julia, Nov 28); Tony's "Verified purchase and post" line kept
rep("""'<span class="vp-post">' + thumb(x, "reel") + "</span>" +""",
    """'<span class="vp-posts"><span class="vp-post">' + thumb(x, "reel") + "</span>" + (x.platform === "tiktok" ? "" : '<span class="vp-post">' + thumb(x, "story") + "</span>") + "</span>" +""")

# "Queued up" row of creator faces: removed Nov 30, then brought back the same day (Julia kept refining it)

# Done / In flight: no box. The numbers sit in the header next to the product picture, under the description (Julia, Nov 30)
# numbers bar stays where Tony had it: its own box under the product and description

# See brief alone at the top right of the screen; Add creators sits at the right end of the numbers row, normal button size (Julia, Nov 30)
rep("""<button class="btn brief-btn" data-action="brief">""", """<div class="head-actions"><button class="btn brief-btn" data-action="brief">""")
rep('"See brief</button></div>"', '"See brief</button></div></div>"')
rep('''<div class="strip-cta"><button class="btn primary lg" data-action="open-add">''', '''<div class="strip-cta"><button class="btn primary" data-action="open-add">''')

# status pill when every creator is done reads Completed (Julia, Nov 30)
rep('<span class="pill done">Nothing in flight</span>', '<span class="pill done">Completed</span>')
# "queued up" pop-up: open spots, not creator photos; nobody has been invited yet, so it matches the Queued up row on the page (Julia, Nov 30)
rep("""'<span class="spot shop new" style="animation-delay:' + Math.min(k * 22, 1400) + 'ms">' + photoImg(x) + "</span>").join("");""", """'<span class="spot vacant new" style="animation-delay:' + Math.min(k * 22, 1400) + 'ms">' + PERSON + "</span>").join("");""")
# story caption says when it was posted, like the reel (Julia, Nov 30)
rep('tile("story", "Instagram story", "A screenshot, since stories disappear after 24 hours", false)', 'tile("story", "Instagram story", "Posted " + dateOf(x.postDay), false)')
# the old bag icon read as a trash can; a proper shopping bag with a flat top and a handle (Julia, Nov 30)
rep("""bag: '<path d="M6 7h12l-1 13H7L6 7Z"/><path d="M9 7a3 3 0 0 1 6 0"/>',""", """bag: '<path d="M6 2.5 3.5 6v13.5a2 2 0 0 0 2 2h13a2 2 0 0 0 2-2V6L18 2.5H6Z"/><path d="M3.5 6h17"/><path d="M15.5 10a3.5 3.5 0 0 1-7 0"/>',""")
# same shopping bag wherever the old path is written out by hand (the sidebar)
s = s.replace('<path d="M6 7h12l-1 13H7L6 7Z"/><path d="M9 7a3 3 0 0 1 6 0"/>', '<path d="M6 2.5 3.5 6v13.5a2 2 0 0 0 2 2h13a2 2 0 0 0 2-2V6L18 2.5H6Z"/><path d="M3.5 6h17"/><path d="M15.5 10a3.5 3.5 0 0 1-7 0"/>')
assert '<path d="M6 7h12l-1 13H7L6 7Z"/><path d="M9 7a3 3 0 0 1 6 0"/>' not in s
# creator pop-up: the story has no Instagram link; stories are gone after 24 hours, so the screenshot is the record (Julia, Nov 30)

# buttons move from the back-link row to the title row, right-aligned with the campaign name, like the portal header (Julia, Nov 30)
# the brief is a PDF (Julia, Nov 30): a file row with Download, and the page shown as a PDF preview
rep(r'''<div class="brief-doc"><div class="small muted" style="display:flex;gap:8px;align-items:center">''', r'''<div class="pdf-view"><div class="pdf-page"><div class="pdf-brand">''')
rep(r'''<li>Make medical claims, like saying it cures or treats acne.</li></ul></div></div>' +''', r'''<li>Make medical claims, like saying it cures or treats acne.</li></ul></div></div></div>' +''')
rep(r'''<p class="small muted" style="margin:4px 0 0">The same brief every creator gets</p>''', r'''<p class="small muted" style="margin:4px 0 0">What creators follow to buy, film and post</p>''')
# no icon on Request changes
rep(r'''data-action="request">' + ic("chat") + "Request changes</button>''', r'''data-action="request">' + "Request changes</button>''')
# request / new campaign pop-ups: one action. The email with a purple Copy email button; the X closes it, no "Got it"
rep(r'''<button class="btn" data-action="copy" data-text="collabs@benable.com">Copy</button>' + pin("q14") + "</div>" +''', r'''<button class="btn primary" data-action="copy" data-text="collabs@benable.com">Copy email</button></div>' +''', 2)
rep(r'''<div style="display:flex;justify-content:flex-end"><button class="btn primary" data-action="close">Got it</button></div></div>''', r'''</div>''', 2)

# brief changes and new campaigns go to Katie (Julia, Nov 30)
assert s.count('collabs@benable.com') >= 4
s = s.replace('collabs@benable.com', 'katie.scalzo@benable.com')

# green checks: every tick was centered by its box but looked low and left, because the elbow of the tick sits left of center.
# Redrawn slightly smaller and nudged up and right so it reads as centered in its circle (Julia, Nov 30)
rep("""check: '<path d="m5 12 5 5 9-10"/>',""", """check: '<path d="M6.8 12.2l3.700 3.700 7.300-8"/>',""")

css = r'''
/* ================= cleaned to the Brand Portal look ================= */
.card, .done-hero { border-radius: 12px; box-shadow: none; }
.done-hero { background: #fff; border-color: var(--line); padding: 24px; } .done-hero.lit { background: #E9F7EF; border-color: #CBEAD8; }   /* green once there is something done, as Tony had it (Julia, Nov 30) */
/* pop-up: both View on Instagram buttons sit on the same line, whatever the caption length */
.pp-tile .pp-link { margin-top: auto; }
/* campaign header numbers: no emoji and no Done / In flight headers, just the number and its words (Julia, Nov 30) */
.strip-label { display: none; }
.strip { gap: 32px; }
.title-row { row-gap: 12px; } .title-row .head-actions { margin-left: auto; flex-wrap: nowrap; }
.head-actions .btn { padding: 8px 16px; }
/* View receipt: a quiet underlined link; the pop-up focuses it on open, so no focus box here */
.vp-list .link { font-weight: 500; text-decoration: underline; text-underline-offset: 3px; text-decoration-color: rgba(108,71,255,.35); margin-left: 4px; } .vp-list .link:hover { text-decoration-color: currentColor; } .vp-list .link:focus-visible { outline: none; text-decoration-color: currentColor; }
/* How it works row: quiet grey hover, title stays black, no purple box after a click */
.how-details { overflow: hidden; } .how-details summary, .how-details[open] summary { border-radius: 0; } .how-details summary:hover .h3 { color: var(--ink); } .how-details summary:focus-visible { outline: none; }
/* Add creators sits right after the numbers, not pushed to the far right */
.strip-cta { margin-left: auto; } .strip-cta .btn { padding: 8px 16px; }
/* no purple hovers (Julia, Nov 30): hover = darker grey border, soft shadow or grey fill; only the purple button itself darkens */
.back:hover { color: var(--ink); }
.spot.done[data-action]:hover img, .spot.flight[data-action]:hover img { outline: 2px solid #B9B9B9; outline-offset: 1px; }
/* one hover for every clickable card and row: a faint grey fill, nothing else moves or changes color */
.camp:hover, .new-camp:hover, .vp:hover, .how-details summary:hover { background: #FAFAFB; border-color: var(--line); box-shadow: var(--shadow-card); }
.how-details summary:hover { box-shadow: none; }
.choice:hover, .opt:hover { border-color: #B9B9B9; }
.new-camp:hover .nc-tile { background: var(--brand-tint); } .new-camp:hover .nc-btn { background: #fff; border-color: var(--line); }

.tip:hover, .tip:focus-visible { color: var(--ink); }
.reel:hover .thumb { outline: 2px solid #B9B9B9; outline-offset: 2px; }
/* See brief, more prominent (Julia, Nov 30): purple text and outline, heavier, a little larger; hover stays neutral */
.head-actions .brief-btn { color: var(--brand); border-color: #CFC6FB; font-weight: 600; padding: 10px 18px; } .head-actions .brief-btn:hover { background: #F7F7F8; }
/* top row: See brief and the back link share the same top edge */
.head-top { align-items: flex-start; }
/* small ticks in the verified list: the same green as the big badge above them, and a tick large enough to read */
.vp-list .ck { color: #34A86B; } .vp-list .ck .ico { width: 12px; height: 12px; stroke-width: 3; }
/* number stepper: 32px control instead of 40px */
.num-input { border-radius: 8px; } .num-input button { width: 30px; height: 32px; } .num-input button svg { width: 14px; height: 14px; } .num-input input { width: 44px; height: 32px; font-size: 14px; }
.head-top { margin-bottom: 12px; }
/* brief as a PDF */
.pdf-file { display: flex; align-items: center; gap: 12px; border: 1px solid var(--line); border-radius: 12px; padding: 10px 12px; }
.pdf-ic { width: 36px; height: 44px; border-radius: 6px; background: #FDECEC; color: #C4321C; font-size: 10px; font-weight: 700; letter-spacing: .04em; display: grid; place-items: center; flex: none; }
.pdf-file > div { flex: 1; min-width: 0; display: grid; gap: 2px; } .pdf-file b { font-size: 14px; font-weight: 600; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; } .pdf-file span:not(.pdf-ic) { font-size: 12px; color: var(--muted); }
.pdf-file .btn { padding: 7px 14px; font-size: 13px; }
.pdf-view { background: #EEF0F3; border-radius: 12px; padding: 20px; }
.pdf-page { background: #fff; box-shadow: 0 2px 10px rgba(0,0,0,.08); padding: 28px 28px 32px; display: flex; flex-direction: column; gap: 14px; }
.pdf-page h3 { font-size: 17px; margin: 0; } .pdf-page ul { margin: 0; padding-left: 18px; font-size: 13px; line-height: 20px; color: var(--ink-2); }
.pdf-brand { display: flex; gap: 8px; align-items: center; font-size: 12px; color: var(--muted); }
.copybox { padding: 6px 6px 6px 16px; } .copybox .btn { padding: 8px 16px; }
/* emoji: plain, no circle, sized like the label text and sitting just before it */
.eb { font-size: 20px; line-height: 1; flex: none; }
.done-top, .done-hero .done-top, .done-hero:not(.lit) .done-top, .flight-top, .strip-label { font-size: 15px; font-weight: 500; color: var(--muted); gap: 8px; }
.done-big, .done-hero:not(.lit) .done-big { font-size: 44px; font-weight: 600; letter-spacing: -.02em; line-height: 1.1; color: var(--ink); }
.done-hero:not(.lit) .done-big { color: var(--muted); }
.done-label { font-size: 16px; font-weight: 500; color: var(--ink-2); letter-spacing: 0; }
.done-sub { color: var(--muted); }
.flight-num { font-size: 44px; font-weight: 600; letter-spacing: -.02em; line-height: 1.1; }
/* numbers bar: Tony's box, back under the product (Julia, Nov 30). Same width as the cards below, light grey fill, no border, Add creators at its right end */
.strip { background: var(--page); border: 0; border-radius: 16px; padding: 22px 20px 22px 28px; margin-top: 24px; gap: 28px; max-width: 1136px; }
.strip-div { background: var(--line-soft); }
.head-id > div:last-child { flex: 1; }
/* header lines up with the content below: same 1136px column, so See brief and Add creators end where the cards end */
.head-id, .head-row { max-width: 1136px; }   /* top row runs full width: See brief and Add creators sit at the top right of the screen (Julia, Nov 30) */
.strip { align-items: center; row-gap: 16px; }
/* creator pop-up: small ticks sit centered under the big tick, text lines up with the heading */
.vp-list { padding-left: 7px; } .vp-list li { gap: 19px; }
@media (max-width: 520px) { .vp-list { padding-left: 7px; } }
.strip-num, .strip-stat.done .strip-num { font-size: 28px; font-weight: 600; color: var(--ink); }
.strip-stat.done.zero .strip-num { color: var(--muted); }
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
