import datetime
from time import sleep
from tkinter import *

root = Tk()
root.geometry("250x100")
root.title("DIGITAL CLOCK")
root.resizable(width=False, height=False)
root["bg"] = "black"

t = Label(root, bg='black', font=("Consolas", 35, "bold"), fg='red')
t.pack(expand=True)

def update():
    ct = datetime.datetime.now().strftime("%H:%M:%S")
    t.config(text=ct)
    root.after(1000, update)

update()

root.mainloop()
