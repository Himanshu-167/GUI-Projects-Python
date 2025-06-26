import os
import csv
from tkinter import * 
from tkinter import messagebox

CSV_FILE = "expenses.csv"

# Ensure the CSV file exists before loading the GUI
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w') as file:
        pass

def add_expense():
    name = name_entry.get()
    amount = amount_entry.get()
    category = category_entry.get()

    if not name or not amount or not category:
        messagebox.showerror("Input error","Please fill all fields.")
        return
    
    try:
        amount = float(amount)

    except ValueError:
        messagebox.showerror("Invalid Amount", "Enter a valid number for amount.")
        return
    
    with open(CSV_FILE, 'a', newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, amount, category])

    
    name_entry.delete(0, END)
    amount_entry.delete(0, END)
    category_entry.delete(0, END)

    load_expenses()


def delete_expense():
    selected_index = expense_list.curselection()
    if not selected_index:
        messagebox.showwarning("No Selection", "Please select and expense to delete.")
        return

    index = selected_index[0]

    with open(CSV_FILE, 'r') as file:
        rows = list(csv.reader(file))
    
    del rows[index]

    with open(CSV_FILE, 'w', newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    load_expenses()



def load_expenses():
    expense_list.delete(0, END)
    total = 0.0

    try:
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                expense_list.insert(END, f"{row[0]} | ${row[1]} | {row[2]}")
                total += float(row[1])

    except FileExistsError:
        with open(CSV_FILE, "w") as file:
            pass
    


    
    total_label.config(text=f"Total Spent: ₹{total:.2f}")


root = Tk()
root.title("Expense Tracker")
root.geometry("400x500")
root.config(bg="#f9f9f9")

Label(root,text="Add New Expense", font=("Arial",16,"bold"), bg="#f9f9f9").pack(pady=10)

Label(root, text="Name", font=("Arial", 12), bg="#f9f9f9").pack()
name_entry = Entry(root, width=30)
name_entry.pack()

Label(root, text="Amount(₹):", font=("Arial",12), bg="#f9f9f9").pack()
amount_entry = Entry(root,width=30)
amount_entry.pack()

Label(root, text="Category:", font=("Arial",12), bg="#f9f9f9").pack()
category_entry = Entry(root,width=30)
category_entry.pack()

Button(root, text="Add Expense", command=add_expense, bg="#4CAF50", fg="white", font=("Arial", 12)).pack(pady=10)

Button(root, text="Delete Selected", command=delete_expense, bg="#f44336", fg="white", font=("Arial", 12)).pack(pady=5)


Label(root, text="Expense List", font=("Arial", 14, "bold"), bg="#f9f9f9").pack(pady=5)

expense_list = Listbox(root, width=45, height=10)
expense_list.pack(pady=5)

total_label = Label(root , text="Total Spent: ₹0.00", font=("Arial", 12, "bold"), bg="#f9f9f9", fg="blue")
total_label.pack(pady=10)

load_expenses()

root.mainloop()

