"""Creator flow v3: changes from the Nov 30 review with Tony.
Built from src/creator-paypal.html (run mkv2.py, mkpaypal.py first), then build.py.

What Tony asked for (Nov 30 call):
  - Agreement sheet: the headline is the agreement itself ("Your agreement. Tap each one to agree"); product card dropped.
  - "You're in": just You're in + Time to shop + the order link, a big "10 days left", one button: Get reimbursed.
  - Not one long linear flow. A hub with 2 steps: 1 upload your receipt, 2 submit your content and post it.
    Progress is saved; drafts in but not posted shows "Waiting for you to post".
  - "Claim my reimbursement" turns purple when both are done; tapped early it says to complete steps 1 and 2.
  - PayPal / Venmo is asked at the end, on claim ("one last question"), not after the receipt.
"""
import pathlib
p = pathlib.Path(__file__).parent / 'src'
s = (p / 'creator-paypal.html').read_text(encoding='utf-8')

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)

def line(prefix, new):
    """Replace the single line that starts with prefix."""
    global s
    L = s.split('\n'); hits = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(hits) == 1, (len(hits), prefix[:60])
    L[hits[0]] = new; s = '\n'.join(L)

def block(start, end, new):
    """Replace from the line starting with `start` up to (not including) the line starting with `end`."""
    global s
    L = s.split('\n')
    a = [i for i, l in enumerate(L) if l.startswith(start)]; assert len(a) == 1, (len(a), start[:50])
    b = [i for i, l in enumerate(L) if i > a[0] and l.startswith(end)]; assert b, end[:50]
    L[a[0]:b[0]] = new.split('\n'); s = '\n'.join(L)

# ---------- page chrome ----------
rep('<title>Buy, Try, Share · Creator flow v2 with PayPal</title>', '<title>Buy, Try, Share · Creator flow v3</title>')
rep('<p class="sub">Creator flow v2 <b>with a payout method</b> (PayPal or Venmo).<br>', '<p class="sub">Creator flow v3 · after the Nov 30 review with Tony.<br>')
rep('<a href="creator-v3.html">Latest: v3, after Tony →</a>', '')
rep('<a href="creator-v2.html">Without PayPal version →</a>', '<a href="creator-v2.html">v2, reviewed with Tony →</a><a href="creator-paypal.html">v2 with PayPal after receipt →</a>')

