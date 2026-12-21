import spacy
import json
import os
import string
from datetime import date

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
        word = word.strip(string.punctuation + "“”‘’—").lower()
        original.add(word)

    for token in doc:
        if token.is_punct or token.is_space:
            continue
        lemmas.add(token.lemma_.lower())
    return word_count, original, lemmas

def add_paragraph():
    if os.path.exists("save_words.json"):
        progress = load_words()
        unfamiliar = set(progress["unfamiliar"])
        if os.path.exists("save_paras.json"):
            paragraphs = load_paras()
        else:
            paragraphs = []

        text = input("paste your paragraph: ")
        word_count, original, lemmas = analyze_para(nlp, text)
        used = sorted(unfamiliar & (original | lemmas))

        paragraph = {
            "id": len(paragraphs)+1,
            "date": date.today().isoformat(),
            "text": text,
            "word_count":word_count,
            "used":used,
            "used_count":len(used),
            }
        paragraphs.append(paragraph)
        save_paras(paragraphs)

        print(used)
        if len(used)>=2:
            print("PASS")
        else: print("not yet")
    else: 
        print("classify words first")

def show_records():
    if os.path.exists("save_paras.json"):
        paragraphs = load_paras()
        for paragraph in paragraphs:
            print(paragraph)
    else: 
        print("no records")
