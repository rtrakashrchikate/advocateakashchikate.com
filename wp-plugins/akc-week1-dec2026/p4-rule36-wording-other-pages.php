/**
 * AKC Rule 36 wording: pages snippet 15 and the homepage switch do not reach (Dec 2026, P4).
 * Approved by the owner on 2 Dec 2026 ("yes to all"): office hours instead of 24/7, no "free consultation",
 * no "specialist", "WhatsApp" instead of "WhatsApp Emergency", "Enrolled 2020" instead of "6+ years".
 * Covers /about/, /contact/, the practice-area and case-result archives, location page body text and the 498A guide.
 * Front end only; rewrites exact phrases in the final HTML. Anything not found is left alone. Deactivate to undo.
 */
if ( ! function_exists( 'akc_r36_other_filter' ) ) {
	function akc_r36_other_filter( $html ) {
		if ( ! is_string( $html ) || false === stripos( $html, '</body>' ) ) {
			return $html;
		}
		$plain = array(
			// Practice-area archive cards and CTA.
			'Emergency bail at Sessions Court &amp; Bombay High Court. S.483 BNSS bail applications handled urgently for all offences.'
				=> 'Regular bail at the Sessions Court &amp; Bombay High Court. S.483 BNSS bail applications for all offences.',
			'Pre-arrest protection under S.482 BNSS. Emergency anticipatory bail at the Sessions Court'
				=> 'Pre-arrest protection under S.482 BNSS. Anticipatory bail at the Sessions Court',
			// Case-results archive CTA.
			'Bail emergencies, High Court matters, murder trials, cybercrime — handled personally. First consultation is free.'
				=> 'Bail, High Court matters, murder trials and cybercrime, handled personally.',
			'>Experienced Representation<'               => '>Contact the office<',
			// Buttons.
			'> WhatsApp Emergency</a>'                   => '> WhatsApp</a>',
			'> Emergency WhatsApp</a>'                   => '> WhatsApp</a>',
			// Location page body text.
			'provides specialist legal defence'          => 'provides legal defence',
			'provides specialist cybercrime defence'     => 'provides cybercrime defence',
			'the demand for specialist criminal legal representation' => 'the demand for criminal legal representation',
			'— specialist defence at Sessions Court and High Court' => '— defence at the Sessions Court and High Court',
			'— filed at Sessions Court or Bombay High Court same day in emergencies' => '— filed at the Sessions Court or the Bombay High Court',
			'For urgent matters, WhatsApp or call us directly. We are available for bail emergencies arising from Hadapsar police stations and can appear at the earliest remand hearing.'
				=> 'For arrests and bail matters from Hadapsar police stations, call or WhatsApp the office during office hours (Mon–Sat, 10 AM – 7 PM).',
			'For bail emergencies, contact us on WhatsApp or phone — we can advise you immediately and appear at the earliest possible hearing.'
				=> 'For arrests and bail matters, call or WhatsApp the office during office hours (Mon–Sat, 10 AM – 7 PM).',
			// /about/ (meta, JSON-LD, hero, body, FAQ, CTA).
			'with 6+ years at Bombay High Court &amp; Sessions Court' => 'enrolled in 2020, practising at the Bombay High Court &amp; Sessions Court',
			'with 6+ years at Bombay High Court & Sessions Court'     => 'enrolled in 2020, practising at the Bombay High Court & Sessions Court',
			'Criminal defence attorney in Pune with 6+ years of practice at Bombay High Court.'
				=> 'Criminal defence attorney in Pune, enrolled in December 2020, practising at the Bombay High Court.',
			'Over the course of 6+ years, I have represented' => 'Since enrolling in December 2020, I have represented',
			'Is the first consultation really free?'     => 'How are consultation fees charged?',
			'Yes, the first consultation is free. '      => '',
			' — no obligations.'                         => '.',
			// 498A guide author line.
			' with 6+ years of experience practising at' => ', enrolled in December 2020, practising at',
			// /contact/.
			'Book a confidential consultation. Available for emergencies including bail matters. ' => 'Book a confidential consultation. ',
			'Preferred for quick queries &amp; emergencies' => 'Preferred for quick queries',
			'For urgent criminal matters including bail emergencies — call or WhatsApp immediately. Available outside office hours for critical situations.'
				=> 'For arrest and bail matters, call or WhatsApp the office, Monday to Saturday, 10 AM – 7 PM.',
		);
		$html = str_replace( array_keys( $plain ), array_values( $plain ), $html );

		$html = preg_replace(
			"#Whether it(?:'|&\#8217;|&\#039;)s a bail emergency, a cybercrime notice, or a family dispute — reach out now\. First consultation is free and completely confidential\.#u",
			'Bail, cybercrime notices and family disputes: contact the office to discuss your matter.',
			$html
		);
		$html = preg_replace( '#<p[^>]*>Emergency bail matters: available 24/7</p>\s*#u', '', $html );
		// "First consultation is free" in practice-area FAQs, location body text and guides (P4b).
		// The /legal-fees-consultation/ page is deliberately left unchanged: fee information belongs there.
		if ( false === strpos( $_SERVER['REQUEST_URI'] ?? '', '/legal-fees-consultation' ) ) {
			$html = preg_replace(
				array(
					'#What does the first consultation involve, and what does it cost\?#u',
					'#The first consultation is free and is used to#u',
					'#The first consultation is free\. Fees after that depend#u',
					'#The first consultation is free\. Costs after that depend#u',
					'#The first consultation is free, and a clear quote is given#u',
					'#The first consultation is free and confidential\. ?#u',
					'#The first consultation is free\. ?#u',
					'# ?First consultation is free and confidential\.#u',
					'# ?First consultation is free\.#u',
				),
				array(
					'What does the first consultation involve?',
					'The first consultation is used to',
					'Fees depend',
					'Costs depend',
					'A clear quote is given',
					'',
					'',
					'',
					'',
				),
				$html
			);
		}
		// /about/ badge "6+ Years of Legal Practice" (P4f).
		$html = preg_replace( '#>6\+</div>(\s*<div[^>]*>)Years of Legal Practice<#u', '>2020</div>$1Enrolled<', $html );
		// "Available for bail emergencies" in the anticipatory-bail guide (P4a).
		$html = preg_replace( '#Call or WhatsApp for an immediate consultation (?:—|&\#8212;) available for bail emergencies\.#u', 'Call or WhatsApp the office, Mon–Sat, 10 AM – 7 PM.', $html );
		$html = preg_replace( '#<em([^>]*)>Emergency\?</em> Bail Matter\? Need Immediate Help\?#u', '<em$1>Arrest</em> or bail matter?', $html );
		return $html;
	}
}

add_action( 'template_redirect', function () {
	if ( is_admin() || is_feed() || is_preview() ) {
		return;
	}
	ob_start( 'akc_r36_other_filter' );
}, 0 );

// Second pass on W3 Total Cache's final HTML (some text is written after normal output buffers close).
add_filter( 'w3tc_process_content', function ( $html ) {
	return ( is_admin() || is_feed() ) ? $html : akc_r36_other_filter( $html );
}, 999 );
