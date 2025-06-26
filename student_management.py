import tkinter as tk
from tkinter import messagebox, ttk
from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb://localhost:27017")
db = client["school"]
collection = db["stds"]

# ---------- Functions ----------

def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    branch = branch_entry.get()

    if not name or not roll or not branch:
        messagebox.showerror("Input Error", "All fields are required.")
        return

    student = {
        "name": name,
        "roll": roll,
        "branch": branch
    }

    collection.insert_one(student)
    messagebox.showinfo("Success", "Student added successfully.")
    clear_entries()
    load_students()

def delete_student():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a student to delete.")
        return

    student_data = tree.item(selected)
    roll = student_data['values'][1]
    collection.delete_one({"roll": roll})
    load_students()

def load_students():
    for row in tree.get_children():
        tree.delete(row)

    for student in collection.find():
        tree.insert('', 'end', values=(student.get("name"), student.get("roll"), student.get("branch")))

def clear_entries():
    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    branch_entry.delete(0, tk.END)

# ---------- GUI ----------

root = tk.Tk()
root.title("Student Management System (MongoDB)")
root.geometry("600x400")
root.configure(bg="white")

# Labels and Entries
tk.Label(root, text="Name:", font=("Arial", 12)).place(x=20, y=20)
name_entry = tk.Entry(root, width=30)
name_entry.place(x=100, y=20)

tk.Label(root, text="Roll No:", font=("Arial", 12)).place(x=20, y=60)
roll_entry = tk.Entry(root, width=30)
roll_entry.place(x=100, y=60)

tk.Label(root, text="Branch:", font=("Arial", 12)).place(x=20, y=100)
branch_entry = tk.Entry(root, width=30)
branch_entry.place(x=100, y=100)

# Buttons
tk.Button(root, text="Add Student", command=add_student, bg="#4CAF50", fg="white", width=15).place(x=100, y=140)
tk.Button(root, text="Delete Student", command=delete_student, bg="#f44336", fg="white", width=15).place(x=250, y=140)

# Table to display students
columns = ("Name", "Roll", "Branch")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)
tree.place(x=20, y=200, width=560, height=180)

load_students()

root.mainloop()
