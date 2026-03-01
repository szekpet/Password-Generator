from tkinter import Tk, W, E, IntVar, Text, Scrollbar, END, messagebox, Button
from tkinter.ttk import Frame, Label, Entry, Checkbutton
import string
import random

class UI(Frame):
    MAX_LENGTH = 36
    MAX_COUNT = 20

    def __init__(self):
        self.root = Tk()
        super().__init__(master=self.root)
        self.init_ui()

    def init_ui(self):
        self.window = self.master
        self.window.title('Random Password Generator')
        self.window.geometry("400x450")

        font_style = ("Arial", 10)
        btn_font = ("Arial", 10, "bold")

        self.window.columnconfigure(0, pad=3)
        self.window.columnconfigure(1, pad=3)

        for i in range(9):
            self.window.rowconfigure(i, pad=3)

        Label(self.window, text="Password length", font=font_style).grid(row=0, column=0, pady=10, padx=10, sticky=W)
        Label(self.window, text="Password count", font=font_style).grid(row=1, column=0, pady=10, padx=10, sticky=W)

        self.length = Entry(self.window, width=10, font=font_style)
        self.length.grid(row=0, column=1, sticky=W, padx=10)

        self.much = Entry(self.window, width=10, font=font_style)
        self.much.grid(row=1, column=1, sticky=W, padx=10)

        self.numbers = IntVar(self.window)
        self.numbers.set(0)
        Label(self.window, text="Include numbers", font=font_style).grid(row=2, column=0, pady=10, padx=10, sticky=W)
        Checkbutton(self.window, variable=self.numbers, offvalue=0, onvalue=1).grid(row=2, column=1, sticky=W, padx=10)

        self.spechar = IntVar(self.window)
        self.spechar.set(0)
        Label(self.window, text="Include special characters", font=font_style).grid(row=3, column=0, pady=10, padx=10, sticky=W)
        Checkbutton(self.window, variable=self.spechar).grid(row=3, column=1, sticky=W, padx=10)

        Button(
            self.window, text='Generate', command=self.generate, font=btn_font, bg="#dddddd", padx=5, pady=5
        ).grid(row=4, columnspan=2, padx=20, pady=20, sticky=W+E)

        Button(
            self.window, text='Reset', command=self.reset, font=btn_font, bg="#eeeeee", padx=5, pady=5
        ).grid(row=5, columnspan=2, padx=20, pady=5, sticky=W+E)

        self.text = Text(self.window, height=10, width=40, font=("Consolas", 10))
        self.text.grid(row=6, columnspan=2, padx=10, pady=5)

        self.scroll = Scrollbar(self.window, orient="vertical", width=20, command=self.text.yview)
        self.scroll.grid(row=6, column=1, padx=5, pady=5, sticky='nse')
        self.text['yscrollcommand'] = self.scroll.set

    def _build_charset(self):
        charset = string.ascii_letters
        if self.numbers.get() == 1:
            charset += string.digits
        if self.spechar.get() == 1:
            charset += string.punctuation
        return charset

    def generate(self):
        try:
            length = int(self.length.get())
            much = int(self.much.get())
        except ValueError:
            messagebox.showerror("ERROR", message="Please, give a number!!!")
            return

        if length > self.MAX_LENGTH:
            messagebox.showerror("ERROR", message=f"Please, give a smaller than {self.MAX_LENGTH}!!!")
            return
        if length < 0 or much < 0:
            messagebox.showerror("ERROR", message="Please, give a positive number!!!")
            return
        if much > self.MAX_COUNT:
            messagebox.showerror("ERROR", message=f"Please, give a smaller then {self.MAX_COUNT}!!!")
            return

        charset = self._build_charset()
        password = [
            ''.join(random.choice(charset) for _ in range(length))
            for _ in range(much)
        ]

        self.text.delete(1.0, END)
        for item in password:
            self.text.insert(END, item + '\n')

    def reset(self):
        self.length.delete(0, END)
        self.much.delete(0, END)
        self.numbers.set(0)
        self.spechar.set(0)
        self.text.delete(1.0, END)

    def runUI(self):
        self.window.mainloop()
