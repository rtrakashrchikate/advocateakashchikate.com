<?php
// Live copy of Code Snippet 7 "AKC Audit Fixes 1.4 (snippet edition)", as of 30 Nov 2026.
if ( ! function_exists( 'akc_af_related_map' ) ) {
defined( 'AKC_AF_OLD_SLUG' ) || define( 'AKC_AF_OLD_SLUG', 'dhangekar-gets-anticipatory-bail-pune-court' );
defined( 'AKC_AF_NEW_SLUG' ) || define( 'AKC_AF_NEW_SLUG', 'how-to-get-anticipatory-bail-pune' );
defined( 'AKC_AF_GBP_CID' ) || define( 'AKC_AF_GBP_CID', '2771672946981232004' );

function akc_af_meta_map() {
    return [
        '/bar-council-compliance/' => [ null, 'Bar Council of India compliance statement for advocateakashchikate.com: enrolment details, the purpose of this website and how information is provided.' ],
        '/disclaimer/' => [ null, 'Disclaimer for advocateakashchikate.com: information on this website is general legal information, not legal advice, and creates no client relationship.' ],
        '/privacy/' => [ null, 'How advocateakashchikate.com collects, uses and protects information you share through calls, WhatsApp, forms and analytics, and your choices.' ],
    ];
}

add_action( 'wp_head', function() {
    global $wp_filter;
    if ( ! is_front_page() || empty( $wp_filter['wp_head']->callbacks[99] ) ) return;

    foreach ( $wp_filter['wp_head']->callbacks[99] as $cb ) {
        if ( ! ( $cb['function'] instanceof Closure ) ) continue;
        $ref  = new ReflectionFunction( $cb['function'] );
        $file = wp_normalize_path( (string) $ref->getFileName() );
        if ( substr( $file, -strlen( '/themes/akashchikate/functions.php' ) ) !== '/themes/akashchikate/functions.php' ) continue;

        $lines = @file( $ref->getFileName() );
        if ( ! $lines ) continue;
        $src = implode( '', array_slice( $lines, $ref->getStartLine() - 1, $ref->getEndLine() - $ref->getStartLine() + 1 ) );
        if ( strpos( $src, 'og:image' ) !== false ) {
            remove_action( 'wp_head', $cb['function'], 99 );
        }
    }
}, 0 );

add_filter( 'rank_math/sitemap/entry', function( $url, $type, $object ) {
    if ( is_array( $url ) && ! empty( $url['loc'] ) ) {
        $path = trailingslashit( (string) wp_parse_url( $url['loc'], PHP_URL_PATH ) );
        if ( strpos( $path, '/' . AKC_AF_OLD_SLUG ) !== false || akc_af_is_free_guide( $path ) ) return false;
    }
    return $url;
}, 10, 3 );

add_filter( 'the_content', function( $content ) {
    if ( strpos( $content, AKC_AF_OLD_SLUG ) === false ) return $content;
    return str_replace( '/' . AKC_AF_OLD_SLUG . '/', '/' . AKC_AF_NEW_SLUG . '/', $content );
}, 20 );

function akc_af_related_map() {
    return [
        'anticipatory-bail' => [
            'orders' => [ 'interim-protection-cheating-sale-deed-adjoining-owner-bhc-aurangabad-2026', 'anticipatory-bail-witness-made-accused-parity-bhc-kolhapur-2026', 'anticipatory-bail-section-132-bns-public-servant-bhc-kolhapur-2026', 'anticipatory-bail-sc-st-act-bhc-2025-sayyed', 'interim-protection-eow-financial-fraud-bhc-2025' ],
            'guides' => [ 'how-to-get-anticipatory-bail-pune', 'bombay-high-court-lawyer-pune' ],
        ],
        'bail-application' => [
            'orders' => [ 'attempt-murder-arms-act-bail-bhc-2025', 'child-trafficking-bail-section-370-bhc-2025', 'murder-bail-granted-after-4-years-bhc-2025', 'bail-surety-reduced-unable-to-furnish-surety-bhc-db-2026' ],
            'guides' => [ 'bombay-high-court-lawyer-pune' ],
        ],
        'criminal-appeals-suspension-of-sentence' => [
            'orders' => [ 'murder-sentence-suspended-bail-bhc-db-2025-jamdade', 'bail-surety-reduced-unable-to-furnish-surety-bhc-db-2026', 'murder-conviction-bail-women-co-accused-bhc-db-2025', 'murder-conviction-bail-rejected-bhc-db-2025', 'murder-conviction-altered-304-sentence-reduced-bhc-db-2025', 'pocso-conviction-bail-pending-appeal-bhc-2025' ],
            'guides' => [ 'bombay-high-court-lawyer-pune' ],
        ],
        'sessions-trial-defence' => [
            'orders' => [ 'murder-conviction-altered-304-sentence-reduced-bhc-db-2025', 'murder-bail-granted-after-4-years-bhc-2025' ],
            'guides' => [],
        ],
        'criminal-defence' => [
            'orders' => [ 'attempt-murder-arms-act-bail-bhc-2025', 'murder-bail-granted-after-4-years-bhc-2025', 'mcoca-proclamation-stayed-bhc-2025' ],
            'guides' => [ 'bombay-high-court-lawyer-pune' ],
        ],
        'fir-quashing' => [
            'orders' => [ 'interim-protection-eow-financial-fraud-bhc-2025' ],
            'guides' => [ 'bombay-high-court-lawyer-pune' ],
        ],
        'sc-st-atrocities-act-defence' => [
            'orders' => [ 'anticipatory-bail-sc-st-act-bhc-2025-sayyed' ],
            'guides' => [],
        ],
        'eow-financial-crimes-defence' => [
            'orders' => [ 'interim-protection-eow-financial-fraud-bhc-2025' ],
            'guides' => [],
        ],
        'mcoca-defence' => [
            'orders' => [ 'mcoca-proclamation-stayed-bhc-2025' ],
            'guides' => [],
        ],
        'pocso-defence' => [
            'orders' => [ 'pocso-conviction-bail-pending-appeal-bhc-2025' ],
            'guides' => [],
        ],
        'cyber-it-law' => [
            'orders' => [],
            'guides' => [ 'bank-account-frozen-cyber-police-maharashtra', 'police-notice-whatsapp-how-to-verify-digital-arrest-scam' ],
        ],
        'police-notice-section-35-bnss' => [
            'orders' => [],
            'guides' => [ 'police-notice-whatsapp-how-to-verify-digital-arrest-scam' ],
        ],
        'cheque-bounce-ni-act' => [
            'orders' => [],
            'guides' => [ 'cheque-bounce-ni-act-pune' ],
        ],
    ];
}

function akc_af_find( $slug, $types ) {
    $p = get_page_by_path( $slug, OBJECT, $types );
    return ( $p && 'publish' === $p->post_status ) ? $p : null;
}

function akc_af_link_list( $heading, $posts ) {
    if ( ! $posts ) return '';
    $html = '<h3>' . esc_html( $heading ) . '</h3><ul>';
    foreach ( $posts as $p ) {
        $html .= '<li><a href="' . esc_url( get_permalink( $p ) ) . '">' . esc_html( get_the_title( $p ) ) . '</a></li>';
    }
    return $html . '</ul>';
}

function akc_af_hub_link() {
    $url = get_post_type_archive_link( 'case_result' );
    return $url ? '<p class="akc-related-hub"><a href="' . esc_url( $url ) . '">All reported orders &rarr;</a></p>' : '';
}

add_filter( 'the_content', function( $content ) {
    if ( ! is_singular( [ 'practice_area', 'case_result' ] ) || ! in_the_loop() || ! is_main_query() ) return $content;

    $map  = akc_af_related_map();
    $slug = get_post_field( 'post_name', get_the_ID() );
    $html = '';

    if ( is_singular( 'practice_area' ) ) {
        if ( empty( $map[ $slug ] ) ) return $content;
        $orders = array_filter( array_map( function( $s ) { return akc_af_find( $s, 'case_result' ); }, $map[ $slug ]['orders'] ) );
        $guides = array_filter( array_map( function( $s ) { return akc_af_find( $s, [ 'post', 'page' ] ); }, $map[ $slug ]['guides'] ) );
        $html  .= akc_af_link_list( 'Related reported orders', $orders );
        $html  .= akc_af_link_list( 'Related guides', $guides );
        if ( $orders && ( $hub = akc_af_hub_link() ) ) $html .= $hub;
    } else {
        $areas = [];
        foreach ( $map as $pa => $rel ) {
            if ( in_array( $slug, $rel['orders'], true ) && ( $p = akc_af_find( $pa, 'practice_area' ) ) ) $areas[] = $p;
        }
        $html .= akc_af_link_list( 'Related practice areas', $areas );
        if ( $hub = akc_af_hub_link() ) $html .= $hub;
    }

    if ( ! $html ) return $content;
    return $content . '<aside class="akc-related" aria-label="Related pages">' . $html . '</aside>';
}, 30 );

add_action( 'wp_head', function() {
    if ( ! is_singular( [ 'practice_area', 'case_result' ] ) ) return;
    echo '<style id="akc-related-css">'
        . '.akc-related{margin-top:2.5rem;padding:1.5rem 1.75rem;border:1px solid #e5e7eb;border-left:4px solid var(--gold,#c9a030);border-radius:8px;background:#fafaf7}'
        . '.akc-related h3{font-size:1.05rem;color:var(--navy,#0d1b3e);margin:0 0 .6rem}'
        . '.akc-related h3:not(:first-child){margin-top:1.25rem}'
        . '.akc-related ul{margin:0;padding-left:1.1rem}'
        . '.akc-related li{margin:.35rem 0}'
        . '.akc-related a{color:var(--navy,#0d1b3e);text-decoration:underline;text-decoration-color:var(--gold,#c9a030);text-underline-offset:3px;display:inline-block;padding:2px 0}'
        . '.akc-related-hub{margin:1rem 0 0;font-weight:600}'
        . '</style>' . "\n";
}, 20 );

function akc_af_meta_override( $i ) {
    static $map = null;
    if ( null === $map ) $map = akc_af_meta_map();
    if ( is_admin() || ! is_array( $map ) ) return null;

    $path = wp_parse_url( isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '/', PHP_URL_PATH );
    $path = trailingslashit( '/' . ltrim( (string) $path, '/' ) );
    return $map[ $path ][ $i ] ?? null;
}

foreach ( [ 'rank_math/frontend/description', 'rank_math/opengraph/facebook/og_description', 'rank_math/opengraph/twitter/twitter_description' ] as $akc_af_hook ) {
    add_filter( $akc_af_hook, function( $v ) { return $v ? $v : ( akc_af_meta_override( 1 ) ?? $v ); }, 20 );
}

function akc_af_is_free_guide( $path ) {
    return (bool) preg_match( '#^/free-[a-z0-9-]+-(?:guide|checklist)/$#', $path );
}

add_filter( 'rank_math/frontend/robots', function( $robots ) {
    $path = wp_parse_url( isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '/', PHP_URL_PATH );
    if ( is_array( $robots ) && akc_af_is_free_guide( trailingslashit( '/' . ltrim( (string) $path, '/' ) ) ) ) {
        $robots['index']  = 'noindex';
        $robots['follow'] = 'follow';
    }
    return $robots;
}, 20 );

add_action( 'template_redirect', function() {
    if ( ! is_404() ) return;
    $legacy = [
        'index.html'    => '/',
        'about.html'    => '/about/',
        'services.html' => '/practice-areas/',
        'contact.html'  => '/contact/',
        'blog.html'     => '/blog/',
    ];
    $path = strtolower( trim( (string) wp_parse_url( isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '', PHP_URL_PATH ), '/' ) );
    if ( isset( $legacy[ $path ] ) ) {
        wp_safe_redirect( home_url( $legacy[ $path ] ), 301, 'AKC Audit Fixes' );
        exit;
    }
}, 1 );

add_filter( 'robots_txt', function( $output ) {
    return str_replace( home_url( '/sitemap.xml' ), home_url( '/sitemap_index.xml' ), $output );
}, 9999 );

add_action( 'wp_head', function() {
    echo '<style id="akc-tap-css">'
        . 'body .footer-links a,body .footer-contact-item a{min-height:26px;align-items:center}'
        . 'body .footer-bottom-links a,body .akc-bci-actions a{display:inline-block;padding-top:3px;padding-bottom:3px}'
        . '</style>' . "\n";
}, 20 );

add_action( 'template_redirect', function() {
    if ( is_admin() || is_feed() || wp_doing_ajax() ) return;
    ob_start( 'akc_af_gbp_output' );
} );

function akc_af_gbp_output( $html ) {
    $orig = $html;
    $html = preg_replace(
        '#"latitude":"?18\.530(?:8|79+)\d*"?,"longitude":"?73\.847(?:5|49+)\d*"?#',
        '"latitude":18.528302,"longitude":73.849788',
        $html
    );
    if ( null === $html ) return $orig;
    if ( ! is_page( 'contact' ) ) return $html;

    $embed = 'https://www.google.com/maps/embed?origin=mfe&pb=!1m3!3m2!1m1!4s' . AKC_AF_GBP_CID . '!3m1!1sen!5m1!1sen';
    $html  = preg_replace(
        '#https://www\.google\.com/maps/embed\?pb=[^"\']*Shivajinagar[^"\']*#',
        esc_url( $embed ),
        $html
    );
    if ( null === $html ) return $orig;
    return str_replace(
        'https://maps.google.com/?q=Ekbote+Complex+Shivajinagar+Pune',
        esc_url( 'https://www.google.com/maps?cid=' . AKC_AF_GBP_CID ),
        $html
    );
}

add_action( 'init', function() {
    if ( get_option( 'akc_af_og_set' ) ) return;
    $opts = get_option( 'rank-math-options-titles', [] );
    if ( is_array( $opts ) && empty( $opts['open_graph_image'] ) ) {
        $opts['open_graph_image']    = 'https://advocateakashchikate.com/wp-content/uploads/2026/11/akash-chikate-cover-supreme-court.jpg';
        $opts['open_graph_image_id'] = 3005;
        update_option( 'rank-math-options-titles', $opts );
    }
    update_option( 'akc_af_og_set', 1, false );
} );

add_filter( 'the_content', function( $content ) {
    if ( ! is_singular( 'post' ) || ! in_the_loop() || ! is_main_query() ) return $content;
    if ( strpos( $content, '/practice-areas/criminal-defence' ) !== false ) return $content;

    $en = 'For how a criminal case is handled at each stage, from a police notice to appeal, see the practice page: <a href="/practice-areas/criminal-defence/">criminal lawyer in Pune</a>.';
    $hi = 'पुलिस नोटिस से लेकर अपील तक, आपराधिक मामले के हर चरण की जानकारी के लिए देखें: <a href="/practice-areas/criminal-defence/">पुणे में क्रिमिनल वकील</a>।';
    $mr = 'पोलीस नोटीसपासून अपीलपर्यंत, फौजदारी प्रकरणाच्या प्रत्येक टप्प्याची माहिती येथे पाहा: <a href="/practice-areas/criminal-defence/">पुण्यातील फौजदारी वकील</a>.';
    $lines = [
        'mcoca-charges-bail-defence-maharashtra'                => $en,
        'fir-quashing-bombay-high-court-pune'                   => $en,
        'bns-dhara-103-hatya-jamanat-saza-hindi'                => $hi,
        'jamanat-kitne-din-me-milti-hai-kharcha-documents-pune' => $hi,
        'police-kothadi-nyayalayin-kothadi-farak'               => $mr,
    ];
    $slug = (string) get_post_field( 'post_name', get_the_ID() );
    if ( empty( $lines[ $slug ] ) ) return $content;
    return $content . '<p class="akc-cd-link">' . $lines[ $slug ] . '</p>';
}, 28 );

function akc_af_next_step_map() {
    $ab = '/practice-areas/anticipatory-bail/';
    $rb = '/practice-areas/bail-application/';
    $cb = '/practice-areas/cheque-bounce-ni-act/';
    $cc = '/practice-areas/consumer-court/';
    return [
        'how-to-check-fir-registered-against-you-maharashtra' => [ $ab, 'If an FIR has been registered against you and you fear arrest, the usual next step is anticipatory bail. How it works in Pune, which court hears it and what to keep ready: <a href="' . $ab . '">anticipatory bail lawyer in Pune</a>.' ],
        'how-to-get-anticipatory-bail-pune' => [ $ab, 'The full practice page, with the documents checklist, realistic time ranges and reported orders: <a href="' . $ab . '">anticipatory bail lawyer in Pune</a>.' ],
        'eow-economic-offence-wing-pune-summons' => [ $ab, 'If an EOW summons or complaint makes arrest a real possibility, anticipatory bail and interim protection are explained here: <a href="' . $ab . '">anticipatory bail lawyer in Pune</a>.' ],
        'bharosa-cell-498a-counselling-pune' => [ $ab, 'If the matter moves from counselling to an FIR under Section 85 BNS (old 498A), the husband and relatives often apply for anticipatory bail. How that works in Pune: <a href="' . $ab . '">anticipatory bail lawyer in Pune</a>.' ],
        'agrim-jamanat-anticipatory-bail-hindi-pune' => [ $ab, 'पुणे सेशंस कोर्ट या बॉम्बे हाईकोर्ट में अग्रिम ज़मानत (धारा 482 BNSS) की पूरी प्रक्रिया, दस्तावेज़ और समय: <a href="' . $ab . '">पुणे में अग्रिम ज़मानत वकील</a>।' ],
        'bail-after-arrest-pune-guide' => [ $rb, 'The full practice page on regular and default bail, with the documents checklist and reported orders: <a href="' . $rb . '">bail lawyer in Pune</a>.' ],
        'murder-case-defence-bns-section-103-india' => [ $rb, 'In Section 103 BNS cases, bail is sought before the Sessions Court or the Bombay High Court. The procedure, documents and realistic time ranges: <a href="' . $rb . '">bail lawyer in Pune</a>.' ],
        'mcoca-charges-bail-defence-maharashtra' => [ $rb, 'How regular bail applications are heard in Pune courts, from the Magistrate to the High Court: <a href="' . $rb . '">bail lawyer in Pune</a>.' ],
        'chargesheet-filed-what-next' => [ $rb, 'If the accused is still in custody, the chargesheet stage changes the bail position, and a missed chargesheet deadline can give a right to default bail. More on regular and default bail: <a href="' . $rb . '">bail lawyer in Pune</a>.' ],
        'criminal-trial-process-india-fir-to-verdict' => [ $rb, 'Bail after arrest, from the Magistrate to the High Court, explained for Pune: <a href="' . $rb . '">bail lawyer in Pune</a>.' ],
        'jamanat-kitne-din-me-milti-hai-kharcha-documents-pune' => [ $rb, 'गिरफ्तारी के बाद ज़मानत अर्ज़ी किस अदालत में, कब और किन दस्तावेज़ों के साथ दी जाती है: <a href="' . $rb . '">पुणे में ज़मानत (बेल) वकील</a>।' ],
        'bns-dhara-103-hatya-jamanat-saza-hindi' => [ $rb, 'BNS 103 जैसे गंभीर मामलों में ज़मानत अर्ज़ी सेशंस कोर्ट या हाईकोर्ट में दी जाती है। प्रक्रिया और दस्तावेज़: <a href="' . $rb . '">पुणे में ज़मानत वकील</a>।' ],
        'police-kothadi-nyayalayin-kothadi-farak' => [ $rb, 'पोलीस कोठडीनंतर जामीन अर्ज कोणत्या न्यायालयात, कधी आणि कोणत्या कागदपत्रांसह करायचा: <a href="' . $rb . '">पुण्यातील जामीन वकील</a>.' ],
        'cheque-bounce-ni-act-pune' => [ $cb, 'For notices, complaints and defence under Section 138 in Pune courts, see the practice page: <a href="' . $cb . '">cheque bounce lawyer in Pune</a>.' ],
    ];
}

add_filter( 'the_content', function( $content ) {
    if ( ! is_singular( 'post' ) || ! in_the_loop() || ! is_main_query() ) return $content;
    $map  = akc_af_next_step_map();
    $slug = (string) get_post_field( 'post_name', get_the_ID() );
    if ( empty( $map[ $slug ] ) ) return $content;
    list( $target, $text ) = $map[ $slug ];
    if ( strpos( $content, $target ) !== false ) return $content;
    $box = '<p class="akc-next-step">' . $text . '</p>';
    $pos = 0;
    for ( $i = 0; $i < 2; $i++ ) {
        $p = strpos( $content, '</p>', $pos );
        if ( false === $p ) break;
        $pos = $p + 4;
    }
    if ( 2 === $i ) return substr( $content, 0, $pos ) . $box . substr( $content, $pos );
    return $content . $box;
}, 27 );

add_action( 'template_redirect', function() {
    if ( is_admin() || is_feed() || wp_doing_ajax() ) return;
    $hub = '/practice-areas/criminal-defence/';
    if ( is_singular( 'location_page' ) ) {
        $marker = '<div class="akc-addition-faq"><h2>Common Questions</h2>';
        $insert = '<p class="akc-cd-hub">All criminal services, from anticipatory bail and bail after arrest to FIR quashing, trial and appeal, are listed on one page: <a href="' . $hub . '">criminal lawyer in Pune</a>.</p>';
        $mode = 'before';
    } elseif ( is_front_page() ) {
        $marker = 'Bombay High Court bench matters.</p>';
        $insert = 'Bombay High Court matters. Every criminal service is listed on the <a href="' . $hub . '">criminal lawyer in Pune</a> page.</p>';
        $mode = 'replace';
    } elseif ( is_page( 'free-choose-criminal-lawyer-guide' ) ) {
        $marker = '<div class="article-body" style="line-height:1.9; font-size:1rem; color:var(--gray-600);">';
        $insert = '<p class="akc-cd-hub">Looking for the services themselves? See <a href="' . $hub . '">criminal lawyer in Pune</a> for bail, anticipatory bail, FIR quashing, trial and appeal.</p>';
        $mode = 'after';
    } else {
        return;
    }
    ob_start( function( $page ) use ( $marker, $insert, $mode, $hub ) {
        $pos = strpos( $page, $marker );
        if ( false === $pos || strpos( $page, 'class="akc-cd-hub"' ) !== false ) return $page;
        if ( 'before' === $mode ) return substr( $page, 0, $pos ) . $insert . substr( $page, $pos );
        if ( 'after' === $mode ) return substr( $page, 0, $pos + strlen( $marker ) ) . $insert . substr( $page, $pos + strlen( $marker ) );
        return substr( $page, 0, $pos ) . $insert . substr( $page, $pos + strlen( $marker ) );
    } );
}, 6 );

add_action( 'wp_head', function() {
    if ( ! is_singular( 'post' ) ) return;
    echo '<style id="akc-next-step-css">.akc-next-step{margin:1.25rem 0;padding:.9rem 1.1rem;border-left:4px solid var(--gold,#c9a030);background:#fafaf7;border-radius:6px}.akc-next-step a{font-weight:600;color:var(--navy,#0d1b3e);text-decoration:underline;text-decoration-color:var(--gold,#c9a030);text-underline-offset:3px}</style>' . "\n";
}, 20 );
}