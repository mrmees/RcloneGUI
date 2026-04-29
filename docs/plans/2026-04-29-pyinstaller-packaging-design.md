# PyInstaller Packaging Design

## Goal

Provide a reproducible Linux desktop build that bundles Python and Tkinter so users do not need to install `python3-tk` on target machines.

## Approach

Use PyInstaller in `onedir` mode. This keeps the bundle easier to inspect and more reliable for Tcl/Tk applications than `onefile`, while still removing the target-machine Python and Tkinter dependency.

The build remains platform-specific: Linux builds are produced on Linux, Windows builds on Windows. This avoids fragile cross-compilation and keeps the first packaging pass small.

## Scope

- Add a committed PyInstaller spec file.
- Add a Linux build script that validates Tkinter on the build host and produces `dist/RcloneGUI/`.
- Add build-only requirements.
- Ignore generated build artifacts, caches, virtualenvs, and runtime logs.

## Non-Goals

- Do not bundle `rclone` yet. The app should continue to use `rclone` from `PATH` or beside the app, preserving user-controlled rclone versions and configs.
- Do not add installers, appimages, deb packages, or Windows CI in this pass.
- Do not refactor application startup or rclone discovery.

## Validation

- Run the existing folder-navigation unit tests.
- Run `python3 -m compileall -q src tests`.
- Build with `packaging/build_linux.sh`.
- Smoke test the bundled executable far enough to confirm it starts and can be terminated cleanly.
