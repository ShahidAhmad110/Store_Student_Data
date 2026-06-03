# # import tkinter as tk
# # from tkinter import messagebox
# # from tkinter import ttk, font
# #
# # from tkcalendar import DateEntry
# #
# # import db_helper
# #
# #
# # class Data_Store:
# #     COL_ID = "ID"
# #     COL_FIRST_NAME = "First Name"
# #     COL_LAST_NAME = "LAST_NAME"
# #     COL_CNIC = "CNIC"
# #     COL_DATE_OF_BIRTH = "DATE_OF_BIRTH"
# #     COL_GENDER = "GENDER"
# #     COL_DELETE = "DELETE"
# #     COL_EDIT = "EDIT"
# #     def __init__(self, root):
# #         self.root = root
# #         self.root.title("Store Data")
# #         self.root.geometry("1200x600")
# #         self.style = font.Font(family="Times New Roman", size=15)
# #
# #         right_frame = tk.Frame(self.root, relief="raised")
# #         right_frame.place(width=400, height=550, x=20, y=20)
# #
# #         tk.Label(right_frame, text="First Name", font=self.style, pady=5).grid(row=0, column=0, sticky="w")
# #         self.first_name = tk.Entry(right_frame, width=20, font=self.style)
# #         self.first_name.grid(row=1, column=0)
# #
# #         tk.Label(right_frame, text="Last Name", font=self.style, pady=5).grid(row=2, column=0, sticky="w")
# #         self.last_name = tk.Entry(right_frame, width=20, font=self.style)
# #         self.last_name.grid(row=3, column=0)
# #
# #         def only_numeric(P):
# #             return P.isnumeric()
# #
# #         vcnic = (root.register(only_numeric), "%P")
# #
# #         tk.Label(right_frame, text="CNIC #", font=self.style, pady=5).grid(row=4, column=0, sticky="w")
# #         self.cnic = tk.Entry(right_frame, width=20, validate="key", validatecommand=vcnic, font=self.style)
# #         self.cnic.grid(row=5, column=0)
# #
# #         tk.Label(right_frame, text="Date Of Birth", font=self.style, pady=5).grid(row=6, column=0, sticky="w")
# #         self.date_of_birth = DateEntry(right_frame, width=19, fg="black", bg="white", date_Pattern="yyyy-mm-dd",
# #                                            font=self.style)
# #         self.date_of_birth.grid(row=7, column=0)
# #
# #         tk.Button(right_frame, text="Save", command=self.save_data, font=self.style).grid(row=17, column=0, sticky="w")
# #         tk.Button(right_frame, text="Clear", command=self.clear_data, font=self.style).grid(row=17, column=0,
# #                                                                                             sticky="s")
# #
# #         self.gender = tk.StringVar()
# #         tk.Label(right_frame, text="Gender", font=self.style, pady=5).grid(row=8, column=0, sticky="w")
# #         tk.Radiobutton(right_frame, text="Male", variable=self.gender, value="M", font=self.style).grid(row=9, column=0,
# #                                                                                                             sticky="w")
# #         tk.Radiobutton(right_frame, text="Female", variable=self.gender, value="F", font=self.style).grid(row=9,
# #                                                                                                               column=0,
# #                                                                                                               sticky="e")
# #
# #         left_frame = tk.Frame(self.root, relief="raised")
# #         left_frame.place(width=900, height=550, x=250, y=20)
# #
# #         columns = (self.COL_ID,self.COL_FIRST_NAME, self.COL_LAST_NAME, self.COL_CNIC,
# #                    self.COL_DATE_OF_BIRTH, self.COL_GENDER, self.COL_DELETE, self.COL_EDIT)
# #
# #         self.tree = ttk.Treeview(left_frame, columns=columns, show="headings")
# #
# #         self.tree.heading(self.COL_ID, text="ID")
# #         self.tree.heading(self.COL_FIRST_NAME, text="First Name")
# #         self.tree.heading(self.COL_LAST_NAME, text="Last Name")
# #         self.tree.heading(self.COL_CNIC, text="CNIC #")
# #         self.tree.heading(self.COL_DATE_OF_BIRTH, text="Date Of Birth")
# #         self.tree.heading(self.COL_GENDER, text="Gender")
# #         self.tree.heading(self.COL_DELETE, text="Delete")
# #         self.tree.heading(self.COL_EDIT, text="Edit")
# #
# #         self.tree.column(self.COL_ID, width=100, anchor="center")
# #         self.tree.column(self.COL_FIRST_NAME, width=100, anchor="center")
# #         self.tree.column(self.COL_LAST_NAME, width=100, anchor="center")
# #         self.tree.column(self.COL_CNIC, width=100, anchor="center")
# #         self.tree.column(self.COL_DATE_OF_BIRTH, width=100, anchor="center")
# #         self.tree.column(self.COL_GENDER, width=100, anchor="center")
# #         self.tree.column(self.COL_DELETE, width=100, anchor="center")
# #         self.tree.column(self.COL_EDIT, width=100, anchor="center")
# #
# #
# #         self.tree.pack(fill="both", expand=True)
# #         self.tree.bind("<Button-1>", self.table)
# #
# #         # students = db_helper.get_all_students()
# #         self.load_table_data()
# #
# #     def clear_data(self):
# #
# #         self.first_name.delete(0, tk.END)
# #         self.last_name.delete(0, tk.END)
# #         self.cnic.delete(0, tk.END)
# #         self.date_of_birth.delete(0, tk.END)
# #         self.gender.set("")
# #
# #     def save_data(self):
# #         data = (
# #             self.first_name.get(),
# #             self.last_name.get(),
# #             self.cnic.get(),
# #             self.date_of_birth.get(),
# #             self.gender.get(),
# #             self.COL_DELETE,
# #             self.COL_EDIT
# #         )
# #
# #         if data[0] == "" or data[1] == "":
# #             messagebox.showerror("Error", "Please enter first and last name")
# #             return
# #
# #         db_helper.insert_student(
# #             self.first_name.get(),
# #             self.last_name.get(),
# #             self.cnic.get(),
# #             self.date_of_birth.get(),
# #             self.gender.get())
# #
# #         self.tree.insert("", tk.END, values=data)
# #         self.clear_data()
# #
# #
# #     def table(self, event):
# #         selected_item = self.tree.identify_row(event.y)
# #         col = self.tree.identify_column(event.x)
# #
# #         if not selected_item:
# #             return
# #
# #         if col == "#7":
# #             values = self.tree.item(selected_item, "values")
# #             student_id = values[0]
# #             db_helper.delete_student(student_id)
# #             self.tree.delete(selected_item)
# #
# #         elif col == "#8":
# #
# #             values = self.tree.item(selected_item, "values")
# #             self.tree.delete(selected_item)
# #
# #             self.first_name.delete(0, tk.END)
# #             self.first_name.insert(0, values[0])
# #
# #             self.last_name.delete(0, tk.END)
# #             self.last_name.insert(0, values[1])
# #
# #             self.cnic.delete(0, tk.END)
# #             self.cnic.insert(0, values[2])
# #
# #             self.gender.set(values[3])
# #             self.date_of_birth.set_date(values[4])
# #
# #             self.tree.delete(selected_item)
# #
# #
# #     def load_table_data(self):
# #         # Clear old rows
# #         for row in self.tree.get_children():
# #             self.tree.delete(row)
# #
# #         # Fetch data from DB
# #         students = db_helper.get_all_students()
# #         if not students:
# #             return
# #
# #         # Insert each row into the table
# #         for stu in students:
# #             id, first, last, cnic, dob, gender = stu[0], stu[1], stu[2], stu[3], stu[4], stu[5]
# #             self.tree.insert("", tk.END, values=(id, first, last, cnic, dob, gender, "Delete", "Edit"))
# #
# # root = tk.Tk()
# # store = Data_Store(root)
# # root.mainloop()
#

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk, font
from tkcalendar import DateEntry
import db_helper


