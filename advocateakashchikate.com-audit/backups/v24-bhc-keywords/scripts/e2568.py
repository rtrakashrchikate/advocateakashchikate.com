import sys,re; sys.path.insert(0,'../p18'); sys.path.insert(0,'.')
from fx import api, rep
from cta import CTA
r=open('pa2568.raw.html').read()
m=re.search(r'<p><strong>In short:</strong>.*?</p>',r,re.S); assert m
NEW='''<p><strong>In short:</strong> Advocate Akash R. Chikate is a criminal defence advocate in Pune, enrolled with the Bar Council of Maharashtra &amp; Goa (MAH/4681/2020). The office is in Shivajinagar, near the Pune District and Sessions Court. The practice handles bail and anticipatory bail, police notices and remand hearings, FIR quashing, trials and appeals, in the Pune and Pimpri-Chinchwad courts and the Bombay High Court. Consultations are in Marathi, Hindi and English, in person or by phone or video. This page explains what a criminal lawyer does at each stage, which court hears your case, and what to bring to the first meeting.</p>
'''+CTA('Need a criminal lawyer in Pune?',
 'Send the FIR, police notice or court order on WhatsApp, or call. Advocate Akash R. Chikate, Shivajinagar, Pune, will read it and explain the next step.',
 'Hello Advocate Akash, I need a criminal lawyer in Pune. I would like to discuss my matter.',
 '<a href="/practice-areas/bail-application/" style="color:#C9A227;">Bail</a> · <a href="/practice-areas/anticipatory-bail/" style="color:#C9A227;">Anticipatory bail</a> · <a href="/practice-areas/fir-quashing/" style="color:#C9A227;">FIR quashing</a>')
r=r.replace(m.group(0),NEW)
CASES='''<h2>Recent case notes</h2>
<p>Short summaries of recent court orders in criminal matters, for general legal information. They are not an advertisement or a claim of results, and every matter is decided on its own facts.</p>
<ul>
<li><a href="/case-results/bail-surety-reduced-unable-to-furnish-surety-bhc-db-2026/">Bail surety reduced for a prisoner who could not arrange one</a> (Bombay High Court, Division Bench, 2026)</li>
<li><a href="/case-results/interim-protection-cheating-sale-deed-adjoining-owner-bhc-aurangabad-2026/">Interim protection from arrest: signed the sale deed only as the adjoining landowner</a> (Bombay High Court, Aurangabad, 2026)</li>
<li><a href="/case-results/anticipatory-bail-witness-made-accused-parity-bhc-kolhapur-2026/">Anticipatory bail under Section 482 BNSS: a witness later made an accused</a> (Bombay High Court, Kolhapur, 2026)</li>
<li><a href="/case-results/anticipatory-bail-section-132-bns-public-servant-bhc-kolhapur-2026/">Anticipatory bail: obstructing a public servant, Section 132 BNS</a> (Bombay High Court, Kolhapur, 2026)</li>
<li><a href="/case-results/attempt-murder-arms-act-bail-bhc-2025/">Attempt to murder and Arms Act: bail after rejection by the Sessions Court</a> (Bombay High Court, 2025)</li>
<li><a href="/case-results/interim-protection-eow-financial-fraud-bhc-2025/">Interim protection from arrest in an EOW financial fraud case</a> (Bombay High Court, 2025)</li>
</ul>
<p>More: <a href="/case-results/">all case notes</a>.</p>

<h2>Questions people ask about criminal lawyers in Pune</h2>'''
r=rep(r,'<h2>Questions people ask about criminal lawyers in Pune</h2>',CASES)
api('/wp-json/wp/v2/practice_area/2568',dict(content=r))
assert api('/wp-json/wp/v2/practice_area/2568?context=edit')['content']['raw']==r
open('pa2568.new.html','w').write(r); print('2568 ok')
