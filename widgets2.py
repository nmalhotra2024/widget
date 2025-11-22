from tkinter import *
from datetime import date

root = Tk()
root.title('Getting Started with widgets')
root.geometry('400x300')

LBL = Label(text="hey there!", fg="white", bg="#075F16", height=1, width=300)

name_LBL = Label(text="Full Name", bg="#3895D3")
name_entry = Entry()

def diplay():
    name = name_entry.get()
    global message
    message = "Welcome to the Application! \nToday's date is:"
    greet = "Hello"+name+"\n"
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.todat())
    
text_box = Text(height=3)

btn = Button(text="Begin", command = "display", height =1, bg="#1261A0", fg='white')

LBL.pack()
name_LBL.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()
