import tkinter as tk
import random

questions = [
    {"question":"Яка столиця Франції?","answers":["Париж","Берлін","Рим","Мадрид"],"correct":"Париж"},
    {"question":"Яка столиця України?","answers":["Київ","Лондон","Прага","Відень"],"correct":"Київ"},
    {"question":"Яка столиця Німеччини?","answers":["Берлін","Прага","Рим","Варшава"],"correct":"Берлін"},
    {"question":"Яка столиця Італії?","answers":["Рим","Париж","Мадрид","Афіни"],"correct":"Рим"},
    {"question":"Яка столиця Іспанії?","answers":["Мадрид","Рим","Лісабон","Париж"],"correct":"Мадрид"},
    {"question":"Яка столиця Польщі?","answers":["Варшава","Прага","Київ","Будапешт"],"correct":"Варшава"},
    {"question":"Яка столиця Чехії?","answers":["Прага","Відень","Берлін","Братислава"],"correct":"Прага"},
    {"question":"Яка столиця Словаччини?","answers":["Братислава","Прага","Будапешт","Відень"],"correct":"Братислава"},
    {"question":"Яка столиця Австрії?","answers":["Відень","Прага","Берн","Будапешт"],"correct":"Відень"},
    {"question":"Яка столиця Угорщини?","answers":["Будапешт","Відень","Прага","Загреб"],"correct":"Будапешт"},
    {"question":"Яка столиця Румунії?","answers":["Бухарест","Софія","Белград","Афіни"],"correct":"Бухарест"},
    {"question":"Яка столиця Болгарії?","answers":["Софія","Бухарест","Белград","Скоп'є"],"correct":"Софія"},
    {"question":"Яка столиця Сербії?","answers":["Белград","Сараєво","Загреб","Софія"],"correct":"Белград"},
    {"question":"Яка столиця Хорватії?","answers":["Загреб","Любляна","Белград","Сараєво"],"correct":"Загреб"},
    {"question":"Яка столиця Словенії?","answers":["Любляна","Загреб","Відень","Прага"],"correct":"Любляна"},
    {"question":"Яка столиця Боснії і Герцеговини?","answers":["Сараєво","Белград","Загреб","Подгориця"],"correct":"Сараєво"},
    {"question":"Яка столиця Чорногорії?","answers":["Подгориця","Скоп'є","Тирана","Белград"],"correct":"Подгориця"},
    {"question":"Яка столиця Албанії?","answers":["Тирана","Подгориця","Скоп'є","Афіни"],"correct":"Тирана"},
    {"question":"Яка столиця Північної Македонії?","answers":["Скоп'є","Тирана","Софія","Белград"],"correct":"Скоп'є"},
    {"question":"Яка столиця Греції?","answers":["Афіни","Софія","Рим","Тирана"],"correct":"Афіни"},
    {"question":"Яка столиця Туреччини?","answers":["Анкара","Стамбул","Ізмір","Бурса"],"correct":"Анкара"},
    {"question":"Яка столиця Великої Британії?","answers":["Лондон","Манчестер","Ліверпуль","Бірмінгем"],"correct":"Лондон"},
    {"question":"Яка столиця Ірландії?","answers":["Дублін","Корк","Белфаст","Голуей"],"correct":"Дублін"},
    {"question":"Яка столиця Нідерландів?","answers":["Амстердам","Роттердам","Гаага","Утрехт"],"correct":"Амстердам"},
    {"question":"Яка столиця Бельгії?","answers":["Брюссель","Антверпен","Гент","Брюгге"],"correct":"Брюссель"},
    {"question":"Яка столиця Люксембургу?","answers":["Люксембург","Брюссель","Берн","Париж"],"correct":"Люксембург"},
    {"question":"Яка столиця Швейцарії?","answers":["Берн","Женева","Цюрих","Базель"],"correct":"Берн"},
    {"question":"Яка столиця Португалії?","answers":["Лісабон","Порту","Мадрид","Фару"],"correct":"Лісабон"},
    {"question":"Яка столиця Норвегії?","answers":["Осло","Стокгольм","Копенгаген","Гельсінкі"],"correct":"Осло"},
    {"question":"Яка столиця Швеції?","answers":["Стокгольм","Осло","Гельсінкі","Копенгаген"],"correct":"Стокгольм"},
    {"question":"Яка столиця Фінляндії?","answers":["Гельсінкі","Стокгольм","Осло","Таллінн"],"correct":"Гельсінкі"},
    {"question":"Яка столиця Данії?","answers":["Копенгаген","Осло","Стокгольм","Орхус"],"correct":"Копенгаген"},
    {"question":"Яка столиця Ісландії?","answers":["Рейк'явік","Осло","Дублін","Гельсінкі"],"correct":"Рейк'явік"},
    {"question":"Яка столиця Естонії?","answers":["Таллінн","Рига","Вільнюс","Гельсінкі"],"correct":"Таллінн"},
    {"question":"Яка столиця Латвії?","answers":["Рига","Таллінн","Вільнюс","Варшава"],"correct":"Рига"},
    {"question":"Яка столиця Литви?","answers":["Вільнюс","Рига","Таллінн","Каунас"],"correct":"Вільнюс"},
    {"question":"Яка столиця США?","answers":["Вашингтон","Нью-Йорк","Чикаго","Бостон"],"correct":"Вашингтон"},
    {"question":"Яка столиця Канади?","answers":["Оттава","Торонто","Монреаль","Ванкувер"],"correct":"Оттава"},
    {"question":"Яка столиця Мексики?","answers":["Мехіко","Канкун","Монтеррей","Гвадалахара"],"correct":"Мехіко"},
    {"question":"Яка столиця Бразилії?","answers":["Бразиліа","Ріо-де-Жанейро","Сан-Паулу","Салвадор"],"correct":"Бразиліа"},
    {"question":"Яка столиця Аргентини?","answers":["Буенос-Айрес","Кордова","Росаріо","Мендоса"],"correct":"Буенос-Айрес"},
    {"question":"Яка столиця Чилі?","answers":["Сантьяго","Вальпараїсо","Ліма","Куско"],"correct":"Сантьяго"},
    {"question":"Яка столиця Перу?","answers":["Ліма","Куско","Кіто","Ла-Пас"],"correct":"Ліма"},
    {"question":"Яка столиця Китаю?","answers":["Пекін","Шанхай","Гуанчжоу","Шеньчжень"],"correct":"Пекін"},
    {"question":"Яка столиця Японії?","answers":["Токіо","Осака","Кіото","Нагоя"],"correct":"Токіо"},
    {"question":"Яка столиця Південної Кореї?","answers":["Сеул","Пусан","Інчхон","Тегу"],"correct":"Сеул"},
    {"question":"Яка столиця Індії?","answers":["Нью-Делі","Мумбаї","Колката","Ченнаї"],"correct":"Нью-Делі"},
    {"question":"Яка столиця Таїланду?","answers":["Бангкок","Пхукет","Паттайя","Чіангмай"],"correct":"Бангкок"},
    {"question":"Яка столиця Австралії?","answers":["Канберра","Сідней","Мельбурн","Перт"],"correct":"Канберра"},
    {"question":"Яка столиця Нової Зеландії?","answers":["Веллінгтон","Окленд","Крайстчерч","Данідін"],"correct":"Веллінгтон"}
]

