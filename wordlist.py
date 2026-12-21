import json
import os    

def load_words():
    with open("save_words.json", encoding="utf-8") as f:
        loaded = json.load(f)
    return loaded

def save_words(progress):
     with open("save_words.json", "w", encoding="utf-8") as f:
            json.dump(progress, f, ensure_ascii=False, indent=2)

def classify_words():
    if os.path.exists("save_words.json"):
        progress = load_words()
    else:
        progress = {
            "words":[],
            "next_index": 0, 
            "unfamiliar": [],
        }
        with open("oxford5000.txt", encoding="utf-8") as f:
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
        if ans == "n":
            progress["unfamiliar"].append(word)
        elif ans == "q":
            progress["next_index"] = i
            save_words(progress)
            break
        save_words(progress)
    else:
        print("done")

def export_quizlet():
    if os.path.exists("save_words.json"):
        loaded = load_words()
        with open("quizlet.txt", "w", encoding="utf-8") as f:
            for word in loaded["unfamiliar"]:
                f.write(word + "\n")
        print("your unfamiliar words were successfully saved as quzelet.txt")
    else:
        print("nothing to export")

