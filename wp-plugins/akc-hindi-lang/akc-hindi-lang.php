<?php
/**
 * AKC Hindi page language: these Hindi posts were being marked lang="mr-IN" (Marathi).
 * Sets lang="hi-IN" on them. Add more post IDs to the list as new Hindi posts go live.
 */
add_filter( 'language_attributes', function ( $output ) {
	if ( ! is_singular() ) return $output;
	$hindi = [ 2984, 3202, 3325, 3334 ]; // 3325 = 109 BNS Hindi, 3334 = 318 BNS Hindi (added 9 Dec 2026)
	if ( ! in_array( (int) get_queried_object_id(), $hindi, true ) ) return $output;
	return preg_replace( '/lang="[^"]*"/', 'lang="hi-IN"', $output );
}, 99 );


/* hreflang pairs: English page <-> Hindi version (same topic). Tells Google which to show to whom. */
add_action( 'wp_head', function () {
	if ( ! is_singular() ) return;
	$pairs = [
		[ 'en' => 2710, 'hi' => 2923 ], // Section 103 BNS murder
		[ 'en' => 2913, 'hi' => 3202 ], // bank account freeze
		[ 'en' => 3324, 'hi' => 3325 ], // Section 109 BNS attempt to murder (9 Dec 2026)
		[ 'en' => 3333, 'hi' => 3334 ], // Section 318 BNS cheating (9 Dec 2026)
	];
	$id = (int) get_queried_object_id();
	foreach ( $pairs as $p ) {
		if ( $id !== $p['en'] && $id !== $p['hi'] ) continue;
		$en = get_permalink( $p['en'] ); $hi = get_permalink( $p['hi'] );
		if ( ! $en || ! $hi ) return;
		echo '<link rel="alternate" hreflang="en-IN" href="' . esc_url( $en ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="hi-IN" href="' . esc_url( $hi ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( $en ) . '" />' . "\n";
		return;
	}
}, 5 );


/* hreflang pairs: English page <-> Marathi version, for pairs whose English page changed
   when posts were merged on 3 Dec 2026 (the original Marathi pairing no longer finds them). */
add_action( 'wp_head', function () {
	if ( ! is_singular() ) return;
	$pairs = [
		[ 'en' => 3295, 'mr' => 2940 ], // default bail, Section 187 BNSS
		[ 'en' => 3285, 'mr' => 2928 ], // FIR quashing
	];
	$id = (int) get_queried_object_id();
	foreach ( $pairs as $p ) {
		if ( $id !== $p['en'] && $id !== $p['mr'] ) continue;
		$en = get_permalink( $p['en'] ); $mr = get_permalink( $p['mr'] );
		if ( ! $en || ! $mr ) return;
		echo '<link rel="alternate" hreflang="en-IN" href="' . esc_url( $en ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="mr-IN" href="' . esc_url( $mr ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( $en ) . '" />' . "\n";
		return;
	}
}, 5 );
