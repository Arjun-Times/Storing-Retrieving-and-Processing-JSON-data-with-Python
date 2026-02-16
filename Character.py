import os.path
import io
import requests
from PIL import Image


class Character:
    def __init__(self, name, gender, species, origin, status, image_url):
        self.name = name
        self.gender = gender
        self.species = species
        self.origin = origin
        self.status = status
        self.image_url = image_url

        # 1. Standardize the folder name (Removed the dot for better compatibility)
        self.folder = "Images"
        self.image_name = self.name.replace(" ", "") + '.png'

        # 2. Use os.path.join to build the path correctly for your OS
        self.image_path = os.path.join(self.folder, self.image_name)

    def dwn_image(self):
        # 3. Create the directory if it doesn't exist
        if not os.path.exists(self.folder):
            os.makedirs(self.folder)
            print(f"Created directory: {self.folder}")

        # 4. Download only if the file isn't already there
        if not os.path.exists(self.image_path):
            print(f"Downloading {self.name}...")
            response = requests.get(self.image_url)
            img_data = response.content

            image = Image.open(io.BytesIO(img_data))
            # Use Resampling.LANCZOS instead of ANTIALIAS for newer Pillow versions
            image = image.resize((200, 200), Image.Resampling.LANCZOS)
            image.save(self.image_path)
            print(f"{self.name} saved successfully.")

    def get_image(self):
        # 5. SAFETY: If the file is missing, download it first!
        if not os.path.exists(self.image_path):
            print("Image not found locally. Downloading now...")
            self.dwn_image()

        return Image.open(self.image_path)