score = 0
question_number = 0
game_questions = []


def start_game():
    global score, question_number, game_questions

    score = 0
    question_number = 0

    game_questions = questions.copy()
    random.shuffle(game_questions)

    score_label.config(text="Бали: 0")
    restart_button.pack_forget()

    for button in buttons:
        button.config(state="normal")

    next_question()


def next_question():
    global question_number

    if question_number >= len(game_questions):
        finish_game()
        return

    current = game_questions[question_number]

    answers = current["answers"].copy()
    random.shuffle(answers)

    question_counter.config(
        text=f"Питання {question_number + 1} з {len(game_questions)}"
    )

    question.config(text=current["question"])

    for i in range(4):
        buttons[i].config(
            text=answers[i],
            command=lambda ans=answers[i]: check_answer(ans)
        )

    result.config(text="")


def check_answer(answer):
    global score, question_number

    current = game_questions[question_number]

    if answer == current["correct"]:
        score += 1
        result.config(text="✅ Правильно!")
    else:
        result.config(
            text=f"❌ Правильна відповідь: {current['correct']}"
        )

    score_label.config(text=f"Бали: {score}")

    question_number += 1

    window.after(1200, next_question)


def finish_game():
    question.config(
        text=f"🏆 Гру завершено!\n\nТвій результат: {score}/{len(game_questions)}"
    )

    question_counter.config(text="")
    result.config(text="")

    for button in buttons:
        button.config(state="disabled")

    restart_button.pack(pady=20)


window = tk.Tk()
window.title("🌍 GeoMaster")
window.geometry("800x600")

title = tk.Label(
    window,
    text="🌍 GeoMaster",
    font=("Arial", 24, "bold")
)
title.pack(pady=15)

score_label = tk.Label(
    window,
    text="Бали: 0",
    font=("Arial", 16)
)
score_label.pack()

question_counter = tk.Label(
    window,
    text="",
    font=("Arial", 12)
)
question_counter.pack(pady=5)

question = tk.Label(
    window,
    text="",
    font=("Arial", 18),
    wraplength=700
)
question.pack(pady=20)

buttons = []

for i in range(4):
    btn = tk.Button(
        window,
        width=20,
        font=("Arial", 14)
    )
    btn.pack(pady=5)
    buttons.append(btn)

result = tk.Label(
    window,
    text="",
    font=("Arial", 16)
)
result.pack(pady=20)

restart_button = tk.Button(
    window,
    text="🔄 Грати знову",
    font=("Arial", 14),
    command=start_game
)

start_game()

window.mainloop()