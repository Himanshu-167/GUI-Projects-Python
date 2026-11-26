
import qrcode
from tkinter import *
from PIL import Image, ImageTk

def generate_qr():
    data = entry.get().strip()

    if not data:
        result_label.config(text="Enter text or link!", fg="red")
        return

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    qr_path = "qr_code.png"
    img.save(qr_path)

    display_img = img.resize((250, 250))
    display_img = ImageTk.PhotoImage(display_img)

    qr_label.config(image=display_img)
    qr_label.image = display_img

    result_label.config(text="QR code generated successfully!", fg="green")

root = Tk()
root.title("QR Code Generator")
root.geometry("400x500")
root.config(bg="white")

Label(root, text="Enter Text / URL", font=("Arial", 14), bg="white").pack(pady=10)

entry = Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=5)

Button(
    root,
    text="Generate QR Code",
    command=generate_qr,
    font=("Arial", 12),
    bg="blue",
    fg="white"
).pack(pady=10)

result_label = Label(root, text="", font=("Arial", 12), bg="white")
result_label.pack()

qr_label = Label(root, bg="white")
qr_label.pack(pady=20)

root.mainloop()
