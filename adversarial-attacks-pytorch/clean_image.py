from PIL import Image, ImageOps

img = Image.open("cat.jpg")          # open the photo
img = ImageOps.exif_transpose(img)   # read the "rotate 90" note and actually rotate the pixels
img = img.convert("RGB")             # make sure it's normal 3-color RGB
img.save("cat_clean.jpg", quality=95)  # save a NEW file; PIL doesn't copy the hidden data
print("Saved cat_clean.jpg, size:", img.size)
