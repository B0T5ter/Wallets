import tkinter as tk
import os
from tkinter import font
#7ca3cb
#44709c
#8aa1b9
#5887b7
#aac3dd

root = tk.Tk()
root.title("Pionowe framy + dolny frame")
root.geometry("1500x800")

top_frame = tk.Frame(root,bg="#7ca3cb")
top_frame.pack(fill="both",expand=True)

press_start_path = os.path.join(os.getcwd(), 'PressStart2P-Regular.ttf')
press_start_font = font.Font(family=press_start_path,size=24)
l = ['dasd']
#Frame praca
def add_work(a):
    print(a)
    entry1 = tk.Entry(frameWork, bg='#44709c',width=30)
    entry1.grid(row=a, column=0)

    entry2 = tk.Entry(frameWork, bg='#44709c')
    entry2.grid(row=a, column=1)
    l.append(entry1)

frameWork = tk.Frame(top_frame, bg="#44709c")
frameWork.pack(fill="both", expand=False,side="left",padx=10,pady=10)
labelPraca = tk.Label(frameWork,text="Job",bg='#44709c',font=press_start_font,pady=10).grid(row = 0, column= 0)
buttonAdd = tk.Button(frameWork, text="Add",command=lambda: add_work(len(l))).grid(row = 0, column= 1)

#Frame portfel ofensywny
frameOf = tk.Frame(top_frame, bg="#44709c")
frameOf.pack(fill="both", expand=True,side="left",padx=10,pady=10)
def on_enter_of(e):
    frameOf.config(bg="#5887b7")
def on_leave_of(e):
    frameOf.config(bg="#44709c")
frameOf.bind("<Enter>", on_enter_of)
frameOf.bind("<Leave>", on_leave_of)


#Frame portfel długoterminowy
frameLong = tk.Frame(top_frame, bg="#44709c")
frameLong.pack(fill="both", expand=True,side="left",padx=10,pady=10)
def on_enter_long(e):
    frameLong.config(bg="#5887b7")
def on_leave_long(e):
    frameLong.config(bg="#44709c")
frameLong.bind("<Enter>", on_enter_long)
frameLong.bind("<Leave>", on_leave_long)


#Frame poduszko finansowa
framePil = tk.Frame(top_frame, bg="#44709c")
framePil.pack(fill="both", expand=True,side="left",padx=10,pady=10)
def on_enter_pil(e):
    framePil.config(bg="#5887b7")
def on_leave_pil(e):
    framePil.config(bg="#44709c")
framePil.bind("<Enter>", on_enter_pil)
framePil.bind("<Leave>", on_leave_pil)

#Frame wydatki
framePas = tk.Frame(top_frame, bg="#44709c")
framePas.pack(fill="both", expand=True,side="left",padx=10,pady=10)
def on_enter_pas(e):
    framePas.config(bg="#5887b7")
def on_leave_pas(e):
    framePas.config(bg="#44709c")
framePas.bind("<Enter>", on_enter_pas)
framePas.bind("<Leave>", on_leave_pas)

#Frame podsumowania
frameSum = tk.Frame(root, bg="#8aa1b9",height=100)
frameSum.pack(fill="both", expand=False,side='bottom')




root.mainloop()
