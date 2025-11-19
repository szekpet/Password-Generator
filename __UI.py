from tkinter import Tk, W, E, BooleanVar,IntVar, Text,Scrollbar,END,messagebox, Button
from tkinter.ttk import Frame,Label, Entry, Checkbutton
import string, random

class UI(Frame):

    def __init__(self):
        self.tk = Tk()
        super().__init__()
        self.initUI()

    def initUI(self):
        self.window=self.master
        self.window.title('Random Password Generator')
        self.window.geometry("400x450")
        
        # Define fonts
        font_style = ("Arial", 10)
        btn_font = ("Arial", 10, "bold")

        self.columnconfigure(0, pad=3)
        self.columnconfigure(1, pad=3)
        
        # Row configurations
        for i in range(8):
            self.rowconfigure(i, pad=3)

        self.Label1=Label(self.window, text="Password length", font=font_style).grid(row=0, column=0, pady=10, padx=10, sticky=W)
        self.Label2=Label(self.window, text="Password count", font=font_style).grid(row=1, column=0, pady=10, padx=10, sticky=W)
        
        self.length=Entry(self.window, width=10, font=font_style)
        self.length.grid(row=0, column=1, sticky=W, padx=10)
        
        self.much=Entry(self.window, width=10, font=font_style)
        self.much.grid(row=1, column=1, sticky=W, padx=10)
        
        self.numbers=IntVar(self.window)
        self.numbers.set(0)
        self.Label3=Label(self.window, text="Include numbers", font=font_style).grid(row=2, column=0, pady=10, padx=10, sticky=W)
        self.b1=Checkbutton(self.window, variable=self.numbers, offvalue=0, onvalue=1).grid(row=2, column=1, sticky=W, padx=10)
        
        self.spechar=IntVar()
        self.spechar.set(0)
        self.Label4=Label(self.window, text="Include special characters", font=font_style).grid(row=3, column=0, pady=10, padx=10, sticky=W)
        self.ckb1=Checkbutton(self.window, variable=self.spechar).grid(row=3, column=1, sticky=W, padx=10)
        
        self.bt1= Button(
            self.window, text='Generate', command=self.generate, font=btn_font, bg="#dddddd", padx=5, pady=5
        ).grid(row=4, columnspan=2, padx=20, pady=20, sticky=W+E)
        
        self.text=Text(self.window, height=10, width=40, font=("Consolas", 10))
        self.text.grid(row=5, columnspan=2, padx=10, pady=5)
        
        self.scroll=Scrollbar(self.window, orient="vertical", width=20, command=self.text.yview)
        self.scroll.grid(row=5, column=1, padx=5, pady=5, sticky='nse')
        self.text['yscrollcommand'] = self.scroll.set


    def generate(self):
        try:
            length=int(self.length.get())
            much=int(self.much.get())
        except:
            messagebox.showerror("ERROR", message="Please, give a number!!!")

            
        if length>36:
            messagebox.showerror("ERROR",message="Please, give a smaller than 36!!!")
            return
        if length<0 or much<0:
            messagebox.showerror("ERROR", message="Please, give a positive number!!!")
            return
        if much>20:
            messagebox.showerror("ERROR", message="Please, give a smaller then 20!!!")
            return

        password=[]
        if self.numbers.get()==0 and self.spechar.get()==0:
            for s in range(0,much):
                password1=""
                for i in range(0,length):  
                    password1 = (password1+ random.choice(string.ascii_letters))
                password.append(password1)
            
        elif self.numbers.get()==1 and self.spechar.get()==0:
            for s in range(0,much):
                password1=""
                for i in range(0,length): 
                    password1 = (password1+ random.choice(string.ascii_letters+string.digits))
                password.append(password1)
        elif self.numbers.get()==1 and self.spechar.get()==1:
            for s in range(0,much):
                password1=""
                for i in range(0,length): 
                    password1 = (password1+ random.choice(string.ascii_letters+string.digits+string.punctuation))
                password.append(password1)
        elif self.numbers.get()==0 and self.spechar.get()==1:
            for s in range(0,much):
                password1=""
                for i in range(0,length): 
                    password1 = (password1+ random.choice(string.ascii_letters+string.punctuation))
                password.append(password1)
        self.text.delete(1.0, END)
        for i in password:
            self.text.insert(END, i+'\n')
        return

    def runUI(self):
        self.mainloop()