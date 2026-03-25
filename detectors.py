def detect_technologies(data):
    if "error" in data:
        return {}

    soup = data["soup"]
    html = data["html"]
    headers = data["headers"]
    results = {}

    # CMS
    if "wp-content" in html or "wp-includes" in html:
        results["CMS"] = {"name": "WordPress", "proof": "Found wp-content/wp-includes in HTML"}
    elif "cdn.shopify.com" in html or "Shopify.theme" in html:
        results["CMS"] = {"name": "Shopify", "proof": "Found Shopify CDN in HTML"}
    elif "squarespace.com" in html:
        results["CMS"] = {"name": "Squarespace", "proof": "Found squarespace.com in HTML"}
    elif "static.wixstatic.com" in html:
        results["CMS"] = {"name": "Wix", "proof": "Found wixstatic.com in HTML"}

    # JavaScript Frameworks
    frameworks = []
    if "__NEXT_DATA__" in html:
        frameworks.append({"name": "Next.js", "proof": "Found __NEXT_DATA__ in HTML"})
    if "__nuxt__" in html or "__NUXT__" in html:
        frameworks.append({"name": "Nuxt.js", "proof": "Found __NUXT__ in HTML"})
    if "data-v-" in html or "__vue__" in html:
        frameworks.append({"name": "Vue.js", "proof": "Found Vue.js attributes in HTML"})
    if frameworks:
        results["JS Frameworks"] = frameworks

    # Analytics
    analytics = []
    if "google-analytics.com" in html or "gtag(" in html:
        analytics.append({"name": "Google Analytics", "proof": "Found gtag or google-analytics.com"})
    if "hotjar.com" in html:
        analytics.append({"name": "Hotjar", "proof": "Found hotjar.com in HTML"})
    if "segment.com" in html or "analytics.js" in html:
        analytics.append({"name": "Segment", "proof": "Found Segment script in HTML"})
    if "fb.com/tr" in html or "facebook.com/tr" in html:
        analytics.append({"name": "Facebook Pixel", "proof": "Found Facebook tracking pixel"})
    if analytics:
        results["Analytics"] = analytics

    # Server
    server = headers.get("Server", "")
    powered_by = headers.get("X-Powered-By", "")
    if server:
        results["Server"] = {"name": server, "proof": f"HTTP Header Server: {server}"}
    if powered_by:
        results["Backend"] = {"name": powered_by, "proof": f"HTTP Header X-Powered-By: {powered_by}"}

    # CDN
    if "cloudflare" in str(headers).lower():
        results["CDN"] = {"name": "Cloudflare", "proof": "Found Cloudflare in HTTP headers"}

    # Payment
    payment = []
    if "js.stripe.com" in html:
        payment.append({"name": "Stripe", "proof": "Found Stripe JS in HTML"})
    if "paypal.com/sdk" in html or "paypal.com/js" in html:
        payment.append({"name": "PayPal", "proof": "Found PayPal SDK in HTML"})
    if "woocommerce" in html.lower():
        payment.append({"name": "WooCommerce", "proof": "Found WooCommerce in HTML"})
    if "klarna.com" in html:
        payment.append({"name": "Klarna", "proof": "Found Klarna in HTML"})
    if payment:
        results["Payment"] = payment

    # Live Chat
    chat = []
    if "intercom" in html.lower():
        chat.append({"name": "Intercom", "proof": "Found Intercom in HTML"})
    if "zdassets.com" in html or "zendesk.com" in html:
        chat.append({"name": "Zendesk", "proof": "Found Zendesk in HTML"})
    if "tawk.to" in html:
        chat.append({"name": "Tawk.to", "proof": "Found Tawk.to in HTML"})
    if "crisp.chat" in html:
        chat.append({"name": "Crisp", "proof": "Found Crisp chat in HTML"})
    if "livechatinc.com" in html:
        chat.append({"name": "LiveChat", "proof": "Found LiveChat in HTML"})
    if chat:
        results["Live Chat"] = chat

    # Email Marketing
    email = []
    if "chimpstatic.com" in html or "mailchimp.com" in html:
        email.append({"name": "Mailchimp", "proof": "Found Mailchimp in HTML"})
    if "klaviyo.com" in html:
        email.append({"name": "Klaviyo", "proof": "Found Klaviyo in HTML"})
    if "sendgrid" in html.lower():
        email.append({"name": "SendGrid", "proof": "Found SendGrid in HTML"})
    if email:
        results["Email Marketing"] = email

    # Security
    security = []
    if "recaptcha" in html.lower():
        security.append({"name": "reCAPTCHA", "proof": "Found reCAPTCHA in HTML"})
    if "sucuri" in html.lower() or "sucuri" in str(headers).lower():
        security.append({"name": "Sucuri", "proof": "Found Sucuri references"})
    if "hcaptcha.com" in html:
        security.append({"name": "hCaptcha", "proof": "Found hCaptcha in HTML"})
    if security:
        results["Security"] = security

    return results