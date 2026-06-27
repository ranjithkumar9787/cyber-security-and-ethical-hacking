from PIL import Image
from PIL.ExifTags import TAGS

image_path = input("Enter Image Path: ")

try:
    image = Image.open(image_path)

    exif_data = image.getexif()

    if exif_data:
        print("\nEXIF Metadata:\n")

        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            print(f"{tag}: {value}")
    else:
        print("No EXIF metadata found.")

except Exception as e:
    print("Error:", e)