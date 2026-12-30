import tkinter as tk
import time

def update_clock():
    # Current time neya
    current_time = time.strftime("%H:%M:%S")
    current_date = time.strftime("%d %B %Y, %A")

    time_label.config(text=current_time)
    date_label.config(text=current_date)

    # 1 second por abar update hobe
    window.after(1000, update_clock)

window = tk.Tk()
window.title("Digital Clock")
window.geometry("400x200")
window.config(bg="black")

time_label = tk.Label(window, text="00:00:00",
                      font=("Arial", 55, "bold"),
                      fg="cyan", bg="black")
time_label.pack(pady=25)

date_label = tk.Label(window, text="",
                      font=("Arial", 16),
                      fg="white", bg="black")
date_label.pack()

update_clock()
window.mainloop()