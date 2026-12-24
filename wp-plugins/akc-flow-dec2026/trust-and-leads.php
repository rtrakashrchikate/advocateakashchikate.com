<?php
/**
 * AKC Content 1.3 — author/reviewer box on posts, anticipatory-bail consolidation, thank-you page.
 */
if ( ! defined( 'ABSPATH' ) ) exit;

/* ═══════════════════════════════════════════════
   AUTHOR / REVIEWER BOX on every blog post
═══════════════════════════════════════════════ */
// The date is the page's edit date, not a review date. Say "reviewed" only where the advocate has confirmed a review.
function akc_ct_author_box( $post ) {
    $lang = strtolower( (string) get_post_meta( $post->ID, 'akc_language', true ) );
    if ( ! $lang && akc_ct_is_marathi( $post ) ) $lang = preg_match( '/\sहै[\s।,]/u', $post->post_content ) ? 'hi' : 'mr';
    $enrol = function_exists( 'akc_cl_opt' ) ? akc_cl_opt( 'enrolment_no' ) : '';
    if ( ! $enrol ) $enrol = 'MAH/4681/2020';
    $date  = esc_html( get_the_modified_date( 'j F Y', $post ) );
    $enrol = esc_html( $enrol );
    $about = esc_url( home_url( '/about/' ) );
    $bci   = esc_url( home_url( '/bar-council-compliance/' ) );
    $qual  = 'B.A. LL.B., LL.M. (Science &amp; Technology Laws)';
    if ( $lang === 'mr' ) {
        $title = 'प्रकाशक';
        $body  = '<a href="' . $about . '">अ‍ॅड. आकाश आर. चिकटे</a> — बार कौन्सिल ऑफ महाराष्ट्र अँड गोवा येथे नोंदणीकृत वकील (' . $enrol . '); ' . $qual . '. पुणे न्यायालये व मुंबई उच्च न्यायालयात फौजदारी प्रकरणांचे काम. पान अद्ययावत: ' . $date . '.';
        $foot  = '<a href="' . $bci . '">बार कौन्सिल तपशील</a> · हा लेख सर्वसाधारण माहितीसाठी आहे, कायदेशीर सल्ला नाही.';
    } elseif ( $lang === 'hi' ) {
        $title = 'प्रकाशक';
        $body  = '<a href="' . $about . '">एड. आकाश आर. चिकटे</a> — बार काउंसिल ऑफ महाराष्ट्र एंड गोवा में नामांकित अधिवक्ता (' . $enrol . '); ' . $qual . '. पुणे की अदालतों और बॉम्बे हाई कोर्ट में आपराधिक मामलों का काम। पेज अपडेट: ' . $date . '.';
        $foot  = '<a href="' . $bci . '">बार काउंसिल विवरण</a> · यह लेख सामान्य जानकारी के लिए है, कानूनी सलाह नहीं।';
    } else {
        $title = 'Published by';
        $body  = '<a href="' . $about . '">Adv. Akash R. Chikate</a> — advocate enrolled with the Bar Council of Maharashtra &amp; Goa (' . $enrol . '); ' . $qual . '. Practises criminal law at the Pune courts and the Bombay High Court. Page updated: ' . $date . '.';
        $foot  = '<a href="' . $bci . '">Bar Council particulars</a> · This article is general information, not legal advice.';
    }
    return '<aside class="akc-box akc-author"><p class="akc-author-title"><strong>' . esc_html( $title ) . '</strong></p><p>' . $body . '</p><p class="akc-author-foot">' . $foot . '</p></aside>';
}

add_filter( 'the_content', function ( $content ) {
    if ( is_admin() || ! in_the_loop() || ! is_main_query() || ! is_singular( 'post' ) ) return $content;
    return $content . akc_ct_author_box( get_post() );
}, 19 );

add_action( 'wp_head', function () {
    if ( ! is_singular( 'post' ) ) return;
    echo "<style id='akc-author-css'>.akc-author .akc-author-title{margin-bottom:.35rem!important}.akc-author p+p{margin-top:.4rem}.akc-author-foot{font-size:.85rem;color:#555}</style>\n";
}, 99 );

