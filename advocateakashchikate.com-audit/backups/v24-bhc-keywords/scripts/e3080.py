import sys; sys.path.insert(0,'../p18'); sys.path.insert(0,'.')
from fx import api, rep
from cta import CTA
r=open('3080.raw.html').read()
r=rep(r,'This page explains what the courts actually said.</p>',
 'This page explains what the courts actually said. <strong>Updated December 2026</strong> with four judgments from October to December 2026.</p>')
r=rep(r,'<td>Quashing refused; allegations taken at face value</td></tr>\n',
 '<td>Quashing refused; allegations taken at face value</td></tr>\n'
 '<tr><td><em>Sudha Rakesh v. State of Karnataka</em>, Supreme Court, 5 Oct 2026 (2026 INSC 1086)</td><td>Satish Chandra Sharma and N. Kotiswar Singh JJ.</td><td>Cheating FIR over a land sale agreement quashed as a civil dispute</td></tr>\n'
 '<tr><td><em>Piyush Deepak Narlawar v. State of Maharashtra</em>, Supreme Court, 2 Nov 2026 (2026 INSC 1183)</td><td>B.V. Nagarathna and Manmohan JJ.</td><td>498A and dowry death FIR against a husband quashed after chargesheet; allegations vague</td></tr>\n')
r=rep(r,'<td>Consent quashing for one accused, costs on complainant</td></tr>\n',
 '<td>Consent quashing for one accused, costs on complainant</td></tr>\n'
 '<tr><td><em>Rameshlal Keshavdas Manwani v. State of Maharashtra</em>, Bombay High Court (Nagpur Bench), 13 Oct 2026</td><td>M.W. Chandwani J.</td><td>498A FIR and chargesheet quashed against in-laws for vague allegations</td></tr>\n'
 '<tr><td><em>Roshan Umesh Patil v. State of Maharashtra</em>, Bombay High Court (Nagpur Bench), 3 Dec 2026 (2026:BHC-NAG:15915)</td><td>M.W. Chandwani J.</td><td>Section 85 BNS FIR quashed under Section 528 BNSS after settlement, with costs</td></tr>\n')
r=rep(r,'<p>In <em>Amreeta Rao Singh</em> (15 April 2026)',
 '<p>In <em>Sudha Rakesh</em> (5 October 2026), buyers under an agreement for sale of land did nothing for years. When the land was sold to someone else, they filed a civil suit and also a cheating FIR under Sections 420 and 423 IPC. The Supreme Court quashed the FIR. It held there was no deception when the money was paid, so the basic ingredient of cheating was missing, and called it "a classic case of casting the shadow of criminality on a pure civil dispute" (para 17).</p>\n<p>In <em>Amreeta Rao Singh</em> (15 April 2026)')
r=rep(r,'<p>Read together, these show that the outcome turns on what the FIR and chargesheet actually say.</p>',
 '<li><strong><em>Piyush Deepak Narlawar</em> (2 November 2026):</strong> an appeal from the Bombay High Court (Aurangabad Bench), which had quashed the FIR against the in-laws but not against the husband. The wife had died by suicide abroad. The Supreme Court quashed the FIR under Sections 304B and 498A IPC and the Dowry Prohibition Act against the husband too, even though a chargesheet had been filed. It found the cruelty and dowry allegations vague and omnibus, with no link shown to the death, and said that "a temperamental issue of a spouse cannot be equated with the offence of criminal intimidation or grievous hurt" (para 43).</li>\n'
 '<li><strong><em>Rameshlal Keshavdas Manwani</em> (13 October 2026):</strong> the Bombay High Court at Nagpur quashed a 498A FIR, the chargesheet and the case against the father-in-law, mother-in-law and sister-in-law. A demand for Rs 25 lakh was alleged against them only in general terms, with no date, time or place. The Court held that "sweeping accusations without concrete evidence or particularized allegations, cannot form the basis for criminal prosecution" (para 14).</li>\n'
 '</ul>\n<p>Read together, these show that the outcome turns on what the FIR and chargesheet actually say.</p>')