css = r'''
/* ================= v3: Nov 30 review with Tony ================= */
.stp { display: none; }                       /* no 4-step bar: the flow is a hub with 2 steps now */
.fh { box-shadow: 0 .5px 0 var(--line); }
.ffoot .due { display: none; }                /* "Upload post by" footer dropped; the deadline lives on You're in and the hub */
.ffoot { padding-top: 14px; }
/* agreement sheet */
.sh-h--row { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; }
.sh-h--row > div { display: grid; gap: 4px; }
.sh-n { font-size: 16px; line-height: 22px; font-weight: 600; color: var(--accent); font-variant-numeric: tabular-nums; }
/* deadline block */
.dl { display: flex; align-items: center; justify-content: space-between; gap: 12px; background: #f7f5fd; box-shadow: inset 0 0 0 .5px #e6e0fa; border-radius: 16px; padding: 14px 12px 14px 16px; }
.dl > div { display: grid; gap: 2px; min-width: 0; }
.dl small { font-size: 12px; line-height: 16px; color: var(--medium); }
.dl i { font-style: normal; flex: none; background: #fff; color: var(--accent); font-size: 13px; line-height: 18px; font-weight: 600; padding: 8px 14px; border-radius: 999px; box-shadow: 0 2px 8px rgba(60,40,140,.08); }
/* You're in, on Amine's layout (Nov 30): product card, bag + where to buy, divider, deadline with a days-left pill */
.shop-row { display: flex; align-items: flex-start; gap: 12px; margin: 16px 0 0; font-size: 16px; line-height: 24px; color: var(--medium); }
.shop-row svg { flex: none; margin-top: 2px; color: var(--soft); }
/* without dividers: one box per question. What and where to buy sit together; the deadline is its own tinted box; 28px between groups, 12px inside */
.shopbox { background: #fcfcfc; box-shadow: inset 0 0 0 .5px var(--line); border-radius: 16px; padding: 8px 8px 14px; }
.shopbox .pc { margin: 0; background: none; box-shadow: none; height: auto; padding: 0; }
.shopbox .shop-row { margin: 12px 0 0; padding: 0 6px; font-size: 15px; line-height: 22px; }
/* big-picture version (Julia, Nov 30): the product shot fills the top of the shop box */
.shopbox.big { padding: 8px 8px 16px; }
.shop-pic { display: block; width: 100%; height: 144px; object-fit: contain; background: #eff0ef; border-radius: 10px; }
.shop-name { display: grid; gap: 2px; padding: 12px 6px 0; } .shop-name b { font-size: 16px; line-height: 22px; font-weight: 600; color: var(--text); } .shop-name em { font-style: normal; font-size: 14px; line-height: 20px; color: var(--medium); } .shop-name strong { font-weight: 600; color: var(--text-2); }
.shopbox.big .shop-row { margin-top: 10px; }
.buy .in-h { padding-top: 0; gap: 4px; margin-bottom: 16px; } .buy .in-h .rdy-ok { width: 40px; height: 40px; } .buy .in-h .rdy-ok svg { width: 24px; height: 24px; } .buy h2.shop-t { margin-bottom: 10px; } .buy .dl { margin-top: 16px !important; }
.buy hr { display: none; }   /* no divider lines on this screen (Julia, Nov 30): spacing separates the blocks */
.buy .in-h { border-bottom: 0; padding-bottom: 8px; margin-bottom: 28px; }
.buy h2.shop-t { margin-bottom: 12px; }
.dl b { font-size: 16px; line-height: 22px; font-weight: 600; color: var(--text); white-space: nowrap; }
.buy .dl { margin-top: 28px; }
.buy-back { margin: 0 0 12px; font-size: 13px; line-height: 18px; color: var(--medium); text-align: center; }
/* hub: 2 steps to get reimbursed */
.hub h2.hub-t { font-size: 22px; line-height: 28px; font-weight: 700; letter-spacing: -.3px; }
.hub .dl { margin: 16px 0 20px; }
.stepc { display: flex; align-items: center; gap: 14px; width: 100%; text-align: left; background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 16px; box-shadow: 0 4px 16px rgba(0,0,0,.04); transition: border-color .12s; }
.stepc + .stepc { margin-top: 12px; }
.stepc:hover { border-color: var(--text); }
.stepc .n { width: 32px; height: 32px; border-radius: 50%; background: #f2f2f2; display: grid; place-items: center; font-size: 14px; font-weight: 600; color: var(--text); flex: none; }
.stepc .n { font-style: normal; }
.stepc.ok .n { background: #18906c; }
.stepc > div { flex: 1; min-width: 0; display: grid; gap: 3px; }
.stepc small { font-size: 12px; line-height: 15px; font-weight: 600; color: var(--medium); }
.stepc b { font-size: 16px; line-height: 20px; font-weight: 600; color: var(--text); }
.stepc span { font-size: 13px; line-height: 18px; color: var(--medium); }
.stepc.ok span { color: #18906c; font-weight: 500; }
.stepc.wait span { color: #8a5a00; font-weight: 500; }
.hub-hint { min-height: 18px; margin: 14px 0 0; font-size: 13px; line-height: 18px; color: #c4321c; text-align: center; }
.cta.off { background: #e4e4e4; color: #fff; }
.cta.off:hover { background: #e4e4e4; }
'''
assert s.count('</style>') == 1
s = s.replace('</style>', css + '</style>')

# ---------- names, order, state ----------
line('const NAMES = ', "const NAMES = [['Campaigns'], ['Opportunity'], ['Your agreement'], ['Store or online'], [\"You're in\", 1], ['Receipt'], ['Upload content'], ['Good to post', 1], ['Time to post'], ['Done', 1], ['Share your link'], ['Where to pay you', 1], ['2 steps to get reimbursed', 1]];")
line('const ORDER = ', 'const ORDER = [0, 1, 2, 3, 4, 12, 5, 6, 7, 8, 11, 9, 10]; /* hub (12) after You\'re in; payout (11) asked on claim, before Done */\nconst RANK = { 0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 12: 5, 5: 6, 6: 7, 7: 8, 8: 9, 11: 10, 9: 11, 10: 12 };')
rep("extra: 0, pay: D.who === 'saved' ? { ...DEMOPAY } : null, pf: null });", "extra: 0, pay: D.who === 'saved' ? { ...DEMOPAY } : null, pf: null, sub: 0, posted: 0, hint: 0 });")