/* ═══════════════════════════════════════════════
   ANTICIPATORY BAIL — one page per search intent
   Practice page  = "anticipatory bail lawyer pune" (commercial)
   How-to post    = process / documents (informational)
   Conditions post = after grant (kept as is)
   Free guide     = PDF checklist
   The Dhangekar news post (named-client outcome claim, Rule 36) is unpublished and 301'd.
═══════════════════════════════════════════════ */
add_action( 'template_redirect', function () {
    $path = trim( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ), '/' );
    if ( $path === 'dhangekar-gets-anticipatory-bail-pune-court' ) {
        wp_safe_redirect( home_url( '/how-to-get-anticipatory-bail-pune/' ), 301 );
        exit;
    }
}, 0 );

add_action( 'admin_init', function () {
    if ( get_option( 'akc_ct_ab_v1' ) || ! current_user_can( 'edit_others_posts' ) ) return;
    $news = get_page_by_path( 'dhangekar-gets-anticipatory-bail-pune-court', OBJECT, 'post' );
    if ( $news && $news->post_status === 'publish' ) {
        update_post_meta( $news->ID, '_akc_unpublished_reason', 'Named-client outcome claim (Bar Council Rule 36) and competed with the anticipatory-bail pages. Redirected to /how-to-get-anticipatory-bail-pune/ by AKC Content.' );
        wp_update_post( [ 'ID' => $news->ID, 'post_status' => 'draft' ] );
    }
    if ( post_type_exists( 'practice_area' ) && ( $pa = get_page_by_path( 'anticipatory-bail', OBJECT, 'practice_area' ) ) ) {
        update_post_meta( $pa->ID, 'rank_math_title', 'Anticipatory Bail Lawyer in Pune | Section 482 BNSS' );
        update_post_meta( $pa->ID, 'rank_math_focus_keyword', 'anticipatory bail lawyer pune' );
    }
    if ( $how = get_page_by_path( 'how-to-get-anticipatory-bail-pune', OBJECT, 'post' ) ) {
        wp_update_post( [ 'ID' => $how->ID, 'post_title' => 'How to Get Anticipatory Bail in Pune: Process, Documents and Timeline' ] );
        update_post_meta( $how->ID, 'rank_math_title', 'How to Get Anticipatory Bail in Pune: Process & Documents' );
        update_post_meta( $how->ID, 'rank_math_description', 'The anticipatory bail process in Pune under Section 482 BNSS (old Section 438 CrPC): which court to approach, documents, interim protection, usual conditions and timeline.' );
        update_post_meta( $how->ID, 'rank_math_focus_keyword', 'how to get anticipatory bail' );
    }
    if ( $guide = get_page_by_path( 'free-anticipatory-bail-guide' ) ) {
        update_post_meta( $guide->ID, 'rank_math_title', 'Anticipatory Bail Checklist (PDF) | Pune' );
        update_post_meta( $guide->ID, 'rank_math_description', 'A plain-language PDF checklist for anticipatory bail in Pune: documents to collect, what to tell your advocate and what to avoid before the hearing.' );
        update_post_meta( $guide->ID, 'rank_math_focus_keyword', 'anticipatory bail checklist' );
    }
    update_option( 'akc_ct_ab_v1', 1 );
    delete_transient( 'akc_ct_posts' );
    delete_transient( 'akc_ct_live_paths' );
} );

/* Cross-links within the cluster (rendered by the bridge filter, priority 6). */
add_filter( 'akc_ct_bridges', function ( $all ) {
    $all['/how-to-get-anticipatory-bail-pune/'] = [ 'Need an advocate to file the application?', [
        '/practice-areas/anticipatory-bail/'             => 'Anticipatory bail lawyer in Pune — Section 482 BNSS',
        '/practice-areas/police-notice-section-35-bnss/' => 'Received a 41A / Section 35 BNSS notice?',
        '/anticipatory-bail-conditions-pune/'            => 'Conditions after anticipatory bail is granted',
    ] ];
    $all['/anticipatory-bail-conditions-pune/'] = [ 'Still waiting for anticipatory bail?', [
        '/how-to-get-anticipatory-bail-pune/' => 'The step-by-step process in Pune',
        '/practice-areas/anticipatory-bail/'  => 'Anticipatory bail lawyer in Pune',
    ] ];
    return $all;
} );

