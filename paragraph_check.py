import spacy
import json
import os
import sys
import string

nlp = spacy.load("en_core_web_sm")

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

def analyze_para(nlp, text):
    doc = nlp(text)
    word_count = len(text.split())
    original = set()
    lemmas = set()
    for word in text.split():
        word.strip(string.punctuation + "“”‘’—").lower()
        original.add(word)

    for token in doc:
        if token.is_punct or token.is_space:
            continue
        lemmas.add(token.lemma_.lower())
    return word_count, original, lemmas

if os.path.exists("save_words.json"):
    progress = load_words()
    unfamiliar = set(progress["unfamiliar"])
else: 
    sys.exit("check a word list first")

if os.path.exists("save_paras.json"):
    paragraphs = load_paras()
else:
    paragraphs = []
    save_paras(paragraphs)

text = input("paste your paragraph: ")
paragraphs["paras"].append(text)
save_paras(paragraphs)

word_count = analyze_para(nlp, text)[0]
original = analyze_para(nlp, text)[1]
lemmas = analyze_para(nlp, text)[2]
used = unfamiliar & original | unfamiliar & lemmas
paragraphs["new_vocab"].append(list(used))
save_paras(paragraphs)

print(sorted(used))
if len(used)>=2:
    print("PASS")
else: print("not yet")
