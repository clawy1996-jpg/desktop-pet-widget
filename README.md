# Baby Naruto Desktop Pet Widget

A lightweight Windows desktop companion built with Python, PyQt6, and pynput.

It shows a tiny Baby Naruto desk scene as a transparent always-on-top overlay and reacts to keyboard activity.

## Features

- Transparent frameless overlay
- Always-on-top desktop pet behavior
- Idle, left-strike, right-strike, and both-active states
- Global keyboard listener
- Auto-return to idle after 150 ms
- Right-click menu to exit
- Drag to reposition

## Project structure

```text
desktop-pet-widget/
├── app.py
├── requirements.txt
├── README.md
└── assets/
    ├── naruto_idle.png
    ├── naruto_left_strike.png
    ├── naruto_right_strike.png
    └── naruto_both_active.png
```

## Windows setup

Install Python 3.10 or newer first.

Then in PowerShell inside this folder:

```powershell
py -m pip install -r requirements.txt
py app.py
```

If `py` is unavailable, use:

```powershell
python -m pip install -r requirements.txt
python app.py
```

## Build a Windows EXE

Install PyInstaller:

```powershell
py -m pip install pyinstaller
```

Build:

```powershell
py -m PyInstaller --noconfirm --windowed --onefile --name BabyNarutoDesktopPet --add-data "assets;assets" app.py
```

Your EXE will be created in:

```text
dist/BabyNarutoDesktopPet.exe
```

## Replacing the art

Swap the PNGs in `assets/` with your final transparent Baby Naruto frames.

Keep these exact filenames:

- `naruto_idle.png`
- `naruto_left_strike.png`
- `naruto_right_strike.png`
- `naruto_both_active.png`

Use 32-bit transparent PNGs with alpha preserved.

## Notes

- Left cluster keys: `Q W E A S D Z X C`
- Right cluster keys: `U I O J K L N M , . /`
- Other major typing keys fall back to the `both active` state.
- Right-click the widget to exit.
