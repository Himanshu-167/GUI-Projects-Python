# import libraries
import tkinter as tk
from tkinter import messagebox

# create a function
def check_voting_eligibility():
    try:
        age = int(age_entry.get())
        if age >= 18:
            messagebox.showinfo("Eligibility", "You are eligible to vote")
        else:
            messagebox.showinfo("Eligibility", "You are not eligible to vote")

    except ValueError:
        messagebox.showerror("Invalid Input","Please enter a valid age.")

            

# create Main window
root = tk.Tk()
root.title("Voting Eligibility Checker")

# set gui size
root.geometry("400x300")

# create Label
age_label = tk.Label(root,text="Enter your age:")
age_label.pack(pady=10)

# create an Entry widget
age_entry = tk.Entry(root)
age_entry.pack(pady=10)

# create a Button
check_button = tk.Button(root,text="Check Eligibility",command=check_voting_eligibility)
check_button.pack(pady=20)

root.mainloop()


