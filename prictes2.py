import tkinter as tk
from tkcalendar import DateEntry
from tkinter import ttk, messagebox


class Data:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x600")
        self.root.title("Story Data")

        left = tk.Frame(self.root, bg="white", bd=10)
        left.place(width=300, height=580,x=10, y=10)

        ttk.Label(left,text="First Name").grid(row=0, column=0,sticky="w")
        self.first_name = tk.Entry(left, width=40)
        self.first_name.grid(row=1, column=0)

        ttk.Label(left,text="Last Name").grid(row=2, column=0,sticky="w")
        self.last_name = tk.Entry(left, width=40)
        self.last_name.grid(row=3, column=0)

        ttk.Label(left,text="CNIC #").grid(row=4, column=0,sticky="w")
        self.cnic = tk.Entry(left, width=40)
        self.cnic.grid(row=5, column=0)

        ttk.Label(left,text= "Phone #").grid(row=6, column=0,sticky="w")
        self.phone = tk.Entry(left, width=40)
        self.phone.grid(row=7, column=0)

        ttk.Label(left,text="Date of Birth").grid(row=8, column=0,sticky="w")
        self.birth_date = DateEntry(left, width=37,date_pattern="dd-MM-yyyy")
        self.birth_date.grid(row=9, column=0)

        ttk.Label(left,text="Gender").grid(row=10, column=0,sticky="w")
        self.gender = tk.StringVar()
        tk.Radiobutton(left,text="Male", variable=self.gender, value="M").grid(row=10, column=0,sticky="s")
        tk.Radiobutton(left,text="female",variable=self.gender, value="F").grid(row=10, column=0,sticky="e")

        tk.Button(left,text="Save",command=self.save_data).grid(row=12, column=0,sticky="w")
        tk.Button(left,text="Clear",command=self.clear_data).grid(row=12, column=0,sticky="e")


        right = tk.Frame(self.root, bg="white", bd=5)
        right.place(width=780, height=580,x=300, y=10)

        columns = ("First Name","Last Name","CNIC #","Phone #","Date Of Birth","Gender","Delete","Edit")
        self.tree = ttk.Treeview(right,columns=columns,show="headings")

        self.tree.heading("First Name",text="First Name")
        self.tree.heading("Last Name",text="Last Name")
        self.tree.heading("CNIC #",text="CNIC #")
        self.tree.heading("Phone #",text="Phone #")
        self.tree.heading("Date Of Birth",text="Date of Birth")
        self.tree.heading("Gender",text="Gender")
        self.tree.heading("Delete",text="Delete")
        self.tree.heading("Edit",text="Edit")

        self.tree.column("First Name",width=100,anchor="center")
        self.tree.column("Last Name",width=100,anchor="center")
        self.tree.column("CNIC #",width=100,anchor="center")
        self.tree.column("Phone #",width=100,anchor="center")
        self.tree.column("Date Of Birth",width=100,anchor="center")
        self.tree.column("Gender",width=100,anchor="center")
        self.tree.column("Delete",width=100,anchor="center")
        self.tree.column("Edit",width=100,anchor="center")

        self.tree.pack(fill="both",expand=True)
        self.tree.bind("<Button-1>",self.talbe)



    def save_data(self):
        store = (
            self.first_name.get(),
            self.last_name.get(),
            self.cnic.get(),
            self.phone.get(),
            self.birth_date.get(),
            self.gender.get(),
            "Delete",
            "Edit"
            )
        if store[0] == "" or store[1] == "":
            messagebox.showerror("Error","Please enter first and last name")
            return


        self.tree.insert("", "end", values=store)
        self.clear_data()

    def clear_data(self):
        self.first_name.delete(0, tk.END)
        self.last_name.delete(0, tk.END)
        self.cnic.delete(0, tk.END)
        self.phone.delete(0, tk.END)
        self.birth_date.set_date("01-01-2000")
        self.gender.set("Male")

    def talbe(self,event):
        seleted = self.tree.identify_row(event.y)
        col = self.tree.identify_column(event.x)

        if col == "#7":
            self.tree.delete(seleted)

        elif col == "#8":
            value = self.tree.item(seleted, "values")
            self.first_name.delete(0, tk.END)
            self.first_name.insert(0, value[0])

            self.last_name.delete(0, tk.END)
            self.last_name.insert(0, value[1])

            self.cnic.delete(0, tk.END)
            self.cnic.insert(0, value[2])

            self.phone.delete(0, tk.END)
            self.phone.insert(0, value[3])

            self.birth_date.set_date(value[4])
            self.gender.set(value[5])

            self.tree.delete(seleted)

root = tk.Tk()
data = Data(root)
root.mainloop()