# ---------- agreement sheet: the headline is the agreement, no product card ----------
rep("""`<div class="sh-h"><h2>Before you join</h2><p>A few things to confirm. Tap each one to agree.</p></div>${pcard}${agHead('Your agreement', S.join)}${cks(JOIN, S.join, 'join')}""",
    """`<div class="sh-h sh-h--row"><div><h2>Your agreement</h2><p>Tap each one to agree.</p></div><span class="sh-n">${S.join.filter(Boolean).length}/${S.join.length}</span></div>${cks(JOIN, S.join, 'join')}""")

# ---------- 4 You're in: simpler, big deadline, one button ----------
block('  /* 4 go buy it', '  /* 5 receipt', r'''  /* 4 you're in (Tony, Nov 30): just You're in + Time to shop + the link, a big deadline, Get reimbursed */ () => `${SB}${fhdr(1)}<div class="scroll"><div class="fbody buy"><div class="in-h"><span class="rdy-ok"><svg width="28" height="28" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3.5 8.4 6.6 11.3 12.5 4.9" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span><h2>You're in!</h2><p>Your spot in the Phyla collab is saved.</p></div>
      <h2 class="shop-t">Time to shop</h2><div class="shopbox big"><img class="shop-pic" src="m/product.jpg" alt=""><div class="shop-name"><b>Acne Phage Serum</b><em><strong>$55</strong> · Phyla · Target</em></div>
      <p class="shop-row"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 2.5 3.5 6v13.5a2 2 0 0 0 2 2h13a2 2 0 0 0 2-2V6L18 2.5H6Z"/><path d="M3.5 6h17"/><path d="M15.5 10a3.5 3.5 0 0 1-7 0"/></svg><span>${S.how === 'online' ? `<a class="ilink" href="${TARGET_URL}" target="_blank" rel="noopener">Order it on target.com</a> for pickup or delivery.` : 'Buy it in the Beauty Studio aisle at any Target store.'}</span></p></div>
      <div class="dl"><div><small>Buy it and post by</small><b>Monday, Dec 14</b></div><i>10 days left</i></div>
    </div></div><div class="ffoot"><p class="buy-back">Once you have it, come back here.</p><button class="cta full" data-go="12">Get reimbursed</button><div class="home"></div></div>`,
''')

# ---------- 5 receipt: comes back to the hub ----------
rep("""ffoot('Next', S.rc > 0, 'data-go="11"')""", """ffoot('Save receipt', S.rc > 0, 'data-go="12"')""")
# ---------- 8 time to post: publishing checks step 2 and returns to the hub ----------
rep("""ffoot('I’ve Published My Content', postOk(), 'data-go="9" id="submit"')""", """ffoot('I’ve Published My Content', postOk(), 'data-go="12" id="submit"')""")

