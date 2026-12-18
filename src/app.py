import tkinter as tk

from src.ui.window import OrganizerWindow


def run() -> None:
    root = tk.Tk()
    OrganizerWindow(root)
    root.mainloop()
