import tkinter as tk
from tkinter import messagebox

time_left = 0
running = False

def update_timer():
    global time_left, running
    if running and time_left > 0:
        time_left -= 1
        mins, secs = divmod(time_left, 60)
        label.config(text=f"{mins:02d}:{secs:02d}")
        window.after(1000, update_timer)
    elif running and time_left == 0:
        running = False
        label.config(text="00:00")
        messagebox.showinfo("Timer", "Time sesh!")

def start_timer():
    global time_left, running
    if not running:
        if time_left == 0:
            try:
                mins = int(min_entry.get() or 0)
                secs = int(sec_entry.get() or 0)
                time_left = mins * 60 + secs
            except:
                messagebox.showerror("Error", "Number dau")
                return
        if time_left > 0:
            running = True
            update_timer()

def pause_timer():
    global running
    running = False

def reset_timer():
    global time_left, running
    running = False
    time_left = 0
    label.config(text="00:00")

window = tk.Tk()
window.title("Timer")
window.geometry("320x280")
window.config(bg="black")

label = tk.Label(window, text="00:00", font=("Arial", 50, "bold"),
                 fg="cyan", bg="black")
label.pack(pady=20)

frame = tk.Frame(window, bg="black")
frame.pack()

tk.Label(frame, text="Min:", fg="white", bg="black").grid(row=0, column=0)
min_entry = tk.Entry(frame, width=5)
min_entry.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Sec:", fg="white", bg="black").grid(row=0, column=2)
sec_entry = tk.Entry(frame, width=5)
sec_entry.grid(row=0, column=3, padx=5)

btn_frame = tk.Frame(window, bg="black")
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="Start", width=8, command=start_timer).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Pause", width=8, command=pause_timer).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Reset", width=8, command=reset_timer).grid(row=0, column=2, padx=5)

window.mainloop()