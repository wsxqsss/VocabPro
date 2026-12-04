# ui.py — графический интерфейс
import tkinter as tk
from words import add_word
from trainer import start_training
window = tk.Tk()
window.title("VocabPro — Словарь иностранных слов")
window.geometry("600x450")

# Заголовок
title = tk.Label(window, text="Персональный словарь", font=("Arial", 16))
title.pack(pady=10)

# Поле для слова
word_label = tk.Label(window, text="Слово (англ.):")
word_label.pack()
word_entry = tk.Entry(window, width=30)
word_entry.pack()

# Поле для перевода
trans_label = tk.Label(window, text="Перевод (рус.):")
trans_label.pack()
trans_entry = tk.Entry(window, width=30)
trans_entry.pack()

# Кнопка добавления
def handle_add():
    w = word_entry.get().strip()
    t = trans_entry.get().strip()
    if w and t:
        add_word(w, t)
        word_entry.delete(0, tk.END)
        trans_entry.delete(0, tk.END)
        status_label.config(text="Слово добавлено!")
    else:
        status_label.config(text="Заполните оба поля!")

add_btn = tk.Button(window, text="Добавить слово", command=handle_add)
add_btn.pack(pady=5)

# Блок тренировки
train_frame = tk.Frame(window)
train_frame.pack(pady=20)

question_label = tk.Label(train_frame, text="Тренировка: выберите перевод", font=("Arial", 12))
question_label.pack()

q_word_label = tk.Label(train_frame, text="?", font=("Arial", 14, "bold"))
q_word_label.pack(pady=5)

options_frame = tk.Frame(train_frame)
options_frame.pack()

option_buttons = []
correct_answer = None

def load_training_question():
    global correct_answer
    option_buttons.clear()
    for child in options_frame.winfo_children():
        child.destroy()

    word, correct, options = start_training()
    if word is None:
        q_word_label.config(text="Словарь пуст — добавьте слова")
        return

    q_word_label.config(text=word)
    correct_answer = correct

    def make_check(opt):
        def check():
            if opt == correct_answer:
                status_label.config(text="Правильно! 🎉")
            else:
                status_label.config(text=f"Ошибка. Правильный: {correct_answer}")
            load_training_question()  # следующий вопрос
        return check

    for opt in options:
        btn = tk.Button(options_frame, text=opt, width=25, command=make_check(opt))
        btn.pack(pady=3)
        option_buttons.append(btn)

train_btn = tk.Button(train_frame, text="Начать тренировку", command=load_training_question)
train_btn.pack(pady=10)

# Статус
status_label = tk.Label(window, text="", fg="blue")
status_label.pack()

window.mainloop()

# фрагмент ui.py
def handle_add_word():
    print("Функция handle_add_word вызвана")   # отладочная информация
    word = word_entry.get().strip()
    translation = trans_entry.get().strip()
    print(f"Получено: слово='{word}', перевод='{translation}'")   # отладка данных

    if validate_input(word) and validate_input(translation):
        add_word(word, translation)
        word_list.delete(0, tk.END)
        for w, t in get_all_words():
            word_list.insert(tk.END, f"{w} — {t}")
        word_entry.delete(0, tk.END)
        trans_entry.delete(0, tk.END)
        print("Слово успешно добавлено в базу")   # отладка результата

# в ui.py
def handle_delete_word():
    selection = word_list.curselection()
    if selection:
        index = selection[0]
        w = word_list.get(index).split(" — ")[0]
        delete_word(w)  # функция из words.py
        word_list.delete(0, tk.END)
        for word, t in get_all_words():
            word_list.insert(tk.END, f"{word} — {t}")

delete_btn = tk.Button(window, text="Удалить выбранное слово", command=handle_delete_word)
delete_btn.pack(pady=5)
