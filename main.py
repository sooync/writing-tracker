from wordlist import classify_words, export_quizlet
from writing import add_paragraph, show_records

while True:
    choice = input("Time to study!\n1. my writing\n2. my wordlist\n3. quit\n").strip()
    if choice == "1":
        while True:
            choice_1 = input("#1 my writing: \n1. add paragraph\n2. show records\n3. back\n").strip()
            if choice_1 == "1":
                add_paragraph()
            elif choice_1 == "2":
                show_records()
            elif choice_1 == "3":
                break
            else:
                print("try again")
    elif choice == "2":
        while True:
            choice_2 = input("#2 my wordlist: \n1. classify words\n2. export quizlet\n3. back\n").strip()
            if choice_2 == "1":
                classify_words()
            elif choice_2 == "2":
                export_quizlet()
            elif choice_2 == "3":
                break
            else:
                print("try again")
    elif choice == "3":
        print("🥺🥺bye")
        break
    else:
        print("try again")