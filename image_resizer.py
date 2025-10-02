import os
from PIL import Image

# Input and Output folders
input_folder = "images"
output_folder = "resized"

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Ask user for size and format
try:
    width = int(input("Enter new width (e.g., 300): "))
    height = int(input("Enter new height (e.g., 300): "))
    output_format = input("Enter output format (jpeg/png): ").upper()
except Exception as e:
    print("Invalid input. Using default size (300x300) and JPEG format.")
    width, height = 300, 300
    output_format = "JPEG"

new_size = (width, height)

# Loop through all files in input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif")):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path)

        # Resize the image
        img_resized = img.resize(new_size)

        # Remove extension and save in desired format
        base_name = os.path.splitext(filename)[0]
        save_path = os.path.join(output_folder, f"{base_name}.{output_format.lower()}")

        img_resized.save(save_path, output_format)
        print(f"✅ Resized and saved: {save_path}")

print("🎉 All images resized successfully!")