# ---------- 11 claim (PayPal or Venmo, asked last) + 12 hub ----------
L = s.split('\n'); a = [i for i, l in enumerate(L) if l.startswith('  /* 11 payout method')]; assert len(a) == 1
b = [i for i in range(a[0], len(L)) if L[i] == '];']; assert b
L[a[0]:b[0]] = r'''  /* 11 claim: "one last question" (Tony, Nov 30). Only shown when no payout method is on file */ () => `${SB}${fhdr(4)}<div class="scroll"><div class="fbody"><h2>One last question</h2><p class="lead lg">Where should we pay you back? We send what you paid for the serum, tax included.</p>
      ${S.pay ? `${pmSel()}<button class="pm-chg" data-act="pay-change">Use a different account</button>` : `<div class="pm-list">${pmRow('PayPal')}${pmRow('Venmo')}</div>`}
    </div></div>${ffoot('Get my reimbursement', !!S.pay, 'data-go="9"')}`,

  /* 12 hub (Tony, Nov 30): 2 steps, saved as you go, then Claim my reimbursement */ () => { const r = S.rc > 0, ok = r && S.posted;
    const tick = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3.5 8.4 6.6 11.3 12.5 4.9" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    const chev = '<img src="m/ic-chev-right.svg" width="20" height="20" alt="">';
    return `${SB}<div class="fh"><button class="bk" data-back aria-label="Back"><img src="m/ic-chev-left.svg" width="16" height="16" alt=""></button><button class="vb" data-sheet="brief">View Brief</button></div><div class="scroll"><div class="fbody hub">
      <h2 class="hub-t">2 steps to get reimbursed</h2>
      <div class="dl"><div><small>Post by</small><b>Monday, Dec 14</b></div><i>10 days left</i></div>
      <button class="stepc${r ? ' ok' : ''}" data-go="5"><i class="n">${r ? tick : 1}</i><div><small>Step 1</small><b>Upload your receipt</b><span>${r ? 'Receipt added' : 'A photo or screenshot of your Target order.'}</span></div>${chev}</button>
      <button class="stepc${S.posted ? ' ok' : S.sub ? ' wait' : ''}" data-act="step2"><i class="n">${S.posted ? tick : 2}</i><div><small>Step 2</small><b>Post your content</b><span>${S.posted ? 'Posted' : S.sub ? 'Waiting for you to post. Add your links once it is live.' : 'Upload your video for a quick check, then post it.'}</span></div>${chev}</button>
      <p class="hub-hint" role="alert">${S.hint ? 'Please complete steps 1 and 2 above.' : ''}</p>
    </div></div><div class="ffoot"><button class="cta full${ok ? '' : ' off'}" data-act="claim" aria-disabled="${!ok}">Claim my reimbursement</button><div class="home"></div></div>`; },'''.split('\n')
s = '\n'.join(L)

# ---------- logic ----------
line("  document.getElementById('demo').innerHTML", """  document.getElementById('demo').innerHTML = `<h2>Hub state</h2>${[['0', 'Nothing done'], ['1', 'Receipt in'], ['2', 'Waiting to post'], ['3', 'Both done']].map(([v, t]) => `<button class="dopt" data-hub="${v}">${t}</button>`).join('')}<h2>Payout method</h2>${dg('who', [['new', 'Asked on claim'], ['saved', 'Already has PayPal saved']])}<h2>After posting</h2>${dg('ps', [['way', 'On its way'], ['paid', 'Paid'], ['failed', "Didn't land"]])}`;""")
line("  if ((el = q('[data-jump]')))", """  if ((el = q('[data-hub]'))) { const h = +el.dataset.hub; S = fresh(); S.s = 12; S.join = [1,1,1,1]; S.how = 'online'; if (h >= 1) S.rc = 1; if (h >= 2) { S.vid = [1,1,1,1,1]; S.items = [{ type: 'Instagram Post', cap: CAPS['Instagram Post'] }, { type: 'Instagram Story', cap: '' }]; S.sub = 1; } if (h >= 3) { S.links = ['instagram.com/reel/DfQ2x9', 'instagram.com/stories/maya.glows', '']; S.posted = 1; } render(); return; }
  if ((el = q('[data-jump]'))) { const n0 = +el.dataset.jump, k = RANK[n0]; S = fresh(); S.s = n0; if (k >= 3) S.join = [1,1,1,1]; if (k >= 4) S.how = 'online'; if (k >= 7) S.rc = 1; if (k >= 8) { S.vid = [1,1,1,1,1]; S.items = [{ type: 'Instagram Post', cap: CAPS['Instagram Post'] }, { type: 'Instagram Story', cap: '' }]; } if (k >= 9) S.sub = 1; if (k >= 10) { S.links = ['instagram.com/reel/DfQ2x9', 'instagram.com/stories/maya.glows', '']; S.posted = 1; } if (k >= 11) S.pay = { ...DEMOPAY }; render(); return; }""")
