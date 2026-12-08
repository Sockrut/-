import random

WORDS_FILE = "words.txt"
STAGES_FOLDER = "stages"
STAGE_EXT = ".txt"
SEPARATOR = "|"
KEY_WORD = "word"
KEY_HINT = "hint"

words_list = []
current_item = {}
guessed_letters = []
mistakes = 0
max_mistakes = 0
game_over = False

def load_words():
    global words_list
    words_list = []
    file = open(WORDS_FILE, "r", encoding="utf-8")
    for line in file:
        clean_line = line.strip()
        if clean_line != "":
            parts = clean_line.split(SEPARATOR)
            item = {
                KEY_WORD: parts[0].strip().lower(),
                KEY_HINT: parts[1].strip()
            }
            words_list.append(item)
    file.close()

def count_stages():
    count = 0
    while True:
        filename = STAGES_FOLDER + "/stage_" + str(count) + STAGE_EXT
        try:
            f = open(filename, "r", encoding="utf-8")
            f.close()
            count = count + 1
        except FileNotFoundError:
            return count - 1

def show_stage():
    filename = STAGES_FOLDER + "/stage_" + str(mistakes) + STAGE_EXT
    file = open(filename, "r", encoding="utf-8")
    print(file.read())
    file.close()

def show_word():
    secret = current_item[KEY_WORD]
    display = ""
    for ch in secret:
        if ch in guessed_letters:
            display = display + ch + " "
        else:
            display = display + "_ "
    print("Слово:", display.strip())

def check_win():
    secret = current_item[KEY_WORD]
    for ch in secret:
        if ch not in guessed_letters:
            return False
    return True

def make_turn():
    global mistakes, game_over
    print()
    print("Подсказка:", current_item[KEY_HINT])
    show_stage()
    show_word()
    print("Ошибок:", mistakes, "из", max_mistakes)
    guess = input("Введите букву или слово целиком: ").strip().lower()
    if guess == "":
        print("Вы ничего не ввели.")
        return
    secret = current_item[KEY_WORD]
    if len(guess) > 1:
        if guess == secret:
            for ch in secret:
                if ch not in guessed_letters:
                    guessed_letters.append(ch)
            show_word()
            print("Верно! Вы угадали слово!")
            game_over = True
        else:
            mistakes = mistakes + 1
            print("Не угадали слово!")
            show_stage()
            if mistakes >= max_mistakes:
                print("Вы проиграли! Загаданное слово:", secret)
                game_over = True
        return
    if guess in guessed_letters:
        print("Эта буква уже была.")
        return
    guessed_letters.append(guess)
    if guess in secret:
        print("Есть такая буква!")
        show_word()
        if check_win():
            print("Поздравляю! Вы выиграли!")
            game_over = True
    else:
        mistakes = mistakes + 1
        print("Такой буквы нет.")
        show_stage()
        if mistakes >= max_mistakes:
            print("Вы проиграли! Загаданное слово:", secret)
            game_over = True

def play():
    global current_item, guessed_letters, mistakes, max_mistakes, game_over
    load_words()
    max_mistakes = count_stages()
    current_item = random.choice(words_list)
    guessed_letters = []
    mistakes = 0
    game_over = False
    print("Добро пожаловать в игру «Виселица на поле чудес»!")
    while not game_over:
        make_turn()