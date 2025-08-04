# 🖼️ Easy ASCII Art

**Easy ASCII Art** is a Python script that transforms any image into colorful character-based art using a custom font and a user-defined string.
Each character is drawn with the color of its corresponding pixel in a resized version of the original image.

## 📸 Preview

You give it a string like `"EXAMPLE"` and an image, and it produces an output like this:<br>
E X A M<br>
P L E E<br>
X A M P<br>
🖍️ But with the **original image’s colors!**

## 🚀 Features

- Uses any `.ttf` font (via Pillow)
- Fully customizable character input
- Rescales image based on font metrics
- Repaints image using colored characters
- Lightweight and dependency-free (except Pillow)

## 🧰 Requirements

- Python 3.7+
- Pillow (Python Imaging Library)

```bash
pip install pillow
```

## 🔧 Usage
```python
from PIL import ImageFont
from easyasciiart import ImageDrawer

# Load font
font = ImageFont.truetype("arial.ttf", 16)

# Define text to repeat over the image
text = "ASCIIART" # You can change this

# Create ImageDrawer instance
drawer = ImageDrawer(
    font=font,
    img_path="input.png",
    text=text,
    save_path="output.png"
)
drawer.create()
```
Make sure "arial.ttf" exists on your system, or use any other TTF font.

## 🧠 How It Works
Loads your image and calculates how many characters fit horizontally and vertically based on the font size.

Resizes the image to match this character grid.

For each pixel in the resized image, draws one character from your text using the pixel's color.

Loops the text if it runs out of characters.

Outputs the final image.


## 👨‍💻 Author
Created by Enver Sabri Özkartal.
Feel free to fork, modify, and use it for your creative text art projects!


## 📜 License
MIT License — free for personal and commercial use.