rep("if (el.disabled) return; S.s = +el.dataset.go; S.sheet = null; S.add = null;", "if (el.disabled) return; if (el.id === 'submit') S.posted = 1; if (+el.dataset.go === 7) S.sub = 1; S.hint = 0; S.s = +el.dataset.go; S.sheet = null; S.add = null;")
rep("S.s = S.s === 3 ? 1 : S.s === 11 ? 5 : S.s === 6 ? 11 : S.s === 8 || S.s === 7 ? 6 : S.s - 1;", "S.hint = 0; S.s = S.s === 3 ? 1 : S.s === 4 ? 3 : S.s === 12 ? 4 : [5, 6, 7, 8, 11].includes(S.s) ? 12 : S.s - 1;")
rep("else if (a === 'pay-change') {", """else if (a === 'step2') { S.hint = 0; S.s = S.sub ? 8 : 6; render(); }
    else if (a === 'claim') { if (!(S.rc > 0 && S.posted)) { S.hint = 1; render(); } else { S.hint = 0; S.s = S.pay ? 9 : 11; render(); } }
    else if (a === 'pay-change') {""")
rep("""document.querySelector(`[data-jump="${k === 'ps' ? 10 : S.s}"]`).click(); return; }""", """if (k === 'ps') document.querySelector('[data-jump="10"]').click(); else { const cur = S.s; S.pay = v === 'saved' ? { ...DEMOPAY } : (cur === 9 || cur === 10 ? S.pay : null); render(); } return; }""")

# ---------- "You're in!" as a moment, not a header (Julia, Nov 30) ----------
# Joining plays a short celebration over the screen (check pops, confetti falls, about 2 seconds), then it clears.
# The screen underneath is just Time to shop and the deadline. Coming back to it later does not replay it.
a0 = s.index('<div class="in-h"><span class="rdy-ok">'); a1 = s.index('</div>', s.index("<h2>You're in!</h2>", a0)) + len('</div>')
assert s.count('<div class="in-h"><span class="rdy-ok">') == 1
s = s[:a0] + s[a1:]
CONF = ''.join('<i style="background:%s;--x:%dpx;--y:%dpx;--r:%ddeg;--d:%dms;width:%dpx"></i>' % c for c in [('#7a5cfa', 101, -33, -68, 9, 8), ('#f3d55b', 135, -15, 49, 27, 6), ('#18906c', 114, 6, -19, 11, 8), ('#c05ff0', 118, 51, -49, 28, 8), ('#ffb199', 89, 81, 67, 74, 7), ('#e4ffa9', 48, 46, 62, 17, 7), ('#7a5cfa', 18, 75, 66, 39, 8), ('#f3d55b', -20, 51, 68, 73, 8), ('#18906c', -27, 45, -64, 72, 6), ('#c05ff0', -76, 53, 56, 54, 7), ('#ffb199', -121, 57, 12, 38, 6), ('#e4ffa9', -133, 16, -18, 10, 8), ('#7a5cfa', -124, -1, 7, 57, 7), ('#f3d55b', -95, -32, 51, 53, 6), ('#18906c', -97, -54, 45, 53, 6), ('#c05ff0', -79, -73, 62, 73, 7), ('#ffb199', -91, -89, 47, 74, 7), ('#e4ffa9', -63, -89, -11, 60, 8), ('#7a5cfa', -30, -101, -1, 82, 8), ('#f3d55b', 0, -154, -8, 49, 8), ('#18906c', 13, -161, 10, 21, 8), ('#c05ff0', 25, -103, -7, 16, 8), ('#ffb199', 62, -113, 47, 10, 6), ('#e4ffa9', 99, -102, -45, 55, 8), ('#7a5cfa', 105, -80, 11, 87, 7), ('#f3d55b', 101, -40, -35, 19, 6)])
CEL = ('<div class="cel" aria-live="polite"><div class="cel-conf" aria-hidden="true">' + CONF + '</div>'
       '<span class="cel-ok"><i class="cel-ring"></i><svg width="36" height="36" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path pathLength="1" d="M3.5 8.4 6.6 11.3 12.5 4.9" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
       "<h2>You're in!</h2><p>Your spot in the Phyla collab is saved.</p></div>")
