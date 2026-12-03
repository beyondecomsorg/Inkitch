import json, re

with open('templates/index.json', 'r', encoding='utf-8') as f:
    content = f.read()

clean_json = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
data = json.loads(clean_json)

for sid in data.get('order', []):
    s = data['sections'].get(sid, {})
    stype = s.get('type')
    disabled = s.get('disabled', False)
    blocks = s.get('blocks', {})
    block_order = s.get('block_order', list(blocks.keys()))
    print(f"=== {sid} ({stype}) disabled={disabled} ===")
    for bid in block_order:
        b = blocks.get(bid, {})
        print(f"  [{bid}] type: {b.get('type')}, disabled: {b.get('disabled', False)}")
