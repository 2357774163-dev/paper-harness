import json
p="agent/outputs/react/results.json"
d=json.load(open(p))
print(json.dumps(d, ensure_ascii=False, indent=2))