rep("const SB = ", "const CEL = " + repr(CEL) + ";\nconst SB = ")
rep("+ '<div class=\"toast\" id=\"toast\" role=\"status\"></div>';", "+ '<div class=\"toast\" id=\"toast\" role=\"status\"></div>';\n  if (S.cel && base === 4) { el.insertAdjacentHTML('beforeend', CEL); S.cel = 0; }")
rep("S.hint = 0; S.s = +el.dataset.go; S.sheet = null;", "S.hint = 0; S.s = +el.dataset.go; if (S.s === 4) S.cel = 1; S.sheet = null;")
rep("S = fresh(); S.s = n0; if (k >= 3) S.join", "S = fresh(); S.s = n0; if (n0 === 4) S.cel = 1; if (k >= 3) S.join")
rep("</style>", """/* "You're in!" moment: the check pops and draws itself, a ring ripples out, confetti bursts from the check and drifts down, then the screen underneath rises in */
.cel { position: absolute; inset: 0; z-index: 30; background: #fff; display: grid; place-content: center; justify-items: center; text-align: center; gap: 8px; padding: 0 32px 40px; overflow: hidden; pointer-events: none; animation: celOut .5s ease 2.3s forwards; }
.cel h2 { font-size: 28px; line-height: 34px; font-weight: 700; letter-spacing: -.4px; margin-top: 14px; animation: celUp .45s cubic-bezier(.2,.8,.3,1) .45s both; }
.cel p { font-size: 16px; line-height: 22px; color: var(--medium); animation: celUp .45s cubic-bezier(.2,.8,.3,1) .58s both; }
.cel-ok { position: relative; width: 76px; height: 76px; border-radius: 50%; background: #18906c; display: grid; place-items: center; animation: celPop .55s cubic-bezier(.2,1.5,.4,1) .05s both; }
.cel-ok svg { position: relative; } .cel-ok path { stroke-dasharray: 1; stroke-dashoffset: 1; animation: celDraw .35s ease-out .4s forwards; }
.cel-ring { position: absolute; inset: 0; border-radius: 50%; box-shadow: 0 0 0 2px rgba(24,144,108,.35); animation: celRing .9s ease-out .3s both; }
.cel-conf { position: absolute; left: 50%; top: 50%; margin-top: -56px; }
.cel-conf i { position: absolute; left: -4px; top: -7px; height: 14px; border-radius: 2px; opacity: 0; animation: celBurst 1.9s cubic-bezier(.15,.7,.3,1) calc(.38s + var(--d)) both; }
@keyframes celPop { from { transform: scale(.2); opacity: 0; } }
@keyframes celDraw { to { stroke-dashoffset: 0; } }
@keyframes celRing { from { transform: scale(1); opacity: 1; } to { transform: scale(2.1); opacity: 0; } }
@keyframes celUp { from { transform: translateY(12px); opacity: 0; } }
@keyframes celBurst { 0% { transform: translate(0,0) rotate(0) scale(.4); opacity: 0; } 12% { opacity: 1; } 45% { transform: translate(var(--x), var(--y)) rotate(var(--r)) scale(1); opacity: 1; } 100% { transform: translate(calc(var(--x) * 1.15), calc(var(--y) + 150px)) rotate(calc(var(--r) + 200deg)) scale(.9); opacity: 0; } }
@keyframes celOut { to { opacity: 0; transform: scale(1.03); visibility: hidden; } }
#device:has(.cel) .fbody, #device:has(.cel) .ffoot { animation: celUp .5s cubic-bezier(.2,.8,.3,1) 2.35s both; }
@media (prefers-reduced-motion: reduce) { .cel-ok, .cel h2, .cel p, #device:has(.cel) .fbody, #device:has(.cel) .ffoot { animation: none; } .cel-ok path { animation: none; stroke-dashoffset: 0; } .cel-conf, .cel-ring { display: none; } }
.shop-pic { height: 184px !important; } .buy h2.shop-t { font-size: 22px; line-height: 28px; font-weight: 700; letter-spacing: -.3px; margin-bottom: 14px !important; } .buy .dl { margin-top: 20px !important; }
</style>""")

(p / 'creator-v3.html').write_text(s, encoding='utf-8')
print('src/creator-v3.html', len(s))
