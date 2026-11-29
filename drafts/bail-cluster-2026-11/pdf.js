const { chromium } = require('playwright');
const fs=require('fs');
const css=`@page{size:A4;margin:18mm 16mm 18mm 16mm} body{font-family:"DejaVu Serif",Georgia,serif;font-size:11.5pt;line-height:1.55;color:#111}
.note{font-family:"DejaVu Sans",Arial,sans-serif;font-size:9pt;border:1px solid #999;padding:8px 10px;margin-bottom:16px;background:#f4f4f4}
h1{font-size:13pt;text-align:center;margin:4px 0} .c{text-align:center} .r{text-align:right} p{margin:6px 0} .b{font-weight:bold}
ol{margin:4px 0 4px 18px} .foot{font-family:"DejaVu Sans",Arial,sans-serif;font-size:8pt;color:#555;margin-top:22px;border-top:1px solid #ccc;padding-top:6px}`;
const note=`<div class="note"><b>Sample skeleton for understanding only.</b> This is not a ready-to-file draft. Square brackets mark what must come from the FIR, remand papers and earlier orders. A court decides on the facts and grounds of each case, and court practice in each district differs. Source: advocateakashchikate.com (Adv. Akash R. Chikate, Pune). General information, not legal advice.</div>`;
const foot=`<div class="foot">Prepared for general information by Adv. Akash R. Chikate, Pune. Old section numbers apply to offences and proceedings before 1 July 2024 where the old Code continues to govern. Check the current law and local practice before filing.</div>`;
const reg=`${note}<p class="c b">IN THE COURT OF THE SESSIONS JUDGE AT PUNE</p><p class="c">Criminal Bail Application No. [ &nbsp; ] of [year]<br>([First / Second] bail application)</p>
<p>[Name of applicant], aged [ ] years, occupation [ ], residing at [full address] ... <b>Applicant (Accused)</b></p><p class="c">Versus</p><p>The State of Maharashtra, through [ ] Police Station, Pune ... <b>Respondent</b></p>
<h1>APPLICATION FOR REGULAR BAIL UNDER SECTION 483 OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023</h1>
<p class="c">In Crime No. [ ] of [year] registered at [ ] Police Station under Sections [ ] of the [Bharatiya Nyaya Sanhita, 2023 / other Act]</p>
<p>The applicant respectfully submits:</p>
<ol><li>The above crime was registered on [date] on the complaint of [informant]. A copy of the FIR is at Annexure A.</li>
<li>The applicant was arrested on [date] and is in [police / judicial] custody since then, at [Yerawada Central Prison / other].</li>
<li>The allegation against the applicant, as it stands in the FIR, is [quote only what the FIR attributes to the applicant].</li>
<li>Grounds: (a) [role alleged and what the FIR does not say]; (b) [stage of investigation; recovery, if any, complete; chargesheet filed / not filed]; (c) [period of custody]; (d) [co-accused already on bail, with order dates: parity]; (e) [age, health, family, residence and work in Pune; no criminal record / record explained]; (f) [any other ground from the case papers].</li>
<li>Earlier applications: [No bail application has been filed in any court.] OR [Application No. [ ] filed before [court] on [date], decided on [date]; copy at Annexure [ ].] No other application is pending.</li>
<li>The applicant will abide by any condition this Court imposes, including attending the trial, reporting to the police station, and not contacting witnesses.</li></ol>
<p class="b">PRAYER</p><p>(a) The applicant be released on bail in Crime No. [ ] of [year] of [ ] Police Station, on such terms and conditions as this Court thinks fit; (b) any other order in the interest of justice.</p>
<p>Place: Pune &nbsp;&nbsp; Date: [ ]</p><p class="r">Advocate for the Applicant</p>
<p class="b">VERIFICATION / AFFIDAVIT</p><p>[As required by the court: statement that the facts above are true to the applicant's knowledge and the case papers.]</p>
<p class="b">ANNEXURES</p><p>A: FIR. B: Arrest memo and remand orders. C: Orders granting bail to co-accused (if any). D: Earlier bail orders (if any). E: Identity and address proof.</p>${foot}`;
const aba=`${note}<p class="c b">IN THE COURT OF THE SESSIONS JUDGE AT PUNE</p><p class="c">Criminal Anticipatory Bail Application No. [ &nbsp; ] of [year]</p>
<p>[Name of applicant], aged [ ] years, occupation [ ], residing at [full address] ... <b>Applicant</b></p><p class="c">Versus</p><p>The State of Maharashtra, through [ ] Police Station, Pune ... <b>Respondent</b></p>
<h1>APPLICATION FOR ANTICIPATORY BAIL UNDER SECTION 482 OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023</h1>
<p class="c">In Crime No. [ ] of [year] registered at [ ] Police Station under Sections [ ] of the [Bharatiya Nyaya Sanhita, 2023 / other Act] [OR: in apprehension of arrest on the complaint dated [ ] made by [ ]]</p>
<p>The applicant respectfully submits:</p>
<ol><li>The essential facts of the accusation, as known to the applicant, are [bare facts from the FIR or complaint]. A copy is at Annexure A, if available.</li>
<li>The applicant has reason to believe that he may be arrested because [police call / notice under Section 35(3) BNSS dated [ ] / name in FIR / other concrete fact].</li>
<li>The applicant's version is [short, factual].</li>
<li>Grounds: (a) [what the FIR attributes to the applicant, and what it does not]; (b) [nature of dispute: civil, family, delay in FIR]; (c) [custodial interrogation not necessary: documents already with police, applicant ready to cooperate]; (d) [roots in Pune, family, work, no record]; (e) [parity with co-accused protected or granted bail, if any].</li>
<li>Earlier applications: [None.] OR [details with dates and orders.] No other application is pending.</li>
<li>The applicant will make himself available for interrogation, will not influence witnesses, and will not leave India without permission (Section 482(2) BNSS), and will abide by any other condition.</li></ol>
<p class="b">PRAYER</p><p>(a) In the event of arrest of the applicant in Crime No. [ ] of [year] of [ ] Police Station, he be released on bail on such terms as this Court thinks fit; (b) interim protection from arrest pending the hearing of this application; (c) any other order in the interest of justice.</p>
<p>Place: Pune &nbsp;&nbsp; Date: [ ]</p><p class="r">Advocate for the Applicant</p>
<p class="b">ANNEXURES</p><p>A: FIR or complaint (if available). B: Police notice or other proof of the fear of arrest. C: Orders in favour of co-accused (if any). D: Identity and address proof.</p>${foot}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for (const [name,body] of [['regular-bail-application-sample-section-483-bnss.pdf',reg],['anticipatory-bail-application-sample-section-482-bnss.pdf',aba]]){
 await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
 await p.pdf({path:name,format:'A4',printBackground:true}); console.log(name,fs.statSync(name).size);}
await b.close();})();
