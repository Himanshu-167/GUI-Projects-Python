import qrcode
from tkinter import *
from PIL import Image, ImageTk
import os

def generate_qr():
    data = entry.get()
    if not data:
        result_label.config(text="Enter text or link!", fg="red")
        return
    
    qr = qrcode.make(data)

    qr_path = "qr_code.png"
    qr.save(qr_path)

    result_label.config(text="QR code generated!", fg="green")

    img = Image.open(qr_path)
    img = img.resize(200,200)
    img = ImageTk.PhotoImage(img)

    qr_label.config(image=img)
    qr_label.image = img

root = Tk()
root.title("QR code generator")
root.geometry("400x500")
root.config(bg="white")

Label(root,text="Enter text / Url", font=("Arial", 14), bg="white").pack(pady=10)

entry = Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=5)

Button(root, text="Generate QR code", command=generate_qr, font=("Arial", 12), bg="blue", fg="white").pack(pady=10)

result_label = Label(root, text="", font=("Arial", 12) ,bg="white")
result_label.pack()

qr_label = Label(root, bg="white")
qr_label.pack(pady=20)

root.mainloop()
