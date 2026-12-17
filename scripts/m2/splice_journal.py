# -*- coding: utf-8 -*-
"""Replace section 9 of the journal page with the step-by-step solution section."""
import io
P='/home/user/vhp-vapor-distribution-simulation-/journal/index.html'
s=io.open(P,encoding='utf-8').read()
new=io.open('/home/user/vhp/viz/journal_section.html',encoding='utf-8').read()

# ---- keep the old M2 plan, collapsed, as a record of what was predicted
i=s.index('<h1 id="m2">'); j=s.index('<!-- ===================================================== -->\n<h1 id="repro">')
old=s[i:j]
# strip the old h1 and tldr, keep the tables
k=old.index('<h2 id="m2-levers">')
oldbody=old[k:]
record=('<details id="m2-plan"><summary><b>What Milestone 1 predicted, and how it turned out</b> \u2014 the original '
        'Milestone 2 plan, kept unchanged as a record</summary>\n'
        '<p>Written before any Milestone 2 run. Items marked <span class="pill p-y">Hypothesis</span> were '
        'expectations; the sections above say which held. The three that did not: opening or venting the RX drawers '
        'was expected to be the fix for them and turns out to be a cabinet change, not a procedure change; moving '
        'the HEPA outlet was expected to lift the left imager, and the measured fix is a small fan plus a faster '
        'blower; and the autotune search was never needed, because the distribution turned out to depend on the '
        'flow field alone, so a handful of designed cases settled it.</p>\n'
        +oldbody+'</details>\n')

s=s[:i]+new+'\n\n'+record+'\n'+s[j:]

# ---- nav
old_nav='''<a href="#m2">9. Next: Milestone 2 plan</a>
<a class="l2" href="#m2-levers">9.1 Knobs and their effect</a>
<a class="l2" href="#m2-zones">9.2 Fix per dead zone</a>
<a class="l2" href="#m2-auto">9.3 Autotune</a>
<a class="l2" href="#m2-cases">9.4 The six cases</a>
<a class="l2" href="#m2-done">9.5 How we will know</a>'''
new_nav='''<a href="#m2">9. The solution, step by step</a>
<a class="l2" href="#m2-chain">9.1 One change at a time</a>
<a class="l2" href="#m2-s1">9.2 Step 1 \u00b7 floor fans</a>
<a class="l2" href="#m2-s2">9.3 Step 2 \u00b7 swap the hoses</a>
<a class="l2" href="#m2-s3">9.4 Step 3 \u00b7 open the blower</a>
<a class="l2" href="#m2-s4">9.5 Step 4 \u00b7 raise the injection</a>
<a class="l2" href="#m2-s5">9.6 Step 5 \u00b7 left-imager fan</a>
<a class="l2" href="#m2-s6">9.7 Optional \u00b7 30 \u00b0C</a>
<a class="l2" href="#m2-total">9.8 Everything together</a>
<a class="l2" href="#m2-not">9.9 What is not solved</a>
<a class="l2" href="#m2-params">9.10 Settings to run it with</a>'''
assert old_nav in s; s=s.replace(old_nav,new_nav,1)

# ---- top banner
old_b=('<p style="padding:12px 16px;border-left:4px solid #1f5fa8;background:#eef4fb;border-radius:0 8px 8px 0">'
       '<b>Milestone 2 is finished. The fix is two ordinary fans standing on the chamber floor, plus one feed hose '
       'into each imager \u2014 the fans alone do not reach them.</b> <a href="../solution/">See the before-and-after '
       'walkthrough \u2192</a></p>')
new_b=('<p style="padding:12px 16px;border-left:4px solid #1f5fa8;background:#eef4fb;border-radius:0 8px 8px 0">'
       '<b>Milestone 2 is finished, and the target is 300 ppm everywhere. The fix: swap the two Puroxia hoses, stand '
       'two fans on the chamber floor, open the blower and the injection together, and add one small fan behind the '
       'left imager.</b> Each change is shown on its own in <a href="#m2">section 9</a>. '
       '<a href="../solution/">See the before-and-after walkthrough \u2192</a></p>')
assert old_b in s; s=s.replace(old_b,new_b,1)

s=s.replace('<tr><td>Results in this revision</td><td>Milestone 1: two full cycles, top fans <b>off</b> (A0) and <b>on</b> (A1)</td></tr>',
            '<tr><td>Results in this revision</td><td>Milestone 1: two full cycles, top fans <b>off</b> (A0) and <b>on</b> (A1). '
            'Milestone 2: twenty-two cases, ending in the recommended configuration of section 9.</td></tr>',1)
s=s.replace('<p><em>Research journal \u00b7 rev 1 \u00b7 16 December 2026</em></p>',
            '<p><em>Research journal \u00b7 rev 2 \u00b7 17 December 2026</em></p>',1)
io.open(P,'w',encoding='utf-8').write(s)
print('ok',len(s))
