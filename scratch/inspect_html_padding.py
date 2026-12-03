import urllib.request, re

html = urllib.request.urlopen('http://127.0.0.1:9293').read().decode('utf-8')

# Find sections and inspect their child divs and styles
section_chunks = re.split(r'(<div id="shopify-section-template--[^"]*"[^>]*>)', html)

for i in range(1, len(section_chunks), 2):
    sec_tag = section_chunks[i]
    sec_content = section_chunks[i+1][:1500] if i+1 < len(section_chunks) else ''
    sec_id = re.search(r'id="([^"]+)"', sec_tag).group(1)
    print("="*60)
    print("SECTION:", sec_id)
    # Check if section has custom section-padding class
    padding_classes = re.findall(r'section-[a-zA-Z0-9_\-]+padding', sec_content)
    print("  Padding classes:", set(padding_classes))
    # Check for style tags or inline styles with padding/margin
    styles = re.findall(r'(padding(?:-top|-bottom)?\s*:\s*[^;]+;)', sec_content)
    print("  Padding styles in first 1500 chars:", styles[:5])
