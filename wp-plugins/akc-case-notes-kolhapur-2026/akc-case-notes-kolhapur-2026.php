<?php
/**
 * AKC case notes: Kolhapur circuit bench ABA orders (Aug/Sep 2026). One-time insert.
 * Source: public orders on Indian Kanoon (ABA 476/2026, ABA 497/2026). Client names omitted.
 */
add_action( 'init', function () {
	if ( get_option( 'akc_cases_kolhapur_2026' ) ) return;
	$cases = [
		[
			'title'     => 'Anticipatory Bail Granted: Obstructing a Public Servant, Section 132 BNS | Bombay High Court (Kolhapur Bench) 2026',
			'slug'      => 'anticipatory-bail-section-132-bns-public-servant-bhc-kolhapur-2026',
			'court'     => 'Bombay High Court, Circuit Bench at Kolhapur',
			'bench'     => 'Justice Ashwin D. Bhobe',
			'date'      => 'August 2026',
			'date_sort' => '2026-08',
			'section'   => 'BNS 132, 351(2), 351(3), 3(5) + BNSS S.482',
			'result'    => 'Anticipatory Bail Granted',
			'summary'   => 'The applicant, shown as Accused No. 1, apprehended arrest in a Phaltan City Police Station (Satara) crime. The doctor on duty at a hospital OPD complained that five persons entered the OPD, took away papers and obstructed him in his official duties. Adv. Akash Chikate took the Court through the FIR: the only allegation against the applicant was that he demanded the mobile number of the informant\'s senior officer and said the informant would face consequences if he did not cooperate. The Court recorded that there were no other allegations which, on the face of it, showed that the applicant obstructed the informant in discharging his official duties, and held that custodial interrogation was not required. Anticipatory bail granted on a P.R. bond of Rs. 25,000 with two sureties, with directions to report to the Investigating Officer on two fixed dates and to cooperate with the investigation.',
			'argument'  => 'The FIR, read as it stands, attributes only a demand for a phone number and a verbal threat to the applicant; nothing in it shows that he obstructed the informant in his official duty, so custodial interrogation serves no purpose.',
			'seo_title' => 'Anticipatory Bail, Section 132 BNS | Bombay HC Kolhapur Bench 2026',
			'seo_desc'  => 'Bombay High Court (Kolhapur bench) granted anticipatory bail in a Section 132 BNS case from Phaltan: the FIR showed no act of obstructing the public servant.',
		],
		[
			'title'     => 'Anticipatory Bail Granted: Witness Later Made an Accused, Parity with Co-Accused | Bombay High Court (Kolhapur Bench) 2026',
			'slug'      => 'anticipatory-bail-witness-made-accused-parity-bhc-kolhapur-2026',
			'court'     => 'Bombay High Court, Circuit Bench at Kolhapur',
			'bench'     => 'Justice Ashwin D. Bhobe',
			'date'      => 'September 2026',
			'date_sort' => '2026-09',
			'section'   => 'BNS 132, 351(2), 351(3), 3(5) + BNSS S.482',
			'result'    => 'Anticipatory Bail Granted',
			'summary'   => 'In the same Phaltan City crime, the second applicant had first been referred to as a witness and was later made an accused. Adv. Akash Chikate, appearing through video conference, submitted that the FIR said no more than that the applicant was one of the persons accompanying Accused No. 1, attributed no overt act to him, and that Accused No. 1 had already been granted bail. The prosecution replied that the applicant was present throughout with the co-accused who threatened the informant. The Court found that the FIR alleged he accompanied the others and acted arrogantly, but that the record did not prima facie indicate that he obstructed the informant. Considering the nature of the allegations and the bail already granted to Accused No. 1, the Court held that custodial interrogation was not required. Anticipatory bail granted on a P.R. bond of Rs. 50,000 with directions to report to the Investigating Officer on three fixed dates.',
			'argument'  => 'No overt act attributed; mere presence with the main accused; the applicant was first a witness and was added as an accused only later; parity with Accused No. 1, who was already on bail.',
			'seo_title' => 'Anticipatory Bail: Witness Made Accused, Parity | Bombay HC 2026',
			'seo_desc'  => 'Bombay High Court (Kolhapur bench) granted anticipatory bail to a man first shown as a witness and later made an accused: no overt act, parity with Accused No. 1.',
		],
	];
	foreach ( $cases as $c ) {
		if ( get_page_by_path( $c['slug'], OBJECT, 'case_result' ) ) continue;
		$id = wp_insert_post( [
			'post_title'   => $c['title'],
			'post_name'    => $c['slug'],
			'post_content' => '',
			'post_status'  => 'publish',
			'post_type'    => 'case_result',
		] );
		if ( is_wp_error( $id ) || ! $id ) continue;
		foreach ( [ 'court', 'bench', 'date', 'date_sort', 'section', 'result', 'summary', 'argument' ] as $k ) {
			update_post_meta( $id, 'akc_cr_' . $k, $c[ $k ] );
		}
		update_post_meta( $id, 'akc_cr_result_type', 'success' );
		update_post_meta( $id, 'rank_math_title', $c['seo_title'] );
		update_post_meta( $id, 'rank_math_description', $c['seo_desc'] );
		update_post_meta( $id, 'rank_math_focus_keyword', 'anticipatory bail' );
	}
	update_option( 'akc_cases_kolhapur_2026', time() );
}, 20 );
