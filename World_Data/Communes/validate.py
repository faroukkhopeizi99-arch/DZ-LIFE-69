import json
from pathlib import Path

data = json.loads(Path("communes.json").read_text(encoding="utf-8"))
print(f"Total communes in file: {len(data)}")
for item in data:
    print(item["id"], item["name_ar"], item["coordinates"])
  
