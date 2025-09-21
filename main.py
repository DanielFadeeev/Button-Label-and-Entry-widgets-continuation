from tkinter import *

def red():
    e.delete(0, END)
    e.insert(0, "#ff0000")
    l['text'] = "красный"

def orange():
    e.delete(0, END)
    e.insert(0, "#ff7d00")
    l['text'] = "оранжевый"

def yellow():
    e.delete(0, END)
    e.insert(0, "#ffff00")
    l['text'] = "жёлтый"

def green():
    e.delete(0, END)
    e.insert(0, "#00ff00")
    l['text'] = "зелёный"

def sky():
    e.delete(0, END)
    e.insert(0, "#007dff")
    l['text'] = "голубой"

def blue():
    e.delete(0, END)
    e.insert(0, "#0000ff")
    l['text'] = "синий"

def violet():
    e.delete(0, END)
    e.insert(0, "#7d00ff")
    l['text'] = "фиолетовый"

w = Tk()
w.title("tk")

l = Label(w, text="")
l.pack(pady=(12, 6))

e = Entry(w, justify=CENTER)
e.pack(pady=(0, 12))

row = Frame(w)
row.pack()
Button(row, bg="#ff0000", fg="white", width=4, height=2, command=red).pack(side=LEFT, padx=2, pady=2)
Button(row, bg="#ff7d00", width=4, height=2, command=orange).pack(side=LEFT, padx=2, pady=2)
Button(row, bg="#ffff00", width=4, height=2, command=yellow).pack(side=LEFT, padx=2, pady=2)
Button(row, bg="#00ff00", width=4, height=2, command=green).pack(side=LEFT, padx=2, pady=2)
Button(row, bg="#007dff", fg="white", width=4, height=2, command=sky).pack(side=LEFT, padx=2, pady=2)
Button(row, bg="#0000ff", fg="white", width=4, height=2, command=blue).pack(side=LEFT, padx=2, pady=2)
Button(row, bg="#7d00ff", fg="white", width=4, height=2, command=violet).pack(side=LEFT, padx=2, pady=2)

w.mainloop()
