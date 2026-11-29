<?php
/**
 * AKC case notes, Nov 2026 batch 2 (one-time). Inserts two new case notes from public
 * orders (Aurangabad ABA 1779/2026; surety reduction IA 854/2026) and corrects the
 * fields of the Fursungi Atrocities Act note to match its order (S.14A appeal).
 */
add_action( 'init', function () {
	if ( get_option( 'akc_cases_batch2_2026' ) ) return;
	$cases = [
		[
			'title'     => 'Interim Protection from Arrest: Signed the Sale Deed Only as Adjoining Landowner | Bombay High Court (Aurangabad Bench) 2026',
			'slug'      => 'interim-protection-cheating-sale-deed-adjoining-owner-bhc-aurangabad-2026',
			'court'     => 'Bombay High Court, Bench at Aurangabad',
			'bench'     => 'Justice R. M. Joshi',
			'date'      => 'September 2026',
			'date_sort' => '2026-09',
			'section'   => 'BNS 316(2), 318(4), 3(5) + BNSS S.482',
			'result'    => 'Interim Protection from Arrest',
			'summary'   => 'A property sale led to a cheating and criminal breach of trust FIR at Kandhar Police Station, District Nanded, alleging that the sale consideration was not paid to the informant. Two applicants sought anticipatory bail. Adv. Akash Chikate asked for notice only as to the second applicant and pressed for protection of the first. He drew the Court\'s attention to the sale deed: the first applicant was not the purchaser, there was no allegation that he had to pay the informant, and he had signed the deed only as the owner of the adjoining land. The prosecution opposed relief, relying on the relationship between the two applicants and alleging collusion. On a prima facie reading of the sale deed, the Court held that the first applicant was not the purchaser and was a party only because he owned the neighbouring land, and that his liberty deserved protection until the prosecution was heard. Notice was issued, and the Court directed that in the event of arrest he be released on a P.R. bond of Rs. 15,000 with one surety till the next date.',
			'argument'  => 'The sale deed itself shows the applicant was not the purchaser and signed only as the adjoining landowner; no allegation that he owed or received the consideration.',
			'seo_title' => 'Interim Protection, Cheating Case Sale Deed | Bombay HC Aurangabad 2026',
			'seo_desc'  => 'Bombay High Court (Aurangabad bench) protected an applicant from arrest in a Nanded cheating FIR: he signed the sale deed only as the adjoining landowner, not as buyer.',
			'focus'     => 'anticipatory bail cheating case',
		],
		[
			'title'     => 'Bail Surety Reduced for a Prisoner Who Could Not Arrange One | Bombay High Court DB 2026',
			'slug'      => 'bail-surety-reduced-unable-to-furnish-surety-bhc-db-2026',
			'court'     => 'Bombay High Court',
			'bench'     => 'Bharati Dangre & Manjusha Deshpande, JJ.',
			'date'      => 'August 2026',
			'date_sort' => '2026-08',
			'section'   => 'Bail conditions; Supreme Court SMWP (Crl.) No. 4 of 2021',
			'result'    => 'Surety Reduced, Release Directed',
			'summary'   => 'In September 2025 the High Court suspended the applicant\'s life sentence and granted bail pending his appeal, on a bond and surety of Rs. 25,000. Ten months later he was still in jail because he could not arrange a surety. The matter came back before the Division Bench. Following the Supreme Court\'s directions in SMWP (Criminal) No. 4 of 2021 on prisoners who stay in custody despite being granted bail, the Court had the APP follow the prescribed procedure. The District Legal Services Authority, Pune obtained his application, the District Probation Officer prepared a socio-economic status report, and the Empowered Committee concluded that he was genuinely unable to furnish the surety. On that report the Court reduced the bail bond and surety from Rs. 25,000 to Rs. 10,000 and permitted his release, on the condition that he furnishes it within four weeks of release; all other bail conditions stayed unchanged. If the bond is not furnished in time, the trial Court is to take up the matter on its own and may direct that he be taken back into custody. Adv. Tanmay Kate, instructed by Adv. A. R. Chikate, appeared for the applicant.',
			'argument'  => 'Bail already granted should not be defeated by poverty: where the prisoner genuinely cannot arrange the surety, the amount can be reduced under the Supreme Court\'s directions.',
			'seo_title' => 'Bail Surety Reduced, Unable to Furnish Surety | Bombay HC 2026',
			'seo_desc'  => 'Granted bail but still in jail because no surety? Bombay High Court cut the surety from Rs 25,000 to Rs 10,000 on a DLSA socio-economic report and ordered release.',
			'focus'     => 'bail surety not available',
		],
	];
	foreach ( $cases as $c ) {
		if ( get_page_by_path( $c['slug'], OBJECT, 'case_result' ) ) continue;
		$id = wp_insert_post( [ 'post_title' => $c['title'], 'post_name' => $c['slug'], 'post_content' => '', 'post_status' => 'publish', 'post_type' => 'case_result' ] );
		if ( is_wp_error( $id ) || ! $id ) continue;
		foreach ( [ 'court', 'bench', 'date', 'date_sort', 'section', 'result', 'summary', 'argument' ] as $k ) update_post_meta( $id, 'akc_cr_' . $k, $c[ $k ] );
		update_post_meta( $id, 'akc_cr_result_type', 'success' );
		update_post_meta( $id, 'rank_math_title', $c['seo_title'] );
		update_post_meta( $id, 'rank_math_description', $c['seo_desc'] );
		update_post_meta( $id, 'rank_math_focus_keyword', $c['focus'] );
	}
	$s = get_page_by_path( 'anticipatory-bail-sc-st-act-bhc-2025-sayyed', OBJECT, 'case_result' );
	if ( $s ) {
		update_post_meta( $s->ID, 'akc_cr_section', 'SC/ST Atrocities Act, Section 14A Appeal' );
		update_post_meta( $s->ID, 'akc_cr_result', 'Protection from Arrest Granted (Pending Appeal)' );
		update_post_meta( $s->ID, 'akc_cr_summary', 'The appellant apprehended arrest in an Atrocities Act case registered at Fursungi Police Station, Pune, arising from a dispute at a PMC garbage unloading point. He appealed to the High Court under Section 14A of the Act. The Court noted that his name was not mentioned in the FIR at all and that the allegations of caste abuse were made in chorus. It was also submitted that the first informant is a history-sheeter against whom MCOCA has been applied; the prosecution sought time to take instructions on that. The Court directed that, in the event of arrest, the appellant be released on bail on a P.R. bond of Rs. 25,000, and that this protection remain in force until the appeal is finally decided.' );
		update_post_meta( $s->ID, 'akc_cr_argument', 'Appellant not named in the FIR; caste-abuse allegations general and made in chorus; the first informant\'s own criminal record bears on whether the complaint is genuine.' );
		update_post_meta( $s->ID, 'rank_math_title', 'Protection from Arrest, SC/ST Act Section 14A Appeal | Bombay HC 2025' );
		update_post_meta( $s->ID, 'rank_math_description', 'Bombay High Court protected the appellant from arrest pending a Section 14A Atrocities Act appeal: not named in the FIR, caste-abuse allegations made in chorus.' );
	}
	update_option( 'akc_cases_batch2_2026', time() );
}, 20 );
