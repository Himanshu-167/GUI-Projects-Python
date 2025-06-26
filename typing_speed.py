import tkinter as tk
from tkinter import messagebox
import time 
import random

sentences = [
    "Python is a great programming language.",
    "Typing fast is a very useful skill.",
    "Practice makes a person perfect.",
    "The quick brown fox jumps over the lazy dog.",
    "Life is short, build things that matter."
]

start_time = 0
current_sentence = ""

def start_test():
    global start_time, current_sentence 
    current_sentence = random.choice(sentences)
    sentence_label.config(text=current_sentence)
    input_entry.delete(0, tk.END)
    result_label.config(text="")
    start_time = time.time()  # ✅ correct variable

def end_test():
    global start_time, current_sentence
    typed_text = input_entry.get()
    end_time = time.time()

    if not current_sentence:
        messagebox.showwarning("Start First", "Click 'Start Test' first!")
        return
    
    total_time = end_time - start_time  # ✅ correct variable usage
    total_words = len(typed_text.split())
    wpm = total_words / (total_time / 60)

    correct_chars = sum(1 for a, b in zip(typed_text, current_sentence) if a == b) 
    accuracy = (correct_chars / len(current_sentence)) * 100 if current_sentence else 0

    result_label.config(text=f"WPM: {wpm:.2f} | Accuracy: {accuracy:.2f}%")

# GUI Setup
root = tk.Tk()
root.title("Typing Speed Tester")
root.geometry("600x300")
root.configure(bg="white")

tk.Label(root, text="Typing Speed Tester", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

sentence_label = tk.Label(root, text="", font=("Arial", 14), wraplength=550, bg="white", fg="darkblue")
sentence_label.pack(pady=10)

input_entry = tk.Entry(root, font=("Arial", 14), width=60)
input_entry.pack(pady=10)

tk.Button(root, text="Start Test", command=start_test, font=("Arial", 12), bg="green", fg="white").pack(pady=5)
tk.Button(root, text="Submit", command=end_test, font=("Arial", 12), bg="blue", fg="white").pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12), bg="white")
result_label.pack(pady=10)

root.mainloop()
