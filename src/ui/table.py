from tkinter import ttk


def create_file_table(parent) -> ttk.Treeview:
    table = ttk.Treeview(parent, columns=("category", "size"), show="tree headings", selectmode="browse")
    table.heading("#0", text="File name")
    table.heading("category", text="Category")
    table.heading("size", text="Size")
    table.column("#0", width=420, anchor="w")
    table.column("category", width=170, anchor="w")
    table.column("size", width=100, anchor="e")
    return table
