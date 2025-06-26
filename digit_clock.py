from tkinter import * 
import time

root = Tk()
root.title("Digital Clock")
root.geometry("400x200")
root.configure(bg="black")

label = Label(root, font=("Arial", 50), bg="black", fg="cyan")
label.pack(pady=40)

def update_clock():
    current_time = time.strftime("%I:%M:%S %p")
    label.config(text=current_time)
    label.after(1000, update_clock)

update_clock()
root.mainloop()