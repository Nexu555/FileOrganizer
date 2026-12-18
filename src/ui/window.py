from pathlib import Path
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from src.constants import APP_NAME, MIN_WINDOW_SIZE, WINDOW_SIZE
from src.organizer.formatting import format_size
from src.organizer.mover import move_files
from src.organizer.scanner import scan_folder
from src.organizer.undo import restore_files
from src.settings import default_folder
from src.ui.dialogs import confirm_organize, show_move_result, show_restore_result
from src.ui.table import create_file_table
from src.ui.theme import apply_theme


class OrganizerWindow:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry(WINDOW_SIZE)
        self.root.minsize(*MIN_WINDOW_SIZE)
        apply_theme(root)

        self.folder = default_folder()
        self.plans = []
        self.last_moves = []
        self._build()
        self.refresh()

    def _build(self) -> None:
        outer = ttk.Frame(self.root, padding=18)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text=APP_NAME, style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            outer,
            text="Preview your files, then sort them into folders with one click.",
            style="Hint.TLabel",
        ).pack(anchor="w", pady=(3, 14))

        folder_row = ttk.Frame(outer)
        folder_row.pack(fill="x", pady=(0, 12))
        ttk.Label(folder_row, text="Folder:").pack(side="left")
        self.folder_label = ttk.Label(folder_row, text="", anchor="w")
        self.folder_label.pack(side="left", fill="x", expand=True, padx=8)
        ttk.Button(folder_row, text="Choose folder…", command=self.choose_folder).pack(side="right")

        self.table = create_file_table(outer)
        self.table.pack(fill="both", expand=True)

        self.status = ttk.Label(outer, text="", anchor="w")
        self.status.pack(fill="x", pady=(10, 10))

        actions = ttk.Frame(outer)
        actions.pack(fill="x")
        ttk.Button(actions, text="Open folder", command=self.open_folder).pack(side="left")
        self.undo_button = ttk.Button(actions, text="Undo last batch", command=self.undo, state="disabled")
        self.undo_button.pack(side="left", padx=(8, 0))
        ttk.Button(actions, text="Refresh preview", command=self.refresh).pack(side="right")
        self.organize_button = ttk.Button(actions, text="Organize files", command=self.organize)
        self.organize_button.pack(side="right", padx=(0, 8))

    def choose_folder(self) -> None:
        chosen = filedialog.askdirectory(initialdir=str(self.folder), title="Choose a folder")
        if chosen:
            self.folder = Path(chosen)
            self.last_moves.clear()
            self.undo_button.configure(state="disabled")
            self.refresh()

    def refresh(self) -> None:
        self.folder_label.configure(text=str(self.folder))
        self.table.delete(*self.table.get_children())
        try:
            self.plans = scan_folder(self.folder)
        except OSError as error:
            self.plans = []
            self.status.configure(text=f"Could not read the folder: {error}")
            self.organize_button.configure(state="disabled")
            return

        total_bytes = sum(plan.size_bytes for plan in self.plans)
        for plan in self.plans:
            self.table.insert(
                "",
                "end",
                text=plan.source.name,
                values=(plan.category, format_size(plan.size_bytes)),
            )
        count = len(self.plans)
        self.status.configure(
            text=f"Preview: {count} files • {format_size(total_bytes)}. Nothing moves until you confirm."
        )
        self.organize_button.configure(state="normal" if count else "disabled")

    def organize(self) -> None:
        if not self.plans or not confirm_organize(self.root, len(self.plans)):
            return
        self.last_moves, errors = move_files(self.plans, self.folder)
        self.undo_button.configure(state="normal" if self.last_moves else "disabled")
        self.refresh()
        show_move_result(self.root, len(self.last_moves), errors)

    def undo(self) -> None:
        if not self.last_moves:
            return
        restored, errors = restore_files(self.last_moves)
        self.last_moves = []
        self.undo_button.configure(state="disabled")
        self.refresh()
        show_restore_result(self.root, restored, errors)

    def open_folder(self) -> None:
        try:
            os.startfile(str(self.folder))
        except OSError as error:
            messagebox.showerror("Could not open folder", str(error), parent=self.root)
