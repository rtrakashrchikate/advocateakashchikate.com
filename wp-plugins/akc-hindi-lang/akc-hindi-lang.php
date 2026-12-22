<?php
/**
 * AKC Hindi page language: these Hindi posts were being marked lang="mr-IN" (Marathi).
 * Sets lang="hi-IN" on them. Add more post IDs to the list as new Hindi posts go live.
 */
add_filter( 'language_attributes', function ( $output ) {
	if ( ! is_singular() ) return $output;
	$hindi = [ 2984, 3202, 3325, 3334, 3410, 3425, 3430, 3434, 3438, 3442, 3446, 3487, 3489, 3548 ]; // 3325 = 109 BNS Hindi, 3334 = 318 BNS Hindi (added 9 Dec 2026); 3410 = MCOCA Hindi, 3425 = Section 528 BNSS Hindi (10 Dec 2026); 3430/3434/3438/3442/3446 = BNS 351/352/115(2)/316/308 Hindi (10 Dec 2026); 3487 = FIR check Hindi, 3489 = police custody Hindi (21 Dec 2026)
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
		[ 'en' => 3069, 'hi' => 3425 ], // Section 528 BNSS / 482 CrPC (10 Dec 2026)
		[ 'en' => 3428, 'hi' => 3430 ], // BNS 351 (10 Dec 2026)
		[ 'en' => 3432, 'hi' => 3434 ], // BNS 352
		[ 'en' => 3436, 'hi' => 3438 ], // BNS 115(2)
		[ 'en' => 3440, 'hi' => 3442 ], // BNS 316
		[ 'en' => 3444, 'hi' => 3446 ], // BNS 308
		[ 'en' => 3547, 'hi' => 3548 ], // BNS 85 / 498A (22 Dec 2026)
		[ 'en' => 2916, 'hi' => 3487 ], // how to check FIR (21 Dec 2026)
		[ 'en' => 2904, 'hi' => 3489 ], // police custody / PCR MCR (21 Dec 2026)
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
		[ 'en' => 2571, 'mr' => 2930 ], // 498A: English post 2588 merged into practice page 2571 (10 Dec 2026)
		[ 'en' => 3475, 'mr' => 3476 ], // ACB trap case guide (20 Dec 2026)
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


/* MCOCA trio (10 Dec 2026): English 2595, Marathi 2934, Hindi 3410.
   2595 and 2934 already print en-IN, mr-IN and x-default via the older Marathi pairing,
   so on those two pages only the hi-IN line is added. The Hindi page prints all four. */
add_action( 'wp_head', function () {
	if ( ! is_singular() ) return;
	$en_id = 2595; $mr_id = 2934; $hi_id = 3410;
	$id = (int) get_queried_object_id();
	if ( ! in_array( $id, [ $en_id, $mr_id, $hi_id ], true ) ) return;
	$en = get_permalink( $en_id ); $mr = get_permalink( $mr_id ); $hi = get_permalink( $hi_id );
	if ( ! $en || ! $mr || ! $hi ) return;
	if ( $id === $hi_id ) {
		echo '<link rel="alternate" hreflang="en-IN" href="' . esc_url( $en ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="mr-IN" href="' . esc_url( $mr ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( $en ) . '" />' . "\n";
	}
	echo '<link rel="alternate" hreflang="hi-IN" href="' . esc_url( $hi ) . '" />' . "\n";
}, 5 );
