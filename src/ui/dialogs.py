from tkinter import messagebox


def confirm_organize(parent, count: int) -> bool:
    return messagebox.askyesno(
        "Confirm file organization",
        f"Move {count} files into folders based on their type? "
        "No files will be deleted or overwritten.",
        parent=parent,
    )


def show_move_result(parent, moved_count: int, errors: list[str]) -> None:
    if errors:
        messagebox.showwarning(
            "Organization partly complete",
            f"Moved {moved_count} files. {len(errors)} files could not be moved. "
            + "; ".join(errors[:5]),
            parent=parent,
        )
    else:
        messagebox.showinfo(
            "Done",
            f"Moved {moved_count} files. You can undo this operation.",
            parent=parent,
        )


def show_restore_result(parent, restored_count: int, errors: list[str]) -> None:
    if errors:
        messagebox.showwarning(
            "Undo partly complete",
            f"Restored {restored_count} files. " + "; ".join(errors[:5]),
            parent=parent,
        )
    else:
        messagebox.showinfo("Undone", f"Restored {restored_count} files.", parent=parent)
