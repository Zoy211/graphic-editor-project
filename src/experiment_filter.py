from PIL import Image, ImageFilter

def apply_emboss_grayscale(image_path, output_path):
    img = Image.open(image_path).convert("L")
    embossed = img.filter(ImageFilter.EMBOSS)
    embossed.save(output_path)
