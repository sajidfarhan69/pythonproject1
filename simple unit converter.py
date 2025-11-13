import tkinter as tk
from tkinter import ttk

# ------------------ Window Setup ------------------ #
root = tk.Tk()
root.title("Advanced Unit Converter")
root.geometry("400x500")
root.config(bg="#F5EDE5")  # Soft cream background

# ------------------ Frame ------------------ #
frame = tk.Frame(root, bg="#F5EDE5", highlightbackground="#D7BFAE", highlightthickness=3)
frame.pack(padx=20, pady=20, fill="both", expand=True)

# ------------------ Title ------------------ #
title_label = tk.Label(
    frame,
    text="⚙️ Unit Converter",
    font=("Poppins", 20, "bold"),
    bg="#F5EDE5",
    fg="#7A4C32"
)
title_label.pack(pady=(15, 10))

# ------------------ Entry ------------------ #
entry = tk.Entry(
    frame,
    font=("Poppins", 16),
    width=12,
    justify="center",
    bd=2,
    relief="solid"
)
entry.pack(pady=10)

# ------------------ Dropdown Menu ------------------ #
options = [
    "Km → Miles",
    "Miles → Km",
    "°C → °F",
    "°F → °C"
]
selected_option = tk.StringVar(value="Select Conversion")

dropdown = ttk.Combobox(
    frame,
    textvariable=selected_option,
    values=options,
    state="readonly",
    font=("Poppins", 12),
    justify="center"
)
dropdown.pack(pady=10)

# ------------------ Convert Function ------------------ #
def convert():
    try:
        value = float(entry.get())
        option = selected_option.get()
        result = ""

        if option == "Km → Miles":
            result = value * 0.621371
        elif option == "Miles → Km":
            result = value / 0.621371
        elif option == "°C → °F":
            result = (value * 9/5) + 32
        elif option == "°F → °C":
            result = (value - 32) * 5/9
        else:
            result_label.config(text="⚠️ Please select conversion")
            return

        result_label.config(text=f"Result: {round(result, 3)}")
    except ValueError:
        result_label.config(text="⚠️ Enter a valid number")

# ------------------ Button ------------------ #
convert_button = tk.Button(
    frame,
    text="Convert",
    command=convert,
    font=("Poppins", 14, "bold"),
    bg="#45B39D",
    fg="white",
    activebackground="#4E3629",
    activeforeground="white",
    relief="flat",
    padx=15,
    pady=3
)
convert_button.pack(pady=10)

# ------------------ Result Label ------------------ #
result_label = tk.Label(
    frame,
    text="Result:",
    font=("Poppins", 14, "bold"),
    bg="#F5EDE5",
    fg="#4E3629"
)
result_label.pack(pady=10)

# ------------------ Footer ------------------ #
footer = tk.Label(
    root,
    text="Made by Sajid Farhan 💡",
    bg="#F5EDE5",
    fg="#6B4E3D",
    font=("Poppins", 9)
)
footer.pack(side="bottom", pady=5)

root.mainloop()




