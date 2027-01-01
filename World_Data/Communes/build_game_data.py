import json
from pathlib import Path

SOURCE = Path("communes.json")
OUTPUT = Path("communes_game.json")

communes = json.loads(SOURCE.read_text(encoding="utf-8"))
game_data = []

for item in communes:
    game_data.append({
        **item,
        "features": {
            "roads": True,
            "residential": True,
            "cafes_restaurants": True,
            "transport_stations": True,
            "shops_companies": True,
            "police_public_services": True,
            "3d_ready": False
        }
    })

OUTPUT.write_text(json.dumps(game_data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Built {len(game_data)} communes into {OUTPUT}")
