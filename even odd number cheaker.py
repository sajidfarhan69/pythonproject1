import tkinter as tk
from tkinter import messagebox

def check_even_odd():
    try:
        n = int(num_entry.get())
        result = f"{n} is Even" if n % 2 == 0 else f"{n} is Odd"
        result_label.config(text=result)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid integer!")

root = tk.Tk()
root.title("Even–Odd Checker")
root.geometry("280x200")

tk.Label(root, text="Enter a number:").pack(pady=5)
num_entry = tk.Entry(root, justify="center")
num_entry.pack()

tk.Button(root, text="Check", bg="#4CAF50", fg="white", command=check_even_odd).pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()
