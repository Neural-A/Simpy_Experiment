from tkinter import PhotoImage
import customtkinter
from sympy import*
from customtkinter import *

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme('dark-blue')

def func_but():
    x = Symbol('x')  # this is for setting the symbol
    y = Symbol('y')  # this is for setting the symbol
    z = Symbol('z')  # this is for setting the symbol
    t = Symbol('t')  # this is for setting the symbol
    function = func_entr.get()
    approxi = x_entr.get()
    answer = limit((function),x,approxi)
    Ans_e.configure(text="== "+str(answer))

def dd_func():
    x= Symbol("x")
    etr_diff.get()
    difans = diff((etr_diff.get()),x)
    dans_diff.configure(text="== "+str(difans))

window = CTk()
window.title("Limits Evaluation")
window.geometry("800x300")

pi_b = PhotoImage(file="Screenshot 2024-09-24 232831.png")
crf = CTkFrame(window,width=600)
crf.place(x=80,y=50)

lim = CTkLabel(master=crf,text="Lim",font=("Consolas",20))
lim.place(x=30,y=30)

appr = CTkLabel(master=crf,text="X->",font=("Consolas",10))
appr.place(x=30,y=65)

func_entr = CTkEntry(master=crf,width=90)
func_entr.place(x=75,y=30)

x_entr = CTkEntry(master=crf,width=45)
x_entr.place(x=55,y=65)

ButFunc= CTkButton(master=crf,text="Lim:Submit",command=func_but,width=70)
ButFunc.place(x=60,y=170)

Ans_e = CTkLabel(master=crf,text="== ",font=("Consolas",15))
Ans_e.place(x=170,y=30)

diff_func = CTkLabel(master=crf,text="Dx:",font=("Consolas",15))
diff_func.place(x=33,y=100)

bdiff = CTkButton(master=crf,text="Dx:Submit",width=70,command=dd_func)
bdiff.place(x=150,y=170)

etr_diff = CTkEntry(master=crf,width=107)
etr_diff.place(x=60,y=100)

dans_diff = CTkLabel(master=crf,text="==")
dans_diff.place(x=170,y=100)

window.mainloop()
