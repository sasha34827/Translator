from tkinter import *
from deep_translator import GoogleTranslator

def translate():
    text = t.get("1.0", END)
    a = GoogleTranslator(source='ru', target='en').translate(text)
    t_en.delete("1.0", END)
    t_en.insert("1.0", a)

root = Tk()
root.geometry("500x350")
root.resizable(width=False, height=False)
root.title("Translator")
root["bg"] = "black"

label_perevodchik = Label(root, text="Переводчик", fg = "red", bg = "black", font='Arial 15 bold')
label_perevodchik.pack()
label = Label(root, text="Введите текст на русском", fg = "white", bg = "black", font='Arial 15 bold')
label.place(relx=0.5, y=40, anchor=CENTER)
t = Text(root, width=35, height=5, font='Arial 12 bold', wrap=WORD)
t.place(relx=0.5, rely=0.3, anchor=CENTER)

btn_tr = Button(root, width=40, text='Перевести', command=translate).place(relx=0.5, rely=0.50, anchor=CENTER)

t_en = Text(root, width=35, height=5, font='Arial 12 bold', wrap=WORD)
label_ru = Label(root, text="Перевод:", fg = "white", bg = "black", font='Arial 15 bold')
label_ru.place(relx=0.5, rely=0.6, anchor=CENTER)
t_en.place(relx=0.5, rely=0.8, anchor=CENTER)

root.mainloop()