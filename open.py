import tkinter as tk
import winsound
import time

root = tk.Tk()
root.title("ram be gone")
root.iconify()


def open_window(name="New Window", num=1):
    winsound.MessageBeep()
    win = tk.Toplevel(root)
    win.title(f"{name} {num}")
    tk.Label(win, text=f"{name} {num}").pack(padx=2500, pady=1000)
    return win


def open_many(name="New Window", count=10):
    for num in range(1, count + 1):
        open_window(name, num)


open_many("haha", 100)

root.mainloop()
