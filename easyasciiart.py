from PIL import Image, ImageDraw, ImageFont

class ImageDrawer:
    """
    ImageDrawer renders an input image using colored text characters.
    
    Each pixel in a resized version of the image is replaced by a character,
    drawn with the pixel's color, onto a higher-resolution canvas.

    Attributes:
        font (ImageFont.FreeTypeFont): Font used to draw characters.
        chars (str): A string of characters used to recreate the image.
        save_path (str): Destination path to save the output image.
    """

    def __init__(self, font: ImageFont.FreeTypeFont, img_path: str, text: str, save_path: str):
        self.chars = text
        self.font = font
        self.save_path = save_path
        self.img_path = img_path
        # Measure the width and height of a single character
        bbox = font.getbbox(self.chars[0])
        self.char_width = bbox[2] - bbox[0]
        self.char_height = bbox[3] - bbox[1]

        
    def create(self):
        # Load and convert the original image to RGBA
        original_img = Image.open(self.img_path).convert("RGBA")
        original_width, original_height = original_img.size

        # Resize image to fit character grid dimensions
        resized_width = int(original_width / self.char_width)
        resized_height = int(original_height / self.char_height)
        resized_img = original_img.resize((resized_width, resized_height), Image.NEAREST)
        resized_pixels = resized_img.load()

        # Create a new blank image to draw characters
        art_image = Image.new("RGB", (original_width, original_height), color=(0, 0, 0))
        draw = ImageDraw.Draw(art_image)

        # Draw characters using pixel color from resized image
        char_index = 0
        for y in range(resized_height):
            for x in range(resized_width):
                if char_index >= len(self.chars):
                    char_index = 0

                r, g, b, a = resized_pixels[x, y]
                pos_x = x * self.char_width
                pos_y = y * self.char_height

                draw.text((pos_x, pos_y), self.chars[char_index], font=self.font, fill=(r, g, b))
                char_index += 1

        # Save the final rendered image
        art_image.save(self.save_path)
ImageDrawer(ImageFont.truetype('rubik.ttf',32), "image.png","enversion ","newframes/frame.jpg").create()