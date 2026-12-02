"""Creator flow v4: the hub has 3 steps instead of 2 (Julia, Dec 2).
Built from src/creator-v3.html (run mkv3.py first), then build.py.

  1 Upload your receipt   2 Upload your draft   3 Post your content
  Step 3 is visible but looks disabled until 1 and 2 are done.
  What used to be one step ("Post your content": upload, then post) is split in two.
  Uploading the draft goes straight on to "You're good to post" and Time to post; step 3 on the hub is for coming back later.
"""
import pathlib
p = pathlib.Path(__file__).parent / 'src'
s = (p / 'creator-v3.html').read_text(encoding='utf-8')

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)

rep('<title>Buy, Try, Share · Creator flow v3</title>', '<title>Buy, Try, Share · Creator flow v4</title>')
rep('Creator flow v3 · after the Nov 30 review with Tony.', 'Creator flow v4 · three steps on the hub (Dec 2).')
rep("['2 steps to get reimbursed', 1]", "['3 steps to get reimbursed', 1]")

# hub
rep('<h2 class="hub-t">2 steps to get reimbursed</h2>', '<h2 class="hub-t">3 steps to get reimbursed</h2>')
a = s.index('      <button class="stepc${S.posted'); b = s.index('\n', a)
s = s[:a] + """      <button class="stepc${S.sub ? ' ok' : ''}" data-go="6"><i class="n">${S.sub ? tick : 2}</i><div><b>Upload your draft</b><span>${S.sub ? 'Draft added' : 'Your video, before you post it'}</span></div>${chev}</button>
      <button class="stepc${S.posted ? ' ok' : r && S.sub ? '' : ' lock'}" data-act="step3" aria-disabled="${!(r && S.sub)}"><i class="n">${S.posted ? tick : 3}</i><div><b>Post your content</b><span>${S.posted ? 'Posted' : r && S.sub ? 'Post it, then add your links' : 'After steps 1 and 2'}</span></div>${r && S.sub ? chev : ''}</button>""" + s[b:]
rep("${S.hint ? 'Please complete steps 1 and 2 above.' : ''}", "${S.hint === 2 ? 'Finish steps 1 and 2 first.' : S.hint ? 'Please complete all 3 steps above.' : ''}")

# upload draft: Submit goes straight on to "You're good to post", then Time to post (unchanged from v3).
# Step 3 on the hub is only what the creator sees if they leave and come back.
rep("else if (a === 'step2') { S.hint = 0; S.s = S.sub ? 8 : 6; render(); }", "else if (a === 'step3') { if (S.rc > 0 && S.sub) { S.hint = 0; S.s = 8; } else S.hint = 2; render(); }")
rep("[['0', 'Nothing done'], ['1', 'Receipt in'], ['2', 'Waiting to post'], ['3', 'Both done']]", "[['0', 'Nothing done'], ['1', 'Receipt in'], ['2', 'Receipt and draft in'], ['3', 'All done']]")

# each finished step leads straight into the next one (Julia, Dec 2); the hub is what you see if you tap back
rep("""ffoot('Save receipt', S.rc > 0, 'data-go="12"')""", """ffoot('Save receipt', S.rc > 0, `data-go="${S.sub ? (S.posted ? 12 : 7) : 6}"`)""")
# both required before posting: a draft uploaded with no receipt yet goes to the receipt first, then on to good to post
rep("""ffoot('Submit', done(), 'data-go="7"')""", """ffoot('Submit', done(), `data-go="${S.rc > 0 ? 7 : 5}" id="subdraft"`)""")
rep("if (+el.dataset.go === 7) S.sub = 1;", "if (el.id === 'subdraft') S.sub = 1;")
rep("""ffoot('I’ve Published My Content', postOk(), 'data-go="12" id="submit"')""", """ffoot('I’ve Published My Content', postOk(), `data-go="${S.rc > 0 ? (S.pay ? 9 : 11) : 12}" id="submit"`)""")

rep('</style>', """/* v4: step 3 is there but looks disabled until steps 1 and 2 are done */
.stepc.lock { background: #fafafa; box-shadow: none; cursor: default; }
.stepc.lock:hover { background: #fafafa; }
.stepc.lock .n { color: #b3b3b3; }
.stepc.lock b { color: #a6a6a6; }
.stepc.lock span { color: #b3b3b3; }
</style>""")

(p / 'creator-v4.html').write_text(s, encoding='utf-8')
print('src/creator-v4.html', len(s))
