import sys, json, os

def parse_screenplay(text):
    scenes = []
    for i, block in enumerate(text.split("\n\n")[:6]):
        if not block.strip():
            continue
        scenes.append({
            "scene_num": i,
            "image_prompt": f"Cinematic still: {block.split('.')[0]}, 4K, movie lighting",
            "dialogue": block.split('"')[1] if '"' in block else "",
            "emotion": "dramatic" if "!" in block else "calm"
        })
    
    os.makedirs("scenes", exist_ok=True)
    for scene in scenes:
        with open(f"scenes/scene_{scene['scene_num']}.json", "w") as f:
            json.dump(scene, f)
    
    return len(scenes)

if __name__ == "__main__":
    if sys.argv[1] == "--parse":
        with open(sys.argv[2]) as f:
            parse_screenplay(f.read())