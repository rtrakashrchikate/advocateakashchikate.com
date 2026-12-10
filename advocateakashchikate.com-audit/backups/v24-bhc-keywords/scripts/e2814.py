import sys; sys.path.insert(0,'../p18'); sys.path.insert(0,'.')
from fx import rep
from cta import CTA
r=open('2814.raw.html').read()
r=rep(r,'<p><strong>In short:</strong> If your criminal matter is before the Bombay High Court in Mumbai, or in a Mumbai court, you can consult Advocate Akash R. Chikate by phone or video. The office is in Shivajinagar, Pune, not in Mumbai.',
 '<p><strong>In short:</strong> If the Pune Sessions Court has refused bail, or an FIR needs to be quashed, the next step is usually the Bombay High Court in Mumbai. Advocate Akash R. Chikate, from the Shivajinagar office in Pune, handles Bombay High Court bail, anticipatory bail and FIR quashing matters. If your matter is in a Mumbai court, you can consult by phone or video. The office is in Shivajinagar, Pune, not in Mumbai.')
FAQ='''<h3>How long does bail take in the Bombay High Court?</h3>
<p>There is no fixed period. It depends on when the application is listed, whether the court issues notice to the State, and how long the State takes to file its reply. Some applications are decided within a few hearings; others take longer. An urgent case can be mentioned for early listing, but no outcome or date can be promised.</p>
<h3>If the High Court rejects bail, can I apply again in the Sessions Court?</h3>
<p>Generally, no. Once the High Court has refused bail, a lower court will not ordinarily grant bail on the same facts. The usual options are a fresh application to the High Court when there is a real change in circumstances, such as a chargesheet being filed or a long period in custody, or a petition to the Supreme Court. The right course depends on the order and the facts.</p>
<h3>Is there a Bombay High Court bench in Pune?</h3>'''
r=rep(r,'<h3>Is there a Bombay High Court bench in Pune?</h3>',FAQ)
cta=CTA('Bail refused, or an FIR to be quashed?',
 'Send the bail rejection order or the FIR on WhatsApp. Advocate Akash R. Chikate, Shivajinagar, Pune, will read it and explain the next step in the Bombay High Court.',
 'Hello Advocate Akash, I read your Bombay High Court page. I need help with a High Court bail or quashing matter.',
 '<a href="/bail-rejected-sessions-court-pune-what-next/" style="color:#C9A227;">Bail rejected by the Sessions Court</a> · <a href="/practice-areas/fir-quashing/" style="color:#C9A227;">FIR quashing</a>')
r=rep(r,'<p>If you need advice on your situation, you can contact the office.</p>',cta)
open('2814.new.html','w').write(r); print(len(r))
