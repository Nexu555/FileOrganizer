from tkinter import ttk


def apply_theme(root) -> None:
    style = ttk.Style(root)
    style.configure("Title.TLabel", font=("Segoe UI", 19, "bold"))
    style.configure("Hint.TLabel", font=("Segoe UI", 10))
    style.configure("Treeview", rowheight=27)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
