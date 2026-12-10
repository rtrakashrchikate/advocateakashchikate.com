def CTA(head, body, wa_text, links):
    import urllib.parse
    wa = 'https://wa.me/918698400302?text=' + urllib.parse.quote(wa_text)
    return ('<!-- akc-cta-svc -->\n<div class="akc-cta akc-cta-svc" style="border:2px solid #C9A227;border-left-width:6px;background:#0E1B2E;color:#fff;border-radius:8px;padding:18px 20px;margin:24px 0;">\n'
      f'<p style="margin:0 0 6px;font-size:1.15em;font-weight:700;color:#C9A227;">{head}</p>\n'
      f'<p style="margin:0 0 14px;color:#fff;">{body}</p>\n'
      '<p style="margin:0;"><a href="tel:+918411982241" style="display:inline-block;font-weight:700;text-decoration:none;padding:10px 16px;border-radius:6px;margin:0 8px 8px 0;color:#0E1B2E;background:#C9A227;">Call 84119 82241</a>'
      f'<a href="{wa}" style="display:inline-block;font-weight:700;text-decoration:none;padding:10px 16px;border-radius:6px;margin:0 8px 8px 0;color:#0E1B2E;background:#25D366;">WhatsApp 86984 00302</a></p>\n'
      f'<p style="margin:8px 0 0;color:#fff;font-size:.95em;">Read about: {links}</p>\n</div>\n<!-- /akc-cta-svc -->')
