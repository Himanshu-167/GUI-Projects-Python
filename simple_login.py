from tkinter import * 

USERNAME = "admin"
PASSWORD = "1234"

root = Tk()
root.title("Login Form")
root.geometry("500x300")
root.configure(bg="#f0f0f0")

Label(root, text="Login", font=("Arial", 20)).pack(pady=10)

Label(root, text="Username:", font=("Arial", 12)).pack()
username_entry = Entry(root,width=30)
username_entry.pack()

Label(root, text="Password:", font=("Arial", 12)).pack()
password_entry = Entry(root, width=30, show="*")
password_entry.pack()

def open_dashboard():
    dashboard = Tk()
    dashboard.title("Dashboard")
    dashboard.geometry("400x200")
    Label(dashboard, text="Welcome to the Dashboard 🎉" , font=("Arial" , 16)).pack(pady=50)
    dashboard.mainloop()


def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == USERNAME and password == PASSWORD:
        root.destroy()
        open_dashboard()
        
    else:
        result_label.config(text="Invalid Credintials", fg="red")

Button(root, text="Login", command=login , font=("Arial",12) , bg="lightblue").pack(pady=10)


result_label = Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()
