import tkinter as tk
from tkinter import ttk

entry = tk.Tk()
entry.geometry('650x250')
entry.title("ENTRY")

n = ttk.Notebook(entry)
f1 = ttk.Frame(n)   # first page, which would get widgets gridded into it
f2 = ttk.Frame(n)   # second page
n.add(f1, text='One')
n.add(f2, text='Two')
n.pack()

entry.mainloop()