# ARGMAKER 👁️

ARGMAKER is a lightweight Python GUI tool for creating ARG / analog-horror style images.

It lets you customize an image *before* generating the final result — no cloud processing, no AI image generation, fully local.

Built to work on Chromebook Linux (Crostini), but runs on any system with Python + Tkinter.

---

## ✨ Features

- 🖼️ Works with any image format  
  (`.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`)
- 🔴 Red + Black mode  
- ⚫ Black & White mode  
- 🩸 Optional creepy text (fully editable)
- 📍 Text is placed in the bottom-left (ARG subtitle style)
- 🖥️ Simple GUI (no terminal input required)
- ✅ Custom popup with visible **OKAY** button
- 🔒 Fully offline / local processing

---

## 🧰 Requirements

- Python 3.9+
- Tkinter (included with Python)
- Pillow

---

## 📦 Installation (Linux / Chromebook)

```bash
git clone https://github.com/Chemekac/argmaker.git
cd argmaker
python3 -m venv venv
./venv/bin/pip install pillow
./venv/bin/python argmaker.py
