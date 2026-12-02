/**
 * AKC practice-areas FAQ fix (Dec 2026, P1).
 * The theme's /practice-areas/ archive FAQ said that after anticipatory bail "you cannot be arrested
 * without prior notice to your lawyer". That is not the law. Section 482(3) BNSS: if the person is later
 * arrested on that accusation and is prepared to give bail, he shall be released on bail.
 * Scope: practice_area archive only. Deactivate to undo.
 */
add_action( 'template_redirect', function () {
	if ( is_admin() || is_feed() || is_preview() || ! is_post_type_archive( 'practice_area' ) ) {
		return;
	}
	ob_start( function ( $html ) {
		if ( ! is_string( $html ) ) {
			return $html;
		}
		return str_replace(
			'If anticipatory bail is granted, you cannot be arrested without prior notice to your lawyer.',
			'If anticipatory bail is granted and you are later arrested on that accusation, the police must release you on bail on the terms the court has set (Section 482(3) BNSS).',
			$html
		);
	} );
}, 26 );
