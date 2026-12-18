from pathlib import Path
import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


CATEGORIES = {
    "Obrazy": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".svg", ".heic", ".tif", ".tiff"},
    "Dokumenty": {".pdf", ".doc", ".docx", ".odt", ".txt", ".rtf", ".xls", ".xlsx", ".csv", ".ppt", ".pptx"},
    "Wideo": {".mp4", ".mkv", ".mov", ".avi", ".webm", ".wmv", ".m4v"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".aac", ".ogg", ".wma"},
    "Archiwa": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Instalatory": {".exe", ".msi", ".msix", ".appx"},
    "Kod": {".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".yml", ".yaml", ".cs", ".cpp", ".h", ".java"},
}


def category_for(path: Path) -> str:
    suffix = path.suffix.casefold()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "Pozostałe"


def free_path(path: Path) -> Path:
    """Return a destination path that will not overwrite an existing file."""
    if not path.exists():
        return path
    index = 2
    while True:
        candidate = path.with_name(f"{path.stem} ({index}){path.suffix}")
        if not candidate.exists():
            return candidate
        index += 1


def readable_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:.0f} {unit}" if unit == "B" else f"{value:.1f} {unit}"
        value /= 1024
    return f"{value:.1f} GB"


class OrganizerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Porządek w Pobranych")
        self.root.geometry("820x560")
        self.root.minsize(680, 440)

        downloads = Path.home() / "Downloads"
        self.folder = downloads if downloads.is_dir() else Path.home()
        self.preview: list[Path] = []
        self.last_moves: list[tuple[Path, Path]] = []

        self._build_ui()
        self.refresh_preview()

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, padding=18)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="Porządek w Pobranych", font=("Segoe UI", 19, "bold")).pack(anchor="w")
        ttk.Label(
            outer,
            text="Zobacz podgląd, wybierz folder i uporządkuj pliki jednym kliknięciem.",
        ).pack(anchor="w", pady=(3, 14))

        folder_row = ttk.Frame(outer)
        folder_row.pack(fill="x", pady=(0, 12))
        ttk.Label(folder_row, text="Folder:").pack(side="left")
        self.folder_label = ttk.Label(folder_row, text="", anchor="w")
        self.folder_label.pack(side="left", fill="x", expand=True, padx=8)
        ttk.Button(folder_row, text="Wybierz folder…", command=self.choose_folder).pack(side="right")

        columns = ("category", "size")
        self.table = ttk.Treeview(outer, columns=columns, show="tree headings", selectmode="browse")
        self.table.heading("category", text="Kategoria")
        self.table.heading("size", text="Rozmiar")
        self.table.column("#0", width=400, anchor="w")
        self.table.column("category", width=170, anchor="w")
        self.table.column("size", width=100, anchor="e")
        self.table.pack(fill="both", expand=True)

        self.status = ttk.Label(outer, text="", anchor="w")
        self.status.pack(fill="x", pady=(10, 10))

        actions = ttk.Frame(outer)
        actions.pack(fill="x")
        ttk.Button(actions, text="Otwórz folder", command=self.open_folder).pack(side="left")
        self.undo_button = ttk.Button(actions, text="Cofnij ostatnie", command=self.undo, state="disabled")
        self.undo_button.pack(side="left", padx=(8, 0))
        ttk.Button(actions, text="Odśwież podgląd", command=self.refresh_preview).pack(side="right")
        self.organize_button = ttk.Button(actions, text="Uporządkuj pliki", command=self.organize)
        self.organize_button.pack(side="right", padx=(0, 8))

    def choose_folder(self) -> None:
        chosen = filedialog.askdirectory(initialdir=str(self.folder), title="Wybierz folder do uporządkowania")
        if chosen:
            self.folder = Path(chosen)
            self.last_moves.clear()
            self.undo_button.configure(state="disabled")
            self.refresh_preview()

    def refresh_preview(self) -> None:
        self.folder_label.configure(text=str(self.folder))
        self.table.delete(*self.table.get_children())
        try:
            self.preview = sorted(
                (path for path in self.folder.iterdir() if path.is_file() and not path.is_symlink()),
                key=lambda path: path.name.casefold(),
            )
        except OSError as error:
            self.preview = []
            self.status.configure(text=f"Nie można odczytać folderu: {error}")
            self.organize_button.configure(state="disabled")
            return

        total_bytes = 0
        for path in self.preview:
            try:
                size = path.stat().st_size
            except OSError:
                size = 0
            total_bytes += size
            self.table.insert(
                "",
                "end",
                text=path.name,
                values=(category_for(path), readable_size(size)),
            )

        count = len(self.preview)
        self.status.configure(
            text=f"Podgląd: {count} plików • {readable_size(total_bytes)}. Nic nie zostanie przeniesione bez potwierdzenia."
        )
        self.organize_button.configure(state="normal" if count else "disabled")

    def organize(self) -> None:
        if not self.preview:
            return
        confirmed = messagebox.askyesno(
            "Potwierdź porządkowanie",
            f"Czy przenieść {len(self.preview)} plików do folderów według typu? "
            "Pliki nie będą usuwane, a istniejące nazwy nie zostaną nadpisane.",
            parent=self.root,
        )
        if not confirmed:
            return

        moved: list[tuple[Path, Path]] = []
        errors: list[str] = []
        for source in self.preview:
            if not source.exists() or not source.is_file():
                continue
            destination_dir = self.folder / category_for(source)
            try:
                destination_dir.mkdir(exist_ok=True)
                destination = free_path(destination_dir / source.name)
                shutil.move(str(source), str(destination))
                moved.append((source, destination))
            except OSError as error:
                errors.append(f"{source.name}: {error}")

        self.last_moves = moved
        self.undo_button.configure(state="normal" if moved else "disabled")
        self.refresh_preview()

        if errors:
            messagebox.showwarning(
                "Porządkowanie zakończone częściowo",
                f"Przeniesiono {len(moved)} plików. Nie udało się przenieść {len(errors)} plików. "
                "Szczegóły: " + "; ".join(errors[:5]),
                parent=self.root,
            )
        else:
            messagebox.showinfo("Gotowe", f"Przeniesiono {len(moved)} plików. Możesz cofnąć tę operację.", parent=self.root)

    def undo(self) -> None:
        if not self.last_moves:
            return
        restored = 0
        errors: list[str] = []
        for original, moved_to in reversed(self.last_moves):
            if not moved_to.exists():
                errors.append(f"Brak pliku: {moved_to.name}")
                continue
            try:
                destination = free_path(original)
                shutil.move(str(moved_to), str(destination))
                restored += 1
            except OSError as error:
                errors.append(f"{moved_to.name}: {error}")

        self.last_moves.clear()
        self.undo_button.configure(state="disabled")
        self.refresh_preview()
        if errors:
            messagebox.showwarning(
                "Cofnięto częściowo",
                f"Przywrócono {restored} plików. " + "; ".join(errors[:5]),
                parent=self.root,
            )
        else:
            messagebox.showinfo("Cofnięto", f"Przywrócono {restored} plików do wybranego folderu.", parent=self.root)

    def open_folder(self) -> None:
        try:
            os.startfile(str(self.folder))
        except OSError as error:
            messagebox.showerror("Nie można otworzyć folderu", str(error), parent=self.root)


if __name__ == "__main__":
    window = tk.Tk()
    OrganizerApp(window)
    window.mainloop()
