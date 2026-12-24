"""Corrected wording for the PDF guides (24 December 2026).

create_pdfs.py passes every paragraph through fix(). Each entry replaces one passage. unused() lists any
entry that no longer matches, so a silent miss is not possible. Sources: BNSS, BNS, BSA, NDPS, POCSO text.
"""
FIXES = [
# --- wording already on the live PDFs (Oct 2026), carried over -----------------------------------------
("Need Legal Help? Contact Us Now", "Contact Details"),
("Your defence begins the moment you contact us.", "For advice on the facts of your own matter, you can contact the office."),
("Emergency consultations available 7 days a week.", "Office hours: Monday to Saturday, 10 am to 7 pm."),
("99+ legal matters handled  \u2022  27+ Bombay High Court orders  \u2022  Murder convictions set aside", "Enrolled with the Bar Council of Maharashtra &amp; Goa  \u2022  MAH/4681/2020"),
("Advocate Akash Chikate — Bar Council of India Licensed Advocate.", "Advocate Akash R. Chikate — enrolled with the Bar Council of Maharashtra &amp; Goa (MAH/4681/2020)."),
# --- 1 emergency bail -----------------------------------------------------------------------------------
("Under Section 47 BNSS, the arresting officer must prepare an arrest memo and inform the accused's nominated person.", "The arresting officer must prepare an arrest memo (Section 36 BNSS) and inform a relative, friend or other person named by the arrested person (Section 48 BNSS)."),
("This is an offence under Section 7 of the Prevention of Corruption Act and can create additional criminal liability for you and the accused.", "Giving a bribe to a public servant is an offence under Section 8 of the Prevention of Corruption Act and can create a new case against you."),
("Under Article 22 of the Constitution and Section 302 BNSS, the arrested person has the right to be defended by an advocate of their choice.", "Under Article 22(1) of the Constitution and Section 340 BNSS, the arrested person has the right to be defended by an advocate of their choice."),
("Under Section 57 BNSS, police cannot detain a person for more than 24 hours without producing them before a magistrate. Note the exact time of arrest.", "Under Section 58 BNSS, police cannot detain a person for more than 24 hours, not counting travel time, without producing them before a magistrate. The time runs from when the person is actually held (Sujit Das v. Union of India, Supreme Court, 5 November 2026). Note that time."),
("You are entitled to a free copy of the FIR under Section 173 BNSS. Request this from the station house officer (SHO).", "The person who gave the information gets a free copy of the FIR under Section 173(2) BNSS. The accused can ask the police station or the court for a copy, and most FIRs are also published on the Maharashtra Police website."),
("Right to Know the Grounds of Arrest — Section 47 BNSS", "Right to Know the Grounds of Arrest — Section 47 BNSS"),
("Police must inform you of the reason for arrest at the time of arrest. An arrest memo must be prepared and signed by a witness.", "Police must tell you the grounds of arrest at once and, in a bailable offence, that you have a right to bail. An arrest memo must be prepared and attested by a witness (Section 36)."),
("Right to Inform a Relative or Friend — Section 47(2) BNSS", "Right to Inform a Relative or Friend — Section 48 BNSS"),
("If you cannot afford one, a Legal Aid lawyer will be appointed under Section 304 BNSS (formerly Section 303 CrPC).", "Section 38 BNSS lets you meet your advocate during interrogation, though not throughout it. If you cannot afford a lawyer, free legal aid is available, and for a trial the court assigns one under Section 341 BNSS (formerly Section 304 CrPC)."),
("Right Against Torture — Section 49 BNSS + DK Basu Guidelines (Codified)", "Right Against Torture — Section 46 BNSS and D.K. Basu"),
("The arresting officer must bear an accurate, visible name tag.", "The arresting officer must bear an accurate, visible name tag (Section 36)."),
("Right to Medical Examination — Section 51 BNSS", "Right to Medical Examination — Section 53 BNSS"),
("You may request a medical examination by a registered medical practitioner immediately after arrest.", "An arrested person must be examined by a medical officer soon after arrest."),
("You are not obligated to answer police questions beyond confirming your identity. Under Article 20(3) of the Constitution, no one can be compelled to be a witness against themselves. Do not make any statement without your lawyer present.", "Under Article 20(3) of the Constitution, no accused person can be compelled to be a witness against themselves. You can decline to answer questions that would incriminate you. Take legal advice before making a statement."),
("Right to Silence", "Right Against Self-Incrimination"),
("Regular Bail (Section 480 BNSS)", "Regular Bail (Sections 478, 480 and 483 BNSS)"),
("Default Bail (Section 479 BNSS)", "Default Bail (Section 187(3) BNSS)"),
("An experienced criminal advocate filing a well-prepared bail application at the right court makes a material difference.", "A well-prepared bail application, filed before the right court with the right documents, is what the court decides on."),
# --- 2 anticipatory bail --------------------------------------------------------------------------------
("is a powerful legal remedy that can prevent arrest entirely or immediately secure your release if arrested.", "lets you ask the court for an order that you be released on bail if you are arrested."),
("Section 480 BNSS", "Sections 480 and 483 BNSS", "exact"),
("Under Section 482 BNSS, the application is first filed at the Sessions Court. The court will typically issue an interim anticipatory bail order on the first date while the matter is heard. Expect 2-4 hearing dates before a final order.", "The application is ordinarily filed first at the Sessions Court. The court may consider interim protection at an early hearing while the matter is heard; the final order usually follows after the police file their say. Some cases are excluded: MCOCA cases, and rape of a girl under 16 or gang rape of a girl under 18 (Section 482(4) BNSS). SC/ST Act cases have a separate bar with limited exceptions."),
("High Court applications are heard relatively quickly for interim protection. Adv. Akash Chikate regularly appears at Bombay High Court for such matters.", "The High Court decides afresh on the facts and may consider interim protection pending the hearing."),
("On the first date, the court usually grants interim protection. This is itself binding on police —", "If the court grants interim protection, the order is binding on the police —"),
("Do not wait until an FIR is registered or a police notice arrives. The earlier you apply, the stronger your position. Delay can result in arrest before the application is heard.", "If you have a real reason to fear arrest, do not wait. Delay can result in arrest before the application is heard, and anticipatory bail is not available after arrest."),
("If police attempt arrest in violation of the order, it constitutes contempt of court.", "Keep a copy with you. If the order is not followed, tell your lawyer at once so that the court can be informed."),
# --- 3 know your rights ---------------------------------------------------------------------------------
("This means you have the right to remain silent and refuse to answer police questions. Only a magistrate-recorded confession is admissible as evidence — not a police-recorded one.", "You can decline to answer questions that would incriminate you. A confession made to a police officer cannot be proved against you (Section 23, Bharatiya Sakshya Adhiniyam). A confession recorded by a Magistrate under Section 183 BNSS can be used."),
("Any denial of bail without legal grounds violates Article 21.", "Courts also weigh this right when they decide bail."),
("Section 47 — Right to Know Grounds of Arrest", "Sections 36 and 47 — Arrest Memo and Grounds of Arrest"),
("Section 47(2) — Right to Inform a Relative or Friend", "Section 48 — Right to Inform a Relative or Friend"),
("Section 49 — Right Against Use of Unnecessary Force", "Section 46 — No Unnecessary Restraint"),
("Section 51 — Right to Medical Examination", "Section 53 — Medical Examination"),
("The accused may request a medical examination by a registered medical officer at the time of arrest.", "An arrested person must be examined by a medical officer soon after arrest."),
("Section 57 — Right to Production Within 24 Hours", "Section 58 — Right to Production Within 24 Hours"),
("The 24 hours excludes travel time.", "The 24 hours excludes travel time and runs from when you are actually held (Sujit Das v. Union of India, Supreme Court, 5 November 2026)."),
("Section 302 BNSS — Right to Legal Aid", "Sections 38, 340 and 341 — Lawyer and Legal Aid"),
("If you cannot afford one, the State must provide a Legal Aid Advocate. You cannot be questioned or subjected to interrogation without your lawyer being present if you request one.", "If you cannot afford one, free legal aid is available. During interrogation you can meet your advocate, though not throughout the interrogation (Section 38)."),
("Max 15 days total (Section 187 BNSS)", "Max 15 days in total, taken in the first 40 or 60 days (Section 187 BNSS)"),
("Right to lawyer present during questioning", "Can meet the lawyer during questioning, though not throughout (Section 38)"),
("liable under Section 331 BNS (custodial torture)", "liable under the BNS, including Section 120 where hurt is caused to extract a confession"),
# --- 4 NDPS ---------------------------------------------------------------------------------------------
("Bail is severely restricted, sentences can be life imprisonment or death, and even possession of small quantities carries mandatory minimum sentences.", "Bail is restricted in commercial quantity cases, where the minimum sentence is 10 years. A small quantity carries up to 1 year, or a fine up to Rs. 10,000, or both."),
("NDPS offences are non-bailable by default. Bail is governed by Section 37 NDPS which creates a double presumption making bail extraordinarily difficult.", "In a commercial quantity case, and in cases under Sections 19, 24 and 27A, Section 37 NDPS sets two extra conditions that make bail difficult."),
("Small Quantity (S.27 — lesser sentence)", "Small quantity (less than)"),
("Commercial Quantity (S.31 — 10yr-Life/Death)", "Commercial quantity (more than); 10 to 20 years"),
("5 g", "2 g", "row:Methamphetamine"), ("250 g", "50 g", "row:Methamphetamine"),
("Quantities at or above commercial threshold trigger Section 37 bail restrictions.", "Quantities above the commercial figure trigger the Section 37 bail conditions."),
("the burden effectively shifts to the accused to show they are unlikely to be guilty. This makes a well-argued bail application at the High Court critically important.", "the court must find reasonable grounds to believe that the accused is not guilty before granting bail."),
("courts have acquitted accused persons on this ground alone.", "its effect depends on the facts of the search."),
("Section 100 BNSS (formerly Section 100 CrPC) requires two independent and respectable witnesses during search and seizure.", "Section 103 BNSS (formerly Section 100 CrPC) requires two or more independent and respectable local witnesses for the search of a place. Section 105 BNSS also requires the search and seizure to be recorded on audio-video."),
("Default bail (Section 479 BNSS): If chargesheet not filed within 60 days (non-bailable) or 90 days, accused has a right to bail regardless of the offence — this is a powerful remedy", "Default bail: the time for the chargesheet is 180 days in commercial quantity cases, and the Special Court can extend it up to one year (Section 36A(4) NDPS). In other cases it is 60 or 90 days (Section 187(3) BNSS)"),
("Default bail under Section 479 BNSS is an indefeasible right. If police fail to file the chargesheet within the statutory deadline (60 or 90 days depending on the offence), bail must be granted even in commercial quantity NDPS cases.", "Default bail must be claimed. If the time has ended without a chargesheet or a valid extension, apply at once and be ready to furnish bail. The right can be lost if the chargesheet is filed before the application is made."),
# --- 5 cybercrime ---------------------------------------------------------------------------------------
("Adv. Akash Chikate holds an LLM in Science & Technology Laws (First Class Distinction) and a Diploma in Cyber Laws — specialisations directly relevant to cybercrime defence matters.", "Adv. Akash R. Chikate holds an LL.M. in Science & Technology Laws and a Diploma in Cyber Laws."),
("S.316 BNS", "Depends on what was done with the access", "exact"),
("S.67 IT Act", "S.67 IT Act, if the content is obscene", "row:Cyber stalking"),
("S.351(3) BNS", "S.78 (stalking), S.351 (threats) BNS", "exact"),
("only if accompanied by a certificate from a responsible official.", "with a certificate under Section 63(4). It has two parts: one from the person in charge of the device and one from an expert."),
("Improperly certified digital evidence is inadmissible — this is a major defence tool in cybercrime cases.", "A missing or defective certificate can be challenged."),
("Was it issued by a responsible official?", "are both parts complete and signed by the right persons?"),
("Challenge any statement recorded under Section 161 BNSS if given without legal advice", "Check any police statement (Section 180 BNSS): it is not to be signed, and a confession to the police cannot be proved against you"),
("can identify flaws in the investigation that are invisible to a non-specialist. Adv. Akash Chikate's LLM in Science & Technology Laws is directly relevant here.", "can identify flaws in the investigation that are invisible in a routine reading of the charge-sheet."),
# --- 6 498A ---------------------------------------------------------------------------------------------
("Any violation of this direction can be challenged in High Court.", "If the direction is not followed, this can be raised before the Magistrate and the High Court."),
("Section 86 BNS — Compounding with Permission", "Settlement — Quashing by the High Court"),
("Unlike the old 498A which was non-compoundable, Section 85/86 BNS allows compounding with the permission of the High Court. If a settlement is reached between parties, this route can lead to quashing of the case entirely.", "Section 85 BNS is not compoundable, just like the old Section 498A IPC. The complaint cannot simply be withdrawn. After a genuine settlement, both sides can ask the Bombay High Court to quash the case under Section 528 BNSS. The court decides whether to allow it."),
("can resolve the underlying dispute and lead to withdrawal or quashing of the complaint.", "can resolve the underlying dispute and support a joint request for quashing."),
("FIR Quashing — Bombay High Court Writ Petition", "FIR Quashing — Bombay High Court"),
("With experienced legal representation, the prospects of a favourable outcome are substantially higher than most accused persons realise at the time of the complaint.", "Acting early — before arrest, and with the documents that support your version — keeps all legal options open."),
# --- 7 POCSO --------------------------------------------------------------------------------------------
("It contains a reversed burden of proof — once penetrative sexual assault is alleged, the accused must prove their innocence. Sentences range from 7 years to life imprisonment, and bail is extremely difficult to obtain.", "Sections 29 and 30 create statutory presumptions against the accused, which apply once the prosecution establishes the foundational facts, and the accused may then rebut them. The punishment depends on the section. It goes up to 3 years for sexual harassment (Section 12) and up to life imprisonment or death for aggravated penetrative sexual assault (Section 6)."),
("Reverse Burden of Proof (Section 29 POCSO)", "Statutory Presumption (Section 29 POCSO)"),
("Once the prosecution establishes that a sexual assault occurred and that the accused had contact with the child, the law presumes the accused is guilty. The accused must then prove their innocence. This is the opposite of the normal presumption of innocence.", "In a prosecution under Sections 3, 5, 7 or 9, the Special Court presumes that the accused committed the offence unless the contrary is proved. The prosecution must first prove the basic facts. The accused can rebut the presumption through cross-examination, documents or defence witnesses."),
("The child is examined only once to minimise trauma.", "The Special Court must ensure that the child is not called repeatedly to give evidence (Section 33(5))."),
("Bail in POCSO cases is extremely difficult. Under Section 31 POCSO, which applies Section 439 CrPC (now Section 483 BNSS) strictly, courts are very reluctant to grant bail. However, bail is not impossible. Courts have granted bail in POCSO cases where:", "POCSO has no special bail bar like Section 37 NDPS. The ordinary bail provisions apply in the Special Court (Section 31), but courts are careful because of the seriousness of the offence. Points that courts may consider include:"),
("The accused is the sole breadwinner and family would face extreme hardship", "Investigation is complete and the chargesheet has been filed"),
("A significant number of POCSO cases arise from family disputes — particularly where a minor child has been coached by one parent to allege offences against a relative of the other parent. The defence must demonstrate the motive and the lack of medical corroboration.", "Some cases arise in the background of a family or custody dispute. If that is the defence, the motive must be shown with material, such as earlier complaints, messages or court papers."),
("Where the medical report does not support the alleged offence, this is a powerful defence argument.", "The report can support or weaken the case, but the absence of injury does not by itself disprove the allegation."),
("Children are examined before a Magistrate under Section 164 BNSS and before the Special Court. Inconsistencies between the initial statement, the 164 BNSS statement, and trial testimony", "The child's statement may be recorded by a Magistrate under Section 183 BNSS (old Section 164 CrPC), and the child gives evidence in the Special Court. Material inconsistencies between these statements"),
("Collect character witnesses — neighbours, employers, community leaders", "Do not share the child's name, photo or any identifying detail with anyone, including on social media (Section 23)"),
("POCSO cases require a specialist criminal lawyer with experience in sexual offence trials, forensic evidence evaluation, and Bombay High Court bail jurisdiction. The reversed burden of proof means that the defence must be", "POCSO cases call for a lawyer familiar with sexual-offence trials, forensic evidence and bail practice in the Special Court and the Bombay High Court. Because of the statutory presumptions, the defence must be"),
# --- 8 choosing a lawyer --------------------------------------------------------------------------------
("or share case numbers you can verify. Adv. Akash Chikate, for example, has 27+ Bombay High Court orders publicly available on indiankanoon.org/search/?formInput=Akash+Chikate.", "or share case numbers you can verify on public databases such as Indian Kanoon or eCourts."),
("Section 164 statement hearings?", "Hearings after the chargesheet?"),
]
_used = set()

def fix(text, row=""):
    for k, f in enumerate(FIXES):
        old, new, how = (f + ("",))[:3]
        if how == "exact" and text.strip() != old: continue
        if how.startswith("row:") and (not row.startswith(how[4:]) or text.strip() != old): continue
        if old in text:
            text = text.replace(old, new); _used.add(k)
    return text

def unused():
    return [FIXES[k][0][:90] for k in range(len(FIXES)) if k not in _used]
