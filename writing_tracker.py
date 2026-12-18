import json
import os

def load_progress():
    with open("save.json", encoding="utf-8") as f:
        loaded = json.load(f)
    return loaded

def save_progress(progress):
     with open("save.json", "w", encoding="utf-8") as f:
            json.dump(progress, f, ensure_ascii=False, indent=2)

if os.path.exists("save.json"):
    progress = load_progress()
else:
    progress = {
        "words":[],
        "next_index": 0, 
        "unfamiliar": [],
    }
    with open("test_words.txt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line =="":
                continue
            progress["words"].append(line)
    
for i, word in enumerate(progress["words"]):
    if i < progress["next_index"]:
        continue
    while True:
        ans = input(f"{i+1}/{len(progress["words"])} {word} (y/n/q): ").strip().lower()
        if ans not in ("y", "n", "q"):
            print("try again")
        else: break
    progress["next_index"] = i+1
    save_progress(progress)
    if ans == "n":
        progress["unfamiliar"].append(word)
        save_progress(progress)
    elif ans == "q":
        progress["next_index"] = i
        save_progress(progress)
        break
else:
    progress["next_index"] = len(progress["words"])
    save_progress(progress)


     