# the previous closing </ul> of matrimonial list now duplicated: remove the original one just before our inserted items
r=rep(r,'were a matter for trial.</li>\n</ul>\n<li><strong><em>Piyush','were a matter for trial.</li>\n<li><strong><em>Piyush')
r=rep(r,'<p>The Court reasoned that criminal law should not be a bargaining chip,',
 '<p>In <em>Roshan Umesh Patil</em> (3 December 2026), the Nagpur Bench quashed an FIR under Sections 85 and 352 BNS under Section 528 BNSS. The couple had settled and divorced by mutual consent, and the wife confirmed in court that she did not object. The Court said the pending case was "nothing but a hindrance in leading their future life peacefully" (para 8), and ordered the husband to deposit Rs 5,000 as costs.</p>\n<p>The Court reasoned that criminal law should not be a bargaining chip,')
r=rep(r,'<p>The most recent covered on this page are <em>G. Saminathan</em> (31 July 2026), <em>Lokesh B.H.</em> (3 August 2026) and the Bombay High Court\'s <em>Niraj Rajaram More</em> (17 September 2026). New decisions appear often, so check the court websites.</p>',
 '<p>The most recent covered on this page are the Supreme Court\'s <em>Sudha Rakesh</em> (5 October 2026) and <em>Piyush Deepak Narlawar</em> (2 November 2026), and the Bombay High Court\'s <em>Rameshlal Keshavdas Manwani</em> (13 October 2026) and <em>Roshan Umesh Patil</em> (3 December 2026). New decisions appear often, so check the court websites.</p>')
r=rep(r,'After cognizance, Section 528 is the route, and the cognizance order should be challenged too.</p>',
 'After cognizance, Section 528 is the route, and the cognizance order should be challenged too. In <em>Piyush Deepak Narlawar</em> (2026) the Supreme Court quashed a dowry death FIR against a husband after the chargesheet.</p>')
r=rep(r,'while the Supreme Court in <em>Muskan</em> reversed a quashing order for conducting a mini trial.</p>',
 'while the Supreme Court in <em>Muskan</em> reversed a quashing order for conducting a mini trial. In <em>Rameshlal Keshavdas Manwani</em> (2026) the Bombay High Court quashed the case against in-laws because the allegations against them were general.</p>')
cta=CTA('Want to know if your FIR can be quashed?',
 'Send the FIR copy, or the FIR number and police station, on WhatsApp. Advocate Akash R. Chikate, Shivajinagar, Pune, will read it against the current case law and tell you whether a quashing petition in the Bombay High Court is worth filing.',
 'Hello Advocate Akash, I read your page on latest quashing judgments. I want to know if my FIR can be quashed.',
 '<a href="/practice-areas/fir-quashing/" style="color:#C9A227;">FIR quashing</a> · <a href="/practice-areas/criminal-defence/" style="color:#C9A227;">Criminal defence in Pune</a>')
r=rep(r,'<p>If you need advice on your situation, you can contact the office. See also <a href="/practice-areas/criminal-defence/">criminal defence in Pune</a>.</p>',cta)
assert r.count('<ul>')==r.count('</ul>'), (r.count('<ul>'),r.count('</ul>'))
open('3080.new.html','w').write(r)
api('/wp-json/wp/v2/posts/3080',dict(content=r,meta=dict(
 rank_math_title='Latest Judgments on Quashing of FIR (Updated Dec 2026)',
 rank_math_description='Latest judgments on quashing of FIR, updated December 2026: Section 528 BNSS, civil disputes, 498A and Section 85 BNS, settlement and costs. Supreme Court and Bombay HC.')))
g=api('/wp-json/wp/v2/posts/3080?context=edit'); assert g['content']['raw']==r
print('3080 ok',g['modified'],len(r),g['meta']['rank_math_title'])
