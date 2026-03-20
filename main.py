import tkinter as tk
from tkinter import ttk

def Entry():

    def submit():
        entry.destroy()
        Database()

    entry = tk.Tk()
    entry.geometry('650x250')
    entry.title("ENTRY")

    label = tk.Label(entry,
                     text=("MS APE EMPLOYEE DATABASE"),
                     font=('Arial', 18),
                     relief='raised',
                     bd=10,
                     padx=20,
                     pady=20)
    label.place(x=120, y=10)

    button = tk.Button(entry,
                       text="Enter",
                       command=submit,
                       font=('Arial', 18),
                       relief='raised',
                       bd=10,
                       padx=20,
                       pady=5)
    button.place(x=250, y=130)

    entry.mainloop()

def Database():

    database = tk.Tk()
    database.geometry('800x650')
    database.title("DATABASE")

    label = tk.Label(database,
                     text=("MAGIC SECURITY AND PROTECTIVE ELIMINATION\n EMPLOYEE DATABASE"),
                     font=('Arial', 20, 'bold'),
                     relief='raised',
                     bd=5,
                     padx=15,
                     pady=15)
    label.place(x=43, y=10)

    label = tk.Label(database,
                     text=("ALL INFORMATION FOUND IN THIS DATABASE IS RESTRICTED TO LEVEL 4\n CLEARANCE AND ABOVE."),
                     font=('Arial', 15),
                     relief='raised',
                     bd=5,
                     padx=5,
                     pady=5)
    label.place(x=33, y=125)

    database.mainloop()

def Addemployee():

    def submit():
        employee.destroy()
        Name()

    employee = tk.Tk()
    employee.geometry('156x97')
    employee.title('Enter')

    button = tk.Button(employee,
                       text="Enter",
                       command=submit,
                       font=('Arial', 18),
                       relief='raised',
                       bd=10,
                       padx=20,
                       pady=5)
    button.place(x=10, y=10)
    
    """ 
    def clear(event):
        if event.num == 1: #left mouse button
            box3.delete(0, tk.END)
         
    def submit():
        account.destroy()
        Main()
    """ 

    def Name():
        global first
        global last
        global middle

        name = tk.Tk()
        name.geometry('650x250')
        name.title("INFORMATION")

        def clear1(event):
            if event.num == 1: #left mouse button
                first.delete(0, tk.END)

        def clear2(event):
            if event.num == 1: #left mouse button
                last.delete(0, tk.END)

        def clear3(event):
            if event.num == 1: #left mouse button
                middle.delete(0, tk.END)

        def submit():
            name.destroy()
            Age()

        label = tk.Label(name,
                     text=("Employee Name"),
                     font=('Arial', 18),
                     relief='raised',
                     bd=10,
                     padx=20,
                     pady=10)
        label.place(x=200, y=10)

        first = tk.Entry(name,
                        font=('Arial', 18),
                        relief='raised',
                        bd=5)
        first.insert(0, 'First Name')
        first.bind("<Button-1>", clear1)
        first.place(x=45, y=90)

        last = tk.Entry(name,
                        font=('Arial', 18),
                        relief='raised',
                        bd=5)
        last.insert(0, 'Last Name')
        last.bind("<Button-1>", clear2)
        last.place(x=325, y=90)

        middle = tk.Entry(name,
                          font=('Arial', 18),
                          relief='raised',
                          bd=5)
        middle.insert(0, 'Middle Name/s')
        middle.bind("<Button-1>", clear3)
        middle.place(x=200, y=140)

        button = tk.Button(name,
                           text="Continue",
                           font=('Arial', 18),
                           relief='raised',
                           command=submit)
        button.place(x=260, y=190)

    def Age():
        global age1
        global dob

        age = tk.Tk()
        age.geometry('650x250')
        age.title("INFORMATION")

        def clear1(event):
            if event.num == 1: #left mouse button
                age1.delete(0, tk.END)

        def clear2(event):
            if event.num == 1: #left mouse button
                dob.delete(0, tk.END)

        def submit():
            age.destroy()
            SpeciesAddress()

        label = tk.Label(age,
                     text=("Employee Age"),
                     font=('Arial', 18),
                     relief='raised',
                     bd=10,
                     padx=20,
                     pady=10)
        label.place(x=200, y=10)

        age1 = tk.Entry(age,
                        font=('Arial', 18),
                        relief='raised',
                        bd=5)
        age1.insert(0, 'Age')
        age1.bind("<Button-1>", clear1)
        age1.place(x=45, y=100)

        dob = tk.Entry(age,
                       font=('Arial', 18),
                       relief='raised',
                       bd=5)
        dob.insert(0, 'Date of Birth')
        dob.bind("<Button-1>", clear2)
        dob.place(x=325, y=100)

        button = tk.Button(age,
                           text="Continue",
                           font=('Arial', 18),
                           relief='raised',
                           command=submit)
        button.place(x=260, y=190)

    def SpeciesAddress():
        global species
        global address

        add = tk.Tk()
        add.geometry('650x250')
        add.title("INFORMATION")

        def clear1(event):
            if event.num == 1: #left mouse button
                address.delete(0, tk.END)

        def clear2(event):
            if event.num == 1: #left mouse button
                species.delete(0, tk.END)

        def submit():
            add.destroy()
            Temp()

        label = tk.Label(add,
                     text=("Employee Species & Address"),
                     font=('Arial', 18),
                     relief='raised',
                     bd=10,
                     padx=20,
                     pady=10)
        label.place(x=200, y=10)

        species = tk.Entry(add,
                           font=('Arial', 18),
                           relief='raised',
                           bd=5)
        species.insert(0, 'Species')
        species.bind("<Button-1>", clear1)
        species.place(x=45, y=100)

        address = tk.Entry(add,
                           font=('Arial', 18),
                           relief='raised',
                           bd=5)
        address.insert(0, 'Address')
        address.bind("<Button-1>", clear2)
        address.place(x=325, y=100)

        button = tk.Button(add,
                           text="Continue",
                           font=('Arial', 18),
                           relief='raised',
                           command=submit)
        button.place(x=260, y=190)

    def Temp():
        global age1
        global dob
        global first
        global last
        global middle

        temp = tk.Tk()
        temp.geometry('650x250')
        temp.title("INFORMATION")

        def print():
            age = age1.get()
            date = dob.get()
            namea = last.get()
            bye = first.get()
            hello = middle.get()
            specice = species.get()
            addre = address.get()

            print(f"Name {namea} {bye} {hello} {age} {date} {specice} {addre}")

        button = tk.Button(temp,
                           text="Continue",
                           font=('Arial', 18),
                           relief='raised',
                           command=print)
        button.place(x=260, y=190)

        temp.mainloop()
    employee.mainloop()

Addemployee()