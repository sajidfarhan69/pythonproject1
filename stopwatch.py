import tkinter as tk
import time
from threading import Thread

# ---------------- Window Setup ---------------- #
root = tk.Tk()
root.title("Floating Stopwatch ⏱️")
root.geometry("400x240+100+100")
root.overrideredirect(True)  # Removes window frame
root.config(bg="#0F172A")

# Make the background color transparent (Windows only)
root.wm_attributes("-transparentcolor", "#0F172A")
root.wm_attributes("-topmost", True)  # Always on top

# ---------------- Variables ---------------- #
running = False
counter = 0.0

# ---------------- Drag Window ---------------- #
def start_move(event):
    root.x = event.x
    root.y = event.y

def do_move(event):
    x = event.x_root - root.x
    y = event.y_root - root.y
    root.geometry(f"+{x}+{y}")

root.bind("<Button-1>", start_move)
root.bind("<B1-Motion>", do_move)

# ---------------- Display ---------------- #
display_label = tk.Label(
    root,
    text="00:00:00.00",
    font=("Poppins", 36, "bold"),
    fg="#00E6FF",
    bg="#0F172A"
)
display_label.pack(pady=30)

# ---------------- Stopwatch Logic ---------------- #
def start_stopwatch():
    global running
    if not running:
        running = True
        Thread(target=run_stopwatch, daemon=True).start()

def run_stopwatch():
    global counter, running
    start_time = time.perf_counter() - counter
    while running:
        counter = time.perf_counter() - start_time
        mins, secs = divmod(counter, 60)
        hours, mins = divmod(mins, 60)
        millis = (secs % 1) * 100
        display_label.config(text=f"{int(hours):02d}:{int(mins):02d}:{int(secs):02d}.{int(millis):02d}")
        time.sleep(0.01)

def stop_stopwatch():
    global running
    running = False

def reset_stopwatch():
    global counter, running
    running = False
    counter = 0.0
    display_label.config(text="00:00:00.00")

# ---------------- Buttons ---------------- #
btn_frame = tk.Frame(root, bg="#0F172A")
btn_frame.pack()

def make_button(text, color, command):
    return tk.Button(
        btn_frame,
        text=text,
        command=command,
        font=("Poppins", 11, "bold"),
        fg="white",
        bg=color,
        activebackground=color,
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        width=7
    )

start_btn = make_button("▶ Start", "#22C55E", start_stopwatch)
stop_btn = make_button("⏸ Stop", "#F97316", stop_stopwatch)
reset_btn = make_button("🔄 Reset", "#64748B", reset_stopwatch)
close_btn = make_button("✖", "#EF4444", root.destroy)

start_btn.grid(row=0, column=0, padx=5)
stop_btn.grid(row=0, column=1, padx=5)
reset_btn.grid(row=0, column=2, padx=5)
close_btn.grid(row=0, column=3, padx=5)

# ---------------- Footer ---------------- #
footer = tk.Label(
    root,
    text="Made by Sajid Farhan 💡",
    font=("Poppins", 8),
    fg="#A5F3FC",
    bg="#0F172A"
)
footer.pack(side="bottom", pady=8)

root.mainloop()
