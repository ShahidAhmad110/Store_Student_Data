import tkinter as tk
from tkinter import ttk, messagebox, font
from tkcalendar import DateEntry
import chat_gpt_db_helper


class DataStore:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Data Store")
        self.root.geometry("1200x600")

        self.font = font.Font(family="Times New Roman", size=14)

        # ----------- MENU BAR -----------
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        tools_menu = tk.Menu(menubar, tearoff=0)
        tools_menu.add_command(label="Clear All Data", command=self.clear_all_data)
        menubar.add_cascade(label="Tools", menu=tools_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

        # ----------- FORM -----------
        form = tk.Frame(root)
        form.place(x=20, y=20, width=350, height=550)

        tk.Label(form, text="First Name", font=self.font).pack(anchor="w")
        self.first_name = tk.Entry(form, font=self.font)
        self.first_name.pack(fill="x")

        tk.Label(form, text="Last Name", font=self.font).pack(anchor="w", pady=(10, 0))
        self.last_name = tk.Entry(form, font=self.font)
        self.last_name.pack(fill="x")

        tk.Label(form, text="CNIC", font=self.font).pack(anchor="w", pady=(10, 0))
        self.cnic = tk.Entry(form, font=self.font)
        self.cnic.pack(fill="x")

        tk.Label(form, text="Date Of Birth", font=self.font).pack(anchor="w", pady=(10, 0))
        self.dob = DateEntry(form, date_pattern="yyyy-mm-dd", font=self.font)
        self.dob.pack(fill="x")

        tk.Label(form, text="Gender", font=self.font).pack(anchor="w", pady=(10, 0))
        self.gender = tk.StringVar()
        tk.Radiobutton(form, text="Male", variable=self.gender, value="M", font=self.font).pack(anchor="w")
        tk.Radiobutton(form, text="Female", variable=self.gender, value="F", font=self.font).pack(anchor="w")

        tk.Button(form, text="Save", command=self.save, font=self.font).pack(pady=10)
        tk.Button(form, text="Clear", command=self.clear, font=self.font).pack()
        tk.Button(form, text="Clear All Data", command=self.clear_all_data, font=self.font).pack(pady=10)

        # ----------- SEARCH -----------
        search_frame = tk.Frame(root)
        search_frame.place(x=400, y=20, width=760, height=50)

        tk.Label(search_frame, text="Search:", font=self.font).pack(side="left", padx=5)
        self.search_var = tk.StringVar()
        self.search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=self.font)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=5)
        self.search_entry.bind("<KeyRelease>", self.search_data)

        # ----------- TABLE -----------
        table_frame = tk.Frame(root)
        table_frame.place(x=400, y=80, width=760, height=490)

        columns = ("ID", "First", "Last", "CNIC", "DOB", "Gender", "Delete", "Edit")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=90, anchor="center")

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Button-1>", self.table_click)

        self.load_data()

    # ----------- FUNCTIONS -----------

    def show_about(self):
        messagebox.showinfo("About", "Student Data Store App\nBuilt with Tkinter + SQLite\nBy Shahid Ahmad 🚀")

    def clear(self):
        self.first_name.delete(0, tk.END)
        self.last_name.delete(0, tk.END)
        self.cnic.delete(0, tk.END)
        self.gender.set("")
        self.dob.set_date("2000-01-01")

    def save(self):
        if not self.first_name.get() or not self.last_name.get():
            messagebox.showerror("Error", "First and Last name required")
            return

        student_id = db_helper.insert_student(
            self.first_name.get(),
            self.last_name.get(),
            self.cnic.get(),
            self.dob.get(),
            self.gender.get()
        )

        self.tree.insert("", tk.END, values=(
            student_id,
            self.first_name.get(),
            self.last_name.get(),
            self.cnic.get(),
            self.dob.get(),
            self.gender.get(),
            "Delete",
            "Edit"
        ))

        self.clear()

    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for stu in chat_gpt_db_helper.get_all_students():
            self.tree.insert("", tk.END, values=(
                stu[0], stu[1], stu[2], stu[3], stu[4], stu[5], "Delete", "Edit"
            ))

    def search_data(self, event=None):
        keyword = self.search_var.get()

        for row in self.tree.get_children():
            self.tree.delete(row)

        results = db_helper.search_students(keyword)

        for stu in results:
            self.tree.insert("", tk.END, values=(
                stu[0], stu[1], stu[2], stu[3], stu[4], stu[5], "Delete", "Edit"
            ))

    def clear_all_data(self):
        if messagebox.askyesno("Confirm", "Delete ALL records and reset ID to 1?"):
            db_helper.clear_all_students()
            self.load_data()

    def table_click(self, event):
        row = self.tree.identify_row(event.y)
        col = self.tree.identify_column(event.x)

        if not row:
            return

        values = self.tree.item(row, "values")

        if col == "#7":  # Delete
            db_helper.delete_student(values[0])
            self.tree.delete(row)

        elif col == "#8":  # Edit
            self.first_name.delete(0, tk.END)
            self.first_name.insert(0, values[1])

            self.last_name.delete(0, tk.END)
            self.last_name.insert(0, values[2])

            self.cnic.delete(0, tk.END)
            self.cnic.insert(0, values[3])

            self.dob.set_date(values[4])
            self.gender.set(values[5])

            self.tree.delete(row)


if __name__ == "__main__":
    root = tk.Tk()
    app = DataStore(root)
    root.mainloop()
