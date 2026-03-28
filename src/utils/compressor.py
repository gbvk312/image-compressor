import os
from PIL import Image
import io

class ImageCompressor:
    def __init__(self, step=5, max_iterations=10):
        self.step = step
        self.max_iterations = max_iterations

    def compress(self, image_path, target_size_kb, output_path=None):
        """
        Compresses an image to a target file size in KB.
        """
        if not output_path:
            base, ext = os.path.splitext(image_path)
            output_path = f"{base}_compressed{ext}"

        try:
            with Image.open(image_path) as img:
                # Convert RGBA to RGB if saving as JPEG
                if img.mode in ("RGBA", "P") and output_path.lower().endswith((".jpg", ".jpeg")):
                    img = img.convert("RGB")

                # Initial quality
                quality = 85
                low = 1
                high = 100
                
                for i in range(self.max_iterations):
                    # Save to a byte buffer to check size
                    buffer = io.BytesIO()
                    img.save(buffer, format=img.format if img.format else "JPEG", quality=quality, optimize=True)
                    current_size_kb = buffer.tell() / 1024

                    if abs(current_size_kb - target_size_kb) < (target_size_kb * 0.05): # Within 5%
                        break
                    
                    if current_size_kb > target_size_kb:
                        high = quality
                        quality = max(low, quality - self.step)
                    else:
                        low = quality
                        quality = min(high, quality + self.step)
                    
                    if high - low < 1:
                        break

                # Final save
                img.save(output_path, format=img.format if img.format else "JPEG", quality=quality, optimize=True)
                return output_path, os.path.getsize(output_path) / 1024

        except Exception as e:
            raise Exception(f"Failed to compress {image_path}: {e}")

    @staticmethod
    def get_images_in_folder(folder_path):
        """
        Recursively finds all image files in a folder.
        """
        valid_extensions = ('.jpg', '.jpeg', '.png', '.webp')
        image_files = []
        for root, _, files in os.walk(folder_path):
            for file in files:
                if file.lower().endswith(valid_extensions):
                    image_files.append(os.path.join(root, file))
        return image_files
