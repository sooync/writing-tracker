import spacy
import json
import os

def load_words():
    with open("save_words.json", encoding="utf-8") as f:
        loaded = json.load(f)
    return loaded

def load_paras():
    with open("save_paras.json", encoding="utf-8") as f:
        loaded = json.load(f)
    return loaded

def save_paras(paragraphs):
     with open("save_paras.json", "w", encoding="utf-8") as f:
            json.dump(paragraphs, f, ensure_ascii=False, indent=2)

def analyze_para(text):
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    lemmas = set()
    for token in doc:
        if token.is_punct or token.is_space:
            continue
        lemmas.add(token.lemma_.lower())
    return lemmas

if os.path.exists("save_words.json"):
    progress = load_words()
    unfamiliar = set(progress["unfamiliar"])
else: print = ("check a word list first")

if os.path.exists("save_paras.json"):
    paragraphs = load_paras()
else:
    paragraphs = {
        "paras":[],
        "new_vocab": [], 
    }
    save_paras(paragraphs)

text = input("paste your paragraph: ")
paragraphs["paras"].append(text)
save_paras(paragraphs)

lemmas = analyze_para(text)
result = unfamiliar & lemmas
paragraphs["new_vocab"].append(list(result))
save_paras(paragraphs)

print(sorted(result))
if len(result)>=2:
    print("PASS")
else: print("not yet")
