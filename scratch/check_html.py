import urllib.request, re

html = urllib.request.urlopen('http://127.0.0.1:9293').read().decode('utf-8')
matches = re.findall(r'<(?:div|section)[^>]*id="(shopify-section-[^"]+)"[^>]*class="([^"]+)"', html)
for mid, mcls in matches:
    print(mid, '-->', mcls)
