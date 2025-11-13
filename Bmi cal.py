import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        w = float(weight_entry.get())
        h = float(height_entry.get())
        if w <= 0 or h <= 0:
            raise ValueError

        bmi = w / (h * h)
        if bmi < 18.5:
            status = "Underweight"
        elif bmi < 25:
            status = "Normal"
        elif bmi < 30:
            status = "Overweight"
        else:
            status = "Obese"

        result_label.config(text=f"BMI: {bmi:.2f}\nStatus: {status}")
    except ValueError:
        messagebox.showerror("Error", "Enter valid positive numbers!")

# --- GUI setup ---
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("300x350")

tk.Label(root, text="Weight (kg):").pack(pady=3)
weight_entry = tk.Entry(root, justify="center")
weight_entry.pack()

tk.Label(root, text="Height (m):").pack(pady=3)
height_entry = tk.Entry(root, justify="center")
height_entry.pack()

tk.Button(root, text="Calculate", bg="#4CAF50", fg="white", command=calculate_bmi).pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()
