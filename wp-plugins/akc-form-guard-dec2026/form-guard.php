// Contact form spam guard (Dec 2026). Rejected messages stay in Flamingo > Spam; no email is sent for them.
if ( ! function_exists( 'akc_fg_reason' ) ) {

function akc_fg_phone_ok( $raw ) {
	$raw = trim( (string) $raw );
	$d   = preg_replace( '/\D/', '', $raw );
	if ( preg_match( '/^(?:0|91|0091)?[6-9]\d{9}$/', $d ) ) { return true; } // Indian mobile
	if ( preg_match( '/^(?:0|91)[1-8]\d{9}$/', $d ) ) { return true; }       // Indian landline with STD code
	// Other countries: needs + or 00, and not +91.
	return (bool) ( preg_match( '/^(?:\+|00)/', $raw ) && ! preg_match( '/^(?:00)?91/', $d ) && strlen( $d ) >= 8 && strlen( $d ) <= 15 );
}

function akc_fg_validate( $result, $tag ) {
	if ( 'akc_phone' === $tag->name ) {
		$v = isset( $_POST['akc_phone'] ) && is_string( $_POST['akc_phone'] ) ? wp_unslash( $_POST['akc_phone'] ) : '';
		if ( '' !== trim( $v ) && ! akc_fg_phone_ok( $v ) ) {
			$result->invalidate( $tag, 'Please enter a valid phone number: 10 digits, or + and the country code if outside India.' );
		}
	}
	return $result;
}
add_filter( 'wpcf7_validate_tel*', 'akc_fg_validate', 20, 2 );
add_filter( 'wpcf7_validate_tel', 'akc_fg_validate', 20, 2 );

function akc_fg_reason() {
	$get = function ( $k ) { return isset( $_POST[ $k ] ) && is_string( $_POST[ $k ] ) ? trim( wp_unslash( $_POST[ $k ] ) ) : ''; };
	if ( '' !== $get( 'akc_hp' ) ) { return 'hidden field filled'; }
	if ( ! preg_match( '/^h(\d{1,6})$/', $get( 'akc_hs' ), $m ) || (int) $m[1] < 3 ) { return 'no sign of a person typing'; }
	$name = $get( 'akc_name' );
	$msg  = $get( 'akc_message' );
	if ( preg_match( '#https?://|www\.|\[url|<a\s#i', $name . ' ' . $msg ) ) { return 'link in message'; }
	if ( preg_match( '/[\p{Cyrillic}\p{Han}\p{Hangul}\p{Thai}]/u', $name . $msg ) ) { return 'foreign script'; }
	if ( strlen( $msg ) > 40 ) {
		global $wpdb;
		$n = (int) $wpdb->get_var( $wpdb->prepare( "SELECT COUNT(*) FROM {$wpdb->postmeta} WHERE meta_key = '_field_akc_message' AND meta_value = %s", $msg ) );
		if ( $n >= 2 ) { return 'same message sent repeatedly'; }
	}
	$ip  = isset( $_SERVER['REMOTE_ADDR'] ) ? $_SERVER['REMOTE_ADDR'] : '';
	$key = 'akc_fg_' . md5( $ip . wp_salt() );
	$c   = (int) get_transient( $key ) + 1;
	set_transient( $key, $c, HOUR_IN_SECONDS );
	return $c > 5 ? 'too many from one address' : '';
}

add_filter( 'wpcf7_spam', function ( $spam, $submission = null ) {
	if ( $spam ) { return $spam; }
	$form = $submission ? $submission->get_contact_form() : null;
	if ( $form && 2561 !== (int) $form->id() ) { return true; } // old unused forms 8 and 62 must not send mail
	$why = akc_fg_reason();
	if ( '' === $why ) { return $spam; }
	if ( $submission ) { $submission->add_spam_log( array( 'agent' => 'akc-form-guard', 'reason' => $why ) ); }
	return true;
}, 20, 2 );

add_filter( 'wpcf7_display_message', function ( $message, $status ) {
	return 'spam' === $status ? 'Your message could not be sent. Please call 84119 82241 or WhatsApp 86984 00302.' : $message;
}, 20, 2 );

add_filter( 'wpcf7_form_elements', function ( $html ) {
	return $html . '<div aria-hidden="true" style="position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden"><input type="text" name="akc_hp" value="" tabindex="-1" autocomplete="off"></div><input type="hidden" name="akc_hs" value="">';
}, 50 );

add_action( 'wp_footer', function () {
	?>
<script id="akc-form-guard">(function(){var t=Date.now(),s=0;function mark(e){if(e&&e.isTrusted===false)return;s=1;fill();}function fill(){if(!s)return;var v='h'+Math.min(999999,Math.round((Date.now()-t)/1000));document.querySelectorAll('input[name="akc_hs"]').forEach(function(i){i.value=v;});}['pointerdown','touchstart','keydown','input'].forEach(function(n){document.addEventListener(n,mark,{passive:true,capture:true});});document.addEventListener('submit',fill,true);document.addEventListener('wpcf7reset',fill);})();</script>
	<?php
}, 99 );

}
