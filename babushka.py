import random

def random_year():
    return random.randint(1930, 1950)

repeat_phrase = "Я ТЕБЯ НЕ СЛЫШУ, ГОВОРИ ГРОМЧЕ!."

print("Бабушка: ПРИВЕТ ВНУЧЁК, ЧЕГО ХОТЕЛ?")

while True:
    user_input = input("Ты: ").strip()
    
    if user_input.lower() in ('ПОКА'):
        print("Бабушка: ПОКА ВНУЧЁК!")
        break

    if user_input.isupper() and user_input != "":
        year = random_year()
        reply = f"НИ РАЗУ С {year} ГОДА!"
    else:
        reply = repeat_phrase

    print("Бабушка:", reply)