/* ═══════════════════════════════════════════════
   THANK-YOU PAGE — the contact form redirects here after a successful send
═══════════════════════════════════════════════ */
add_action( 'admin_init', function () {
    if ( get_option( 'akc_ct_thanks_v1' ) || ! current_user_can( 'publish_pages' ) ) return;
    if ( ! get_page_by_path( 'thank-you' ) ) {
        $id = wp_insert_post( wp_slash( [
            'post_type'    => 'page',
            'post_status'  => 'publish',
            'post_name'    => 'thank-you',
            'post_title'   => 'Thank You — Your Message Has Been Received',
            'post_content' => '<p>Thank you for contacting the office of Adv. Akash R. Chikate. Your message has been received and will be read by the advocate.</p>'
                . '<h2>If the matter is urgent</h2>'
                . '<p>If someone has just been arrested, or you expect an arrest, please also call <a href="tel:+918411982241">+91 84119 82241</a> or send a WhatsApp message to <a href="https://wa.me/918698400302">+91 86984 00302</a> so the matter is not missed.</p>'
                . '<h2>Useful while you wait</h2><ul>'
                . '<li><a href="/practice-areas/police-custody-remand/">After an arrest — police custody and remand</a></li>'
                . '<li><a href="/practice-areas/bail-application/">Bail applications</a></li>'
                . '<li><a href="/practice-areas/anticipatory-bail/">Anticipatory bail</a></li>'
                . '<li><a href="/practice-areas/police-notice-section-35-bnss/">41A / Section 35 BNSS police notices</a></li>'
                . '</ul>'
                . '<p><em>Sending a message does not by itself create an advocate–client relationship. Please do not send original documents until asked.</em></p>',
        ] ) );
        if ( $id && ! is_wp_error( $id ) ) update_post_meta( $id, 'rank_math_robots', [ 'noindex', 'nofollow' ] );
    }
    update_option( 'akc_ct_thanks_v1', 1 );
} );

/* Belt and braces: keep /thank-you/ out of search even if Rank Math meta is lost. */
add_filter( 'wp_robots', function ( $robots ) {
    if ( is_page( 'thank-you' ) ) { $robots['noindex'] = true; $robots['nofollow'] = true; }
    return $robots;
} );

/* ═══════════════════════════════════════════════
   PRACTICE AREAS PAGE ORDER — the archive shows only pages with akc_pa_tier,
   sorted by menu_order. The five 2026 criminal pages had no tier, so they never appeared.
   Tier 1 = criminal work (lead focus), Tier 2 = everything else, non-criminal last.
═══════════════════════════════════════════════ */
add_action( 'admin_init', function () {
    if ( get_option( 'akc_ct_pa_order_v1' ) || ! current_user_can( 'edit_others_posts' ) || ! post_type_exists( 'practice_area' ) ) return;
    $order = [
        1 => [ 'bail-application', 'anticipatory-bail', 'police-custody-remand', 'fir-quashing', 'sessions-trial-defence',
               'police-notice-section-35-bnss', 'default-bail-undertrial-release', 'criminal-appeals-suspension-of-sentence',
               'criminal-defence', 'discharge-application', 'ndps-drug-offence-defence', '498a-domestic-violence-defence',
               'pocso-defence', 'mcoca-defence', 'cyber-it-law', 'eow-financial-crimes-defence', 'sc-st-atrocities-act-defence' ],
        2 => [ 'cheque-bounce-ni-act', 'family-law-divorce', 'consumer-court', 'corporate-legal-advisory', 'intellectual-property', 'posh-workplace-law' ],
    ];
    $n = 0;
    foreach ( $order as $tier => $slugs ) {
        foreach ( $slugs as $slug ) {
            $n++;
            $pa = get_page_by_path( $slug, OBJECT, 'practice_area' );
            if ( ! $pa ) continue;
            update_post_meta( $pa->ID, 'akc_pa_tier', (string) $tier );
            if ( (int) $pa->menu_order !== $n ) wp_update_post( [ 'ID' => $pa->ID, 'menu_order' => $n ] );
        }
    }
    update_option( 'akc_ct_pa_order_v1', 1 );
} );
