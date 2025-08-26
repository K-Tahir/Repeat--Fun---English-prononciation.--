import tkinter as tk
from tkinter import ttk
import pyttsx3

def help():
    h = pyttsx3.init()
    h.say("This is a APP\nor\nA Software\nWhich repeat the TEXT\nYou Will Write in the TEXTBOX\nYou can also use it\nTo Learn how to pronunce a particular word or words\n HOPE THIS WIL HELP")
    h.runAndWait()

def Voice():
    put = box.get()
    # print(put)
    engine = pyttsx3.init()
    engine.say(f"{put}")
    engine.runAndWait()

def on_button_click():    
    re = box.get()
    # print("Exit GUI")
    gui.destroy()

def clear_placeholder(event):
    if box.get() == ("Enter text to repeat Here..."):
        box.delete(0,tk.END)

# def GUI():
gui = tk.Tk()
gui.geometry("500x500")
gui.title("Repeat_FUN")
gui.configure(background='light cyan')

lable = tk.Label(gui, text="Repeat_FUN", font="Arial, 20", bg='light cyan', fg='black')
lable.pack(padx=10, pady=10)

box = ttk.Entry(gui, width=30)
box.pack(padx=10,pady=15)
box.configure(background='white')
box.insert(0, "Enter text to repeat Here...")
box.bind("<FocusIn>", clear_placeholder)

but = tk.Frame(gui)
but.columnconfigure(0, weight=1)
but.columnconfigure(1,weight=1)
but.columnconfigure(2, weight=1)

butn = tk.Button(but, text="DONE", font="Arial,20", bg='gray',fg='black', command=on_button_click)
butn.grid(row=0,column=0, sticky=tk.W+tk.E)


butn2 = tk.Button(but, text="REPEAT", font="Arial,25", bg='dark gray', fg='black', command=Voice)
butn2.grid(row=0,column=1, sticky=tk.W+tk.E)

butn3 = tk.Button(but, text="HELP", font="Arial,25", bg='gray', fg='black', command=help)
butn3.grid(row=0, column=2, sticky=tk.W+tk.E)

but.pack(fill="x")
gui.mainloop()