class Data_Store:
    COL_ID = "ID"
    COL_FIRST_NAME = "First Name"
    COL_LAST_NAME = "Last Name"
    COL_CNIC = "CNIC"
    COL_DATE_OF_BIRTH = "Date Of Birth"
    COL_GENDER = "Gender"
    COL_DELETE = "Delete"
    COL_EDIT = "Edit"

    def __init__(self, root):
        self.root = root
        self.root.title("Store Data")
        self.root.geometry("1200x600")

        self.style = font.Font(family="Times New Roman", size=15)

        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        toolbar = tk.Menu(menubar, tearoff=0)
        toolbar.add_command(label="Clear All Data", command=self.clear_data)
        menubar.add_cascade(label="Tools", menu=toolbar)

        self.root.config(menu=menubar)


        # Right Frame (Form)
        right_frame = tk.Frame(self.root, relief="raised")
        right_frame.place(width=400, height=550, x=20, y=20)

        tk.Label(right_frame, text="First Name", font=self.style).grid(row=0, column=0, sticky="w")
        self.first_name = tk.Entry(right_frame, font=self.style)
        self.first_name.grid(row=1, column=0)

        tk.Label(right_frame, text="Last Name", font=self.style).grid(row=2, column=0, sticky="w")
        self.last_name = tk.Entry(right_frame, font=self.style)
        self.last_name.grid(row=3, column=0)

        tk.Label(right_frame, text="CNIC #", font=self.style).grid(row=4, column=0, sticky="w")
        self.cnic = tk.Entry(right_frame, font=self.style)
        self.cnic.grid(row=5, column=0)

        tk.Label(right_frame, text="Date Of Birth", font=self.style).grid(row=6, column=0,sticky='w')
        self.date_of_birth = DateEntry(right_frame,width=18, font=self.style, date_pattern="yyyy-mm-dd",)
        self.date_of_birth.grid(row=7, column=0)

        tk.Label(right_frame, text="Gender", font=self.style).grid(row=8, column=0, sticky="w")
        self.gender = tk.StringVar()
        tk.Radiobutton(right_frame, text="Male", variable=self.gender, value="M", font=self.style).grid(row=9, column=0, sticky="w")
        tk.Radiobutton(right_frame, text="Female", variable=self.gender, value="F", font=self.style).grid(row=9, column=0, sticky="e")

        tk.Button(right_frame, text="Save", command=self.save_data, font=self.style).grid(row=10, column=0, sticky="w")
        tk.Button(right_frame, text="Clear", command=self.clear_data, font=self.style).grid(row=10, column=0, sticky="e")

        # Left Frame (Table)
        left_frame = tk.Frame(self.root)
        left_frame.place(width=850, height=550, x=300, y=20)

        columns = (
            self.COL_ID, self.COL_FIRST_NAME, self.COL_LAST_NAME,
            self.COL_CNIC, self.COL_DATE_OF_BIRTH,
            self.COL_GENDER, self.COL_DELETE, self.COL_EDIT
        )

        self.tree = ttk.Treeview(left_frame, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=100)

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Button-1>", self.table_click)

        self.load_table_data()

    def clear_data(self):
        self.first_name.delete(0, tk.END)
        self.last_name.delete(0, tk.END)
        self.cnic.delete(0, tk.END)
        self.gender.set("")
        self.date_of_birth.set_date("2000-01-01")

    def save_data(self):
        if not self.first_name.get() or not self.last_name.get():
            messagebox.showerror("Error", "First & Last name required")
            return

        student_id = db_helper.insert_student(
            self.first_name.get(),
            self.last_name.get(),
            self.cnic.get(),
            self.date_of_birth.get(),
            self.gender.get()
        )

        self.tree.insert("", tk.END, values=(
            student_id,
            self.first_name.get(),
            self.last_name.get(),
            self.cnic.get(),
            self.date_of_birth.get(),
            self.gender.get(),
            "Delete",
            "Edit"
        ))

        self.clear_data()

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

            self.date_of_birth.set_date(values[4])
            self.gender.set(values[5])

            self.tree.delete(row)

    def load_table_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        students = db_helper.get_all_students()
        for stu in students:
            self.tree.insert("", tk.END, values=(
                stu[0], stu[1], stu[2], stu[3], stu[4], stu[5], "Delete", "Edit"))


root = tk.Tk()
app = Data_Store(root)
root.mainloop()




