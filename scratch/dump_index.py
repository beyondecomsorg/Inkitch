import json, re

with open('templates/index.json', 'r', encoding='utf-8') as f:
    content = f.read()

clean_json = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
data = json.loads(clean_json)

with open('scratch/index_dump.txt', 'w', encoding='utf-8') as out:
    for sid in data.get('order', []):
        s = data['sections'].get(sid, {})
        stype = s.get('type')
        disabled = s.get('disabled', False)
        blocks = s.get('blocks', {})
        block_order = s.get('block_order', list(blocks.keys()))
        out.write("="*60 + "\n")
        out.write(f"SECTION ID: {sid} | TYPE: {stype} | DISABLED: {disabled}\n")
        out.write(f"  SECTION SETTINGS: {s.get('settings')}\n")
        for bid in block_order:
            b = blocks.get(bid, {})
            out.write(f"    BLOCK ID: {bid} | TYPE: {b.get('type')} | DISABLED: {b.get('disabled', False)}\n")
            out.write(f"      BLOCK SETTINGS: {b.get('settings')}\n")
print("Done writing to scratch/index_dump.txt")
