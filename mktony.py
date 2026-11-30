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
# no emoji, no confetti
s = s.replace('<span class="emo" aria-hidden="true">🎉</span>', '<i class="sdot ok" aria-hidden="true"></i>').replace('<span class="emo" aria-hidden="true">✈️</span>', '<i class="sdot fl" aria-hidden="true"></i>')
assert '🎉' not in s and '✈️' not in s
rep('(c.done ? CONFETTI : "")', '""')
rep('if (!el || reduceMotion()) return;', 'return; /* no confetti in the portal */')
# portal wording
rep('<span class="pill live"><span class="dot"></span>Live</span>', '<span class="pill live"><span class="dot"></span>Active</span>')
rep('"View brief</button>', '"See brief</button>')
# completed cards: the bought date leads, reel and story both shown (Julia, Nov 28)
rep("""'<span class="vp-check"><span class="ck">' + ic("check") + "</span>Verified purchase and post</span>" +""",
    """'<span class="vp-check"><span class="ck">' + ic("check") + "</span>Bought " + dateOf(x.buyDay) + "</span>" +""")
rep("""(nP() > 1 ? esc(productOf(x).name) + " · " : "") + "Bought " + dateOf(x.buyDay) + " · Posted " + dateOf(x.postDay) + "</span></span>" +""",
    """(nP() > 1 ? esc(productOf(x).name) + " · " : "") + "Posted " + dateOf(x.postDay) + " · Receipt verified</span></span>" +""")
rep("""'<span class="vp-post">' + thumb(x, "reel") + "</span>" +""",
    """'<span class="vp-posts"><span class="vp-post">' + thumb(x, "reel") + "</span>" + (x.platform === "tiktok" ? "" : '<span class="vp-post">' + thumb(x, "story") + "</span>") + "</span>" +""")

# no "Queued up" row of creator faces (Julia, Nov 30)
rep("""h += '<div class="card"><div class="queue-head">""", """h += '<div class="card" hidden><div class="queue-head">""")
rep('data-action="see-queue">See who’s queued up</button>', 'data-action="see-queue">See the campaign</button>')

css = r'''
/* ================= cleaned to the Brand Portal look ================= */
.card, .done-hero { border-radius: 12px; box-shadow: none; }
.done-hero, .done-hero.lit { background: #fff; border-color: var(--line); padding: 24px; }
.sdot { width: 8px; height: 8px; border-radius: 999px; display: inline-block; flex: none; } .sdot.ok { background: #34A86B; } .sdot.fl { background: var(--brand); }
.done-top, .done-hero .done-top, .done-hero:not(.lit) .done-top, .flight-top, .strip-label { font-size: 13px; font-weight: 500; color: var(--muted); gap: 8px; }
.done-big, .done-hero:not(.lit) .done-big { font-size: 44px; font-weight: 600; letter-spacing: -.02em; line-height: 1.1; color: var(--ink); }
.done-hero:not(.lit) .done-big { color: #C4C7CE; }
.done-label { font-size: 16px; font-weight: 500; color: var(--ink-2); letter-spacing: 0; }
.done-sub { color: var(--muted); }
.flight-num { font-size: 44px; font-weight: 600; letter-spacing: -.02em; line-height: 1.1; }
.strip { background: #fff; border-color: var(--line); border-radius: 12px; }
.strip-num, .strip-stat.done .strip-num { font-size: 28px; font-weight: 600; color: var(--ink); }
.strip-stat.done.zero .strip-num { color: #C4C7CE; }
.stage-num, .mini-stat b, .choice b { font-weight: 600; }
.fan-item { box-shadow: 0 4px 12px rgba(0,0,0,.10); }
.btn { border-radius: 10px; border-color: var(--line); } .btn.lg { border-radius: 10px; padding: 11px 20px; font-size: 14px; }
.brief-btn { border-color: var(--line); color: var(--ink); font-weight: 500; } .brief-btn:hover { background: #F7F7F8; }
.id-hero, .id-product { width: 120px; height: 120px; } .id-product { border-radius: 16px; }
.id-retailer { width: 40px; height: 40px; border-radius: 12px; right: -10px; bottom: -10px; } .id-retailer img { width: 24px; height: 24px; }
.vps { grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); }
.vp { border-radius: 12px; align-items: center; }
.vp-check { color: var(--ink); } .vp-check .ck { width: 18px; height: 18px; }
.vp-posts { display: flex; gap: 6px; flex: none; }
.modal { border-radius: 16px; } .choice, .paybox, .camp { border-radius: 12px; }
.sim a { color: var(--sim-muted); font-size: 12.5px; font-weight: 600; border-radius: 999px; padding: 6px 11px; white-space: nowrap; text-decoration: none; }
.sim a:hover { color: #fff; background: rgba(255,255,255,.16); }
'''
i = s.rindex('</style>'); s = s[:i] + css + s[i:]
(p / 'brand-tony.html').write_text(s, encoding='utf-8')
print('src/brand-tony.html', len(s))
