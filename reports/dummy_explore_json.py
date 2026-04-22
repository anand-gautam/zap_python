import json

json_file = "zap_passive_scan_report.json"

with open(json_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

print("JSON keys:", list(data.keys())[:50])

# Get size info
total_size = len(json.dumps(data))
print(f"Total JSON size: {total_size} bytes")

# Traverse structure
def explore(obj, depth=0, max_depth=3):
    if depth > max_depth:
        return
    if isinstance(obj, dict):
        for key in list(obj.keys())[:5]:
            val = obj[key]
            indent = "  " * depth
            if isinstance(val, (dict, list)):
                print(f"{indent}{key}: {type(val).__name__}")
                explore(val, depth+1, max_depth)
            else:
                print(f"{indent}{key}: {str(val)[:50]}")
    elif isinstance(obj, list):
        print(f"{'  ' * depth}List with {len(obj)} items")
        if obj:
            explore(obj[0], depth+1, max_depth)

explore(data)

