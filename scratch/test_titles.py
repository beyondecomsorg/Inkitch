import urllib.request
import re

url = "https://inkitch.in/collections/storage-container"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')

matches = re.findall(r'<h3[^>]*class="[^"]*card__heading[^"]*"[^>]*>(.*?)</h3>', html, re.DOTALL)
for i, m in enumerate(matches[:6]):
    clean = re.sub(r'<[^>]+>', '', m)
    clean = re.sub(r'\s+', ' ', clean).strip()
    print(f"{i}: {clean}")

