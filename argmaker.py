import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

# =========================
# Custom OKAY popup
# =========================
def show_popup(message):
    popup = tk.Toplevel(root)
    popup.title("ARGMAKER")
    popup.geometry("300x150")
    popup.resizable(False, False)
    popup.transient(root)
    popup.grab_set()

    tk.Label(
        popup,
        text=message,
        font=("Arial", 11),
        wraplength=260
    ).pack(pady=25)

    tk.Button(
        popup,
        text="OKAY",
        width=12,
        command=popup.destroy
    ).pack(pady=5)

# =========================
# Image creation logic
# =========================
def make_image():
    if not image_path.get():
        show_popup("No image selected.")
        return

    try:
        img = Image.open(image_path.get()).convert("RGB")
    except Exception:
        show_popup("Could not open image.")
        return

    width, height = img.size
    gray = img.convert("L")

    # Mode selection
    if mode.get() == "red":
        img = Image.merge(
            "RGB",
            (gray, Image.new("L", img.size), Image.new("L", img.size))
        )
    else:
        img = gray.convert("RGB")

    # Enhance mood
    img = ImageEnhance.Brightness(img).enhance(0.65)
    img = ImageEnhance.Contrast(img).enhance(1.7)

    # Add text
    if add_text.get():
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", 36)
        except Exception:
            font = ImageFont.load_default()

        text = text_entry.get().strip() or "DO NOT LOOK BACK"
        padding = 20

        # Pillow-safe text measurement
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = padding
        y = height - text_height - padding

        # Shadow + text
        draw.text((x + 2, y + 2), text, fill=(0, 0, 0), font=font)
        draw.text((x, y), text, fill=(150, 0, 0), font=font)

    img.save("output_arg.png")
    show_popup("Saved as output_arg.png")

# =========================
# File picker
# =========================
def choose_image():
    file = filedialog.askopenfilename(
        filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.bmp")]
    )
    if file:
        image_path.set(file)

# =========================
# GUI setup
# =========================
root = tk.Tk()
root.title("ARGMAKER")
root.geometry("420x380")
root.resizable(False, False)

image_path = tk.StringVar()
mode = tk.StringVar(value="red")
add_text = tk.BooleanVar(value=True)

# =========================
# UI layout
# =========================
tk.Label(root, text="ARGMAKER", font=("Arial", 18, "bold")).pack(pady=10)
tk.Label(root, text="ARG / Analog Horror Image Tool").pack()

tk.Button(root, text="Choose Image", command=choose_image).pack(pady=10)
tk.Label(root, textvariable=image_path, wraplength=380).pack()

tk.Label(root, text="Mode").pack(pady=6)
tk.Radiobutton(root, text="Red + Black", variable=mode, value="red").pack()
tk.Radiobutton(root, text="Black & White", variable=mode, value="bw").pack()

tk.Checkbutton(root, text="Add Creepy Text", variable=add_text).pack(pady=8)

tk.Label(root, text="Text (optional)").pack()
text_entry = tk.Entry(root, width=40)
text_entry.pack(pady=4)

tk.Button(
    root,
    text="MAKE ARG IMAGE",
    bg="#8b0000",
    fg="white",
    font=("Arial", 12, "bold"),
    command=make_image
).pack(pady=20)

root.mainloop()
