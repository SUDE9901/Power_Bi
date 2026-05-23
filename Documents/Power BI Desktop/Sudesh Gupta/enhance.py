from PIL import Image, ImageEnhance, ImageFilter

img = Image.open("your_image.jpg")

# Upscale
upscaled = img.resize((img.width * 2, img.height * 2), Image.LANCZOS)

# Sharpen
sharpened = upscaled.filter(ImageFilter.SHARPEN)

# Contrast boost
contrast = ImageEnhance.Contrast(sharpened).enhance(1.7)

contrast.save("enhanced.jpg")
print("Saved as enhanced.jpg")