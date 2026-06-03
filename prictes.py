import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry


class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Form")
        self.root.geometry("1100x600")

        # ---------------- LEFT FRAME ----------------
        left = tk.Frame(root, bd=3, relief="ridge", padx=20, pady=20)
        left.place(x=20, y=20, width=300, height=550)

        # ---------------- FORM LABELS & ENTRIES ----------------
        tk.Label(left, text="First Name").grid(row=0, column=0, sticky="w")
        self.fname = tk.Entry(left, width=30)
        self.fname.grid(row=1, column=0, pady=5)

        tk.Label(left, text="Last Name").grid(row=2, column=0, sticky="w")
        self.lname = tk.Entry(left, width=30)
        self.lname.grid(row=3, column=0, pady=5)

        tk.Label(left, text="Father Name").grid(row=4, column=0, sticky="w")
        self.father = tk.Entry(left, width=30)
        self.father.grid(row=5, column=0, pady=5)

        # ---------------- GENDER ----------------
        tk.Label(left, text="Gender").grid(row=6, column=0, sticky="w")

        self.gender_var = tk.StringVar()
        tk.Radiobutton(left, text="M", variable=self.gender_var, value="Male").grid(row=7, column=0, sticky="w")
        tk.Radiobutton(left, text="F", variable=self.gender_var, value="Female").grid(row=7, column=0, sticky="e")

        # ---------------- DATE PICKER ----------------
        tk.Label(left, text="Date of Birth").grid(row=8, column=0, sticky="w")

        self.dob = DateEntry(left, width=27, background="black",
                             foreground="white", date_pattern="yyyy-mm-dd")
        self.dob.grid(row=9, column=0, pady=5)

        # ---------------- BUTTONS ----------------
        tk.Button(left, text="Clear", width=10, command=self.clear_form).grid(row=10, column=0, pady=20, sticky="w")
        tk.Button(left, text="Save", width=10, command=self.save_record).grid(row=10, column=0, pady=20, sticky="e")

        # ---------------- RIGHT TABLE FRAME ----------------
        right = tk.Frame(root, bd=3, relief="ridge")
        right.place(x=320, y=20, width=750, height=550)

        columns = ("fname", "lname", "father", "gender", "dob", "action1", "action2")

        self.tree = ttk.Treeview(right, columns=columns, show="headings", height=25)

        self.tree.heading("fname", text="First Name")
        self.tree.heading("lname", text="Last Name")
        self.tree.heading("father", text="Father Name")
        self.tree.heading("gender", text="Gender")
        self.tree.heading("dob", text="DOB")
        self.tree.heading("action1", text="Delete")
        self.tree.heading("action2", text="Edit")

        self.tree.column("fname", width=90)
        self.tree.column("lname", width=90)
        self.tree.column("father", width=110)
        self.tree.column("gender", width=60)
        self.tree.column("dob", width=90)
        self.tree.column("action1", width=70)
        self.tree.column("action2", width=70)

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Button-1>", self.table_click)

    # ---------------- CLEAR FORM ----------------
    def clear_form(self):
        self.fname.delete(0, tk.END)
        self.lname.delete(0, tk.END)
        self.father.delete(0, tk.END)
        self.gender_var.set("")
        self.dob.set_date("2000-01-01")

    # ---------------- SAVE STUDENT ----------------
    def save_record(self):
        data = (
            self.fname.get(),
            self.lname.get(),
            self.father.get(),
            self.gender_var.get(),
            self.dob.get(),  # <-- date picker value
            "DEL",
            "EDIT"
        )

        if data[0] == "" or data[1] == "":
            messagebox.showerror("Error", "Please fill required fields!")
            return

        self.tree.insert("", tk.END, values=data)
        self.clear_form()

    # ---------------- HANDLE DELETE / EDIT ----------------
    def table_click(self, event):
        selected_item = self.tree.identify_row(event.y)
        col = self.tree.identify_column(event.x)

        if not selected_item:
            return

        if col == "#6":  # DELETE
            self.tree.delete(selected_item)

        elif col == "#7":  # EDIT
            values = self.tree.item(selected_item, "values")

            self.fname.delete(0, tk.END)
            self.fname.insert(0, values[0])

            self.lname.delete(0, tk.END)
            self.lname.insert(0, values[1])

            self.father.delete(0, tk.END)
            self.father.insert(0, values[2])

            self.gender_var.set(values[3])

            self.dob.set_date(values[4])  # <-- load date into date picker

            self.tree.delete(selected_item)


# ---------------- RUN APP ----------------
root = tk.Tk()
app = StudentApp(root)
root.mainloop()




