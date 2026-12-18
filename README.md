# Downloads Organizer

A small Windows desktop app that sorts files in a folder into type-based subfolders. It previews the plan first, asks before moving anything, avoids overwriting files, and can undo the most recent operation.

## Features

- Groups top-level files into Images, Documents, Video, Audio, Archives, Installers, Code, and Other.
- Shows the preview, file count, and total size before changes.
- Moves files only after confirmation; it never deletes files or scans subfolders.
- Keeps same-named files by adding a number to the new filename.
- Can undo the last batch while the moved files are still present.
- Works locally and does not connect to the internet.

## Download

The repository has source code and a Windows build workflow. It does not have a published executable yet.

To build an EXE with GitHub Actions, open **Actions → Build Windows EXE → Run workflow** and download the `DownloadsOrganizer-Windows` artifact from that run. To publish an EXE in **Releases**, create a tag such as `v0.1.0`; the workflow builds the executable and attaches it to that release.

You can also build locally on Windows with Python:

1. Install PyInstaller: `python -m pip install pyinstaller==6.22.3`
2. Run: `pyinstaller --noconfirm --clean --onefile --windowed --paths . --name DownloadsOrganizer src/main.py`
3. Find the executable at `dist/DownloadsOrganizer.exe`.

## Windows warning

Windows SmartScreen may show a warning for a new or unsigned executable that does not yet have recognized publisher reputation. This is unrelated to whether the source code has a software license. The warning alone does not establish that a file is safe or malicious. Review the source before running a build. [Microsoft explains SmartScreen reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation).

This repository currently has no license granting permission to reuse or redistribute its source code.

## Project structure

The app is split into small modules under `src/`:

```text
src/
  main.py
  app.py
  constants.py
  models.py
  settings.py
  organizer/
    categories.py
    formatting.py
    mover.py
    paths.py
    scanner.py
    undo.py
  ui/
    dialogs.py
    table.py
    theme.py
    window.py
```
