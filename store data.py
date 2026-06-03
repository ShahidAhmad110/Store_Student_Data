# from tkinter import *
# import tkinter
# from tkinter import ttk
# from tkinter import messagebox
#
# from tkcalendar import DateEntry
#
#
# #
# # records = []
# #
# # def save_data(tabel):
# #     first = first_name.get()
# #     last = last_name.get()
# #     cnic_ = cnic.get()
# #     dob = birth_date.get()
# #     genders = gender.get()
# #     "delete"
# #     "edit"
# #
# #     if first == "" or last == "" or cnic_ == "" or genders == "":
# #         messagebox.showerror("Error", "Please fill all fields")
# #         return
# #
# #     record = [first, last, cnic_, genders, dob]
# #     records.append(record)
# #
# #     tabel.insert("","end",values=record)
# #     clear_data()
# #
# # def clear_data():
# #     first_name.delete(0,tkinter.END)
# #     last_name.delete(0, tkinter.END)
# #     cnic.delete(0, tkinter.END)
# #     birth_date.delete(0, tkinter.END)
# #     gender.set("M")
# #
# #
# #
# # def edit_data():
# #     try:
# #         select = tabel.selection()
# #         if select == "":
# #             messagebox.showerror("Error", "Please fill all fields")
# #             return
# #         value = tabel.item(select)["values"]
# #
# #         first_name.delete(0,tkinter.END)
# #         first_name.insert(0,value[0])
# #
# #         last_name.delete(0,tkinter.END)
# #         last_name.insert(0,value[1])
# #
# #         cnic.delete(0,tkinter.END)
# #         cnic.insert(0,value[2])
# #
# #         gender.set(value[3])
# #         birth_date.delete(0,tkinter.END)
# #         birth_date.insert(0,value[4])
# #
# #
# #         tabel.delete(select)
# #     except:
# #         messagebox.showerror("Error", "Last is already empty")
# #
# #
# #
# # def delete_data():
# #     try:
# #         select = tabel.selection()
# #         if select == "":
# #             messagebox.showerror("Error", "Please select a fields")
# #             return
# #         tabel.delete(select)
# #     except:
# #         messagebox.showerror("Error", "Last is already empty")
# #
# # window = Tk()
# #
# # window.geometry("800x400")
# # window.title("Store Data")
# # window.iconbitmap("images (1).png")
# #
# #
# # ttk.Label(window, text="First Name").grid(row=0,column=0)
# # first_name = ttk.Entry(window,width=30)
# # first_name.grid(row=0, column=1)
# #
# # ttk.Label(window, text="Last Name").grid(row=1, column=0,padx=40)
# # last_name = ttk.Entry(window,width=30)
# # last_name.grid(row=1, column=1)
# # last_name.grid(row=1, column=1)
# #
# # ttk.Label(window, text="CNIC #").grid(row=2, column=0,padx=40)
# # cnic = ttk.Entry(window,width=30)
# # cnic.grid(row=2, column=1)
# #
# #
# # ttk.Label(window, text="Date Of Birth").grid(row=3, column=0,padx=40)
# # # birth_date = ttk.Entry(window)
# # # birth_date.grid(row=3, column=1)
# #
# # birth_date = DateEntry(window, width=27, background="black",foreground="white", date_pattern="yyyy-mm-dd")
# # birth_date.grid(row=3, column=1, pady=5)
# #
# #
# # gender = tkinter.StringVar(value="M")
# # ttk.Label(window, text="Gender").grid(row=4, column=0,sticky="w",padx=40,pady=5)
# #
# # tkinter.Radiobutton(window, text="Male", variable=gender, value="M").grid(row=4, column=0)
# # tkinter.Radiobutton(window, text="Female", variable=gender, value="F").grid(row=4, column=1)
# #
# #
# # save_button =Button(window, text="Save", command=lambda: save_data(tabel),bg="#a8ede2",fg="black")
# # save_button.grid(row=12, column=0)
# #
# # clear_button = tkinter.Button(window, text="Clear", command=clear_data,bg="#a8ede2",fg="black")
# # clear_button.grid(row=12, column=1)
# #
# # edit_button = tkinter.Button(window, text="Edit", command=edit_data,bg="#a8ede2",fg="black")
# # edit_button.grid(row=12, column=2)
# # delete_button = tkinter.Button(window, text="Delete", command=delete_data,bg="#a8ede2",fg="black")
# # delete_button.grid(row=12, column=3)
# #
# # columns = ("First Name", "Last Name", "CNIC #", "Gender", "Date Of Birth")
# # tabel = ttk.Treeview(window, columns=columns, show="headings")
# # for col in columns:
# #     tabel.heading(col, text=col)
# #     tabel.column(col, width=150)
# # # tabel.heading("First Name", text="First Name")
# # # tabel.heading("Last Name", text="Last Name")
# # # tabel.heading("CNIC #", text="CNIC #")
# # # tabel.heading("Gender", text="Gender")
# # # tabel.heading("Date Of Birth", text="Date Of Birth")
# # # tabel.insert("delete", text="Delete")
# # # tabel.insert("edit", text="Edit")
# # #
# # # tabel.column("First Name", width=50)
# # # tabel.column("Last Name", width=50)
# # # tabel.column("CNIC #", width=50)
# # # tabel.column("Gender", width=50)
# # # tabel.column("Date Of Birth", width=50)
# # # tabel.column("delete", width=50)
# # # tabel.column("edit", width=50)
# #
# #
# # tabel.grid(row=11, column=0, columnspan=4, pady=5, padx=25)
# # records.append(["Wasim", "Ahmad", "343534343", "M", "39843298"])
# # records.append(["Khan", "Ahmad", "343534343", "M", "39843298"])
# # records.append(["Jaan", "Ahmad", "343534343", "M", "39843298"])
# # for  i in records:
# #     tabel.insert('', "end", values=i)
# #
# # window.mainloop()
#
#
# class Fram:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Fram")
#         self.root.geometry("1200x550")
#
#         right = Frame(self.root, bd=2, relief="ridge",background="white")
#         right.place(x=20, y=20, width=250, height=500)
#
#         ttk.Label(right, text="First Name").grid(row=0, column=0, sticky="w",padx=20)
#         self.first_name = ttk.Entry(right, width=30)
#         self.first_name.grid(row=1, column=0)
#
#         ttk.Label(right, text="Last Name").grid(row=2, column=0, sticky="w",padx=20)
#         self.last_name = ttk.Entry(right, width=30)
#         self.last_name.grid(row=3, column=0)
#
#         ttk.Label(right, text="CNIC #").grid(row=4, column=0, sticky="w",padx=20)
#         self.cnic = ttk.Entry(right, width=30)
#         self.cnic.grid(row=5, column=0, padx=20)
#
#         ttk.Label(right, text="Phone #").grid(row=6, column=0, sticky="w",padx=20)
#         self.phone = ttk.Entry(right, width=30)
#         self.phone.grid(row=7, column=0, padx=20)
#
#         ttk.Label(right, text="Date Of Birth").grid(row=8, column=0, sticky="w",padx=20)
#         self.dob = DateEntry(right, width=27)
#         self.dob.grid(row=9, column=0, padx=20)
#
#         ttk.Label(right, text="Gender").grid(row=10, column=0, sticky="w",padx=20)
#         self.gender = tkinter.StringVar()
#         ttk.Radiobutton(right, text="Male", variable=self.gender, value="Male").grid(row=10, column=0, sticky="w",
#                                                                                      padx=80)
#         ttk.Radiobutton(right, text="Female", variable=self.gender, value="Female").grid(row=10, column=0, sticky="e")
#
#         ttk.Button(right, text="Save", command=self.save_data).grid(row=12, column=0, sticky="w", pady=10,padx=20)
#         ttk.Button(right, text="Clear", command=self.clear_data).grid(row=12, column=0, sticky="e", pady=10)
#
#         left = Frame(self.root, bd=2, relief="ridge")
#         left.place(x=290, y=20, width=890, height=500)
#
#         columns = ("first_name", "last_name", "cnic", "phone", "dob", "gender", "option1", "option2")
#         self.tree = ttk.Treeview(left, columns=columns, show="headings")
#
#         self.tree.heading("first_name", text="First Name")
#         self.tree.heading("last_name", text="Last Name")
#         self.tree.heading("cnic", text="CNIC #")
#         self.tree.heading("phone", text="Phone #")
#         self.tree.heading("dob", text="Date of Birth")
#         self.tree.heading("gender", text="Gender")
#         self.tree.heading("option1", text="Delete")
#         self.tree.heading("option2", text="Edit")
#
#         self.tree.column("first_name", width=100)
#         self.tree.column("last_name", width=100)
#         self.tree.column("cnic", width=100)
#         self.tree.column("phone", width=100)
#         self.tree.column("dob", width=100)
#         self.tree.column("gender", width=100)
#         self.tree.column("option1", width=100)
#         self.tree.column("option2", width=100)
#
#         self.tree.pack(fill="both", expand=True)
#         self.tree.bind("<Button-1>", self.table)
#
#     def save_data(self):
#         data = (
#             self.first_name.get(),
#             self.last_name.get(),
#             self.cnic.get(),
#             self.phone.get(),
#             self.dob.get(),
#             self.gender.get(),
#             "DEL",
#             "EDIT"
#         )
#
#         if data[0] == "" or data[1] == "":
#             messagebox.showerror("Error", "Please enter all fields")
#             return
#         self.tree.insert('', 'end', values=data)
#         self.clear_data()
#
#     def clear_data(self):
#         self.first_name.delete(0, "end")
#         self.last_name.delete(0, "end")
#         self.cnic.delete(0, "end")
#         self.phone.delete(0, "end")
#         self.dob.set_date("01-01-2000")
#         self.gender.set("Male")
#
#     def table(self, event):
#         selected = self.tree.identify_row(event.y)
#         col = self.tree.identify_column(event.x)
#
#         if not selected:
#             return
#
#         if col == "7#":
#             self.tree.delete(selected)
#
#         elif col == "8#":
#             values = self.tree.item(selected, "values")
#             self.first_name.delete(0, ttk.END)
#             self.first_name.insert(0, values[0])
#
#             self.last_name.delete(0, ttk.END)
#             self.last_name.insert(0, values[1])
#
#             self.cnic.delete(0, ttk.END)
#             self.cnic.insert(0, values[2])
#
#             self.phone.delete(0, ttk.END)
#             self.phone.insert(0, values[3])
#
#             self.dob.set_date(values[4])
#             self.gender.set(values[5])
#
#             self.tree.delete(selected)
#
#
# root = Tk()
# fram = Fram(root)
# root.mainloop()

style = ttk.Style()
style.configure("TEntry", padding=(5, 10, 5, 10))  # left, top, right, bottom


self.COL_CNIC = ttk.Entry(
    right_frame,
    width=40,
    style="TEntry",
    validate="key",
    validatecommand=vcnic
)
