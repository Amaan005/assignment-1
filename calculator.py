"""from tkinter import *

window = Tk()
window.title("Calculator")
window.geometry('350x250')

e = Entry(window, width=47, borderwidth=6)
e.place(x=10, y=0)

def click(num):
    e.insert(END, str(num))

b = Button(window, text=1, width=12, command=lambda: click(1))
b.place(x=10, y=60)

b = Button(window, text=2, width=12, command=lambda: click(2))
b.place(x=110, y=60)

b = Button(window, text=3, width=12, command=lambda: click(3))
b.place(x=210, y=60)

b = Button(window, text=4, width=12, command=lambda: click(4))
b.place(x=10, y=90)

b = Button(window, text=5, width=12, command=lambda: click(5))
b.place(x=110, y=90)

b = Button(window, text=6, width=12, command=lambda: click(6))
b.place(x=210, y=90)

b = Button(window, text=7, width=12, command=lambda: click(7))
b.place(x=10, y=120)

b = Button(window, text=8, width=12, command=lambda: click(8))
b.place(x=110, y=120)

b = Button(window, text=9, width=12, command=lambda: click(9))
b.place(x=210, y=120)

b = Button(window, text=0, width=12, command=lambda: click(0))
b.place(x=10, y=150)

def add():
    try:
        n1 = e.get()
        global math
        math = "Addition"
        global i
        i = int(n1)
        e.delete(0, END)
    except:
        e.delete(0, END)
        e.insert(0, "Error")

b = Button(window, text='+', width=12, command=add)
b.place(x=110, y=150)

def sub():
    try:
        n1 = e.get()
        global math
        math = "Subtraction"
        global i
        i = int(n1)
        e.delete(0, END)
    except:
        e.delete(0, END)
        e.insert(0, "Error")

b = Button(window, text='-', width=12, command=sub)
b.place(x=210, y=150)

def mult():
    try:
        n1 = e.get()
        global math
        math = "Multiplication"
        global i
        i = int(n1)
        e.delete(0, END)
    except:
        e.delete(0, END)
        e.insert(0, "Error")

b = Button(window, text='*', width=12, command=mult)
b.place(x=10, y=180)

def div():
    try:
        n1 = e.get()
        global math
        math = "Divide"
        global i
        i = int(n1)
        e.delete(0, END)
    except:
        e.delete(0, END)
        e.insert(0, "Error")

b = Button(window, text='/', width=12, command=div)
b.place(x=110, y=180)

def equal():
    try:
        n2 = e.get()
        e.delete(0, END)
        if math == "Addition":
            e.insert(0, i + int(n2))
        elif math == "Subtraction":
            e.insert(0, i - int(n2))
        elif math == "Multiplication":
            e.insert(0, i * int(n2))
        elif math == "Divide":
            if int(n2) == 0:
                e.insert(0, "Cannot divide by zero")
            else:
                e.insert(0, i / int(n2))
    except:
        e.insert(0, "Error")

b = Button(window, text='=', width=12, command=equal)
b.place(x=210, y=180)

def clear():
    e.delete(0, END)

b = Button(window, text='clear', width=12, command=clear)
b.place(x=10, y=210)

window.mainloop()
"""


from tkinter import *

window = Tk()
window.title("Calculator")
window.geometry('350x250')

e = Entry(window, width=47, borderwidth=6)
e.place(x=10, y=0)

def click(num):
    e.insert(END, str(num))

b = Button(window, text=1, width=12, command=lambda: click(1))
b.place(x=10, y=60)

b = Button(window, text=2, width=12, command=lambda: click(2))
b.place(x=110, y=60)

b = Button(window, text=3, width=12, command=lambda: click(3))
b.place(x=210, y=60)

b = Button(window, text=4, width=12, command=lambda: click(4))
b.place(x=10, y=90)

b = Button(window, text=5, width=12, command=lambda: click(5))
b.place(x=110, y=90)

b = Button(window, text=6, width=12, command=lambda: click(6))
b.place(x=210, y=90)

b = Button(window, text=7, width=12, command=lambda: click(7))
b.place(x=10, y=120)

b = Button(window, text=8, width=12, command=lambda: click(8))
b.place(x=110, y=120)

b = Button(window, text=9, width=12, command=lambda: click(9))
b.place(x=210, y=120)

b = Button(window, text=0, width=12, command=lambda: click(0))
b.place(x=10, y=150)

def add():
    n1 = e.get()
    global math
    math = "Addition"
    global i
    i = int(n1)
    e.delete(0, END)

b = Button(window, text='+', width=12, command=add)
b.place(x=110, y=150)

def sub():
    n1 = e.get()
    global math
    math = "Subtraction"
    global i
    i = int(n1)
    e.delete(0, END)

b = Button(window, text='-', width=12, command=sub)
b.place(x=210, y=150)

def mult():
    n1 = e.get()
    global math
    math = "Multiplication"
    global i
    i = int(n1)
    e.delete(0, END)

b = Button(window, text='*', width=12, command=mult)
b.place(x=10, y=180)

def div():
    n1 = e.get()
    global math
    math = "Divide"
    global i
    i = int(n1)
    e.delete(0, END)

b = Button(window, text='/', width=12, command=div)
b.place(x=110, y=180)

def equal():
    n2 = e.get()
    e.delete(0, END)
    if math == "Addition":
        e.insert(0, i + int(n2))
    elif math == "Subtraction":
        e.insert(0, i - int(n2))
    elif math == "Multiplication":
        e.insert(0, i * int(n2))
    elif math == "Divide":
        if int(n2) == 0:
            e.insert(0, "Cannot divide by zero")
        else:
            e.insert(0, i / int(n2))

b = Button(window, text='=', width=12, command=equal)
b.place(x=210, y=180)

def clear():
    e.delete(0, END)

b = Button(window, text='clear', width=12, command=clear)
b.place(x=10, y=210)

window.mainloop()