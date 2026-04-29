# PyInstaller Packaging Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Add reproducible Linux PyInstaller packaging so the app can run on target machines without separately installed Python/Tkinter.

**Architecture:** Commit a PyInstaller spec and a small Linux build script. The script validates build-host prerequisites, installs nothing implicitly, and writes generated artifacts to ignored `build/` and `dist/` directories.

**Tech Stack:** Python 3, Tkinter/Tcl/Tk, PyInstaller, Bash.

---

### Task 1: Build Metadata

**Files:**
- Create: `requirements-build.txt`
- Create: `.gitignore`

**Steps:**
1. Add `pyinstaller` as a build-only dependency.
2. Ignore virtualenvs, Python caches, runtime logs, and PyInstaller output directories.
3. Verify with `git status --short`.

### Task 2: PyInstaller Spec and Script

**Files:**
- Create: `RcloneGUI.spec`
- Create: `packaging/build_linux.sh`

**Steps:**
1. Configure the spec with `src/rclone_gui.py` as entrypoint and `src` on `pathex`.
2. Add app icon metadata where useful without requiring platform-specific installer behavior.
3. Add a Bash build script that checks `tkinter`, checks `pyinstaller`, cleans prior build output, then runs `pyinstaller --clean --noconfirm RcloneGUI.spec`.
4. Mark the script executable.
5. Verify script syntax with `bash -n packaging/build_linux.sh`.

### Task 3: Build and Smoke Test

**Files:**
- Generated only: `build/`, `dist/`, `.venv/`

**Steps:**
1. Create `.venv` and install `requirements-build.txt` if PyInstaller is unavailable.
2. Run `packaging/build_linux.sh`.
3. Confirm `dist/RcloneGUI/RcloneGUI` exists and is executable.
4. Launch it briefly with `timeout` and verify no immediate packaging import failure.

### Task 4: Verification and Publish

**Files:**
- Modified/created files from Tasks 1-2 plus docs.

**Steps:**
1. Run `PYTHONPATH=src python3 -m unittest -v tests.test_folder_navigation`.
2. Run `python3 -m compileall -q src tests`.
3. Remove generated caches/logs from verification.
4. Commit packaging support.
5. Push `bugfix/folder-navigation`.
