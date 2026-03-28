import argparse
import sys
import os
from utils.compressor import ImageCompressor

def main():
    parser = argparse.ArgumentParser(description="Image Compression Tool")
    parser.add_argument("--image", type=str, help="Path to a single image file")
    parser.add_argument("--folder", type=str, help="Path to a directory containing images")
    parser.add_argument("--target", type=float, default=500.0, help="Target file size (default: 500KB)")
    parser.add_argument("--unit", type=str, choices=["KB", "MB"], default="KB", help="Unit for the target size (default: KB)")
    parser.add_argument("--step", type=int, default=5, help="Quality adjustment step (default: 5)")
    parser.add_argument("--max-iterations", type=int, default=10, help="Maximum number of compression iterations (default: 10)")

    args = parser.parse_args()

    if not args.image and not args.folder:
        print("Error: You must provide either --image or --folder.")
        sys.exit(1)

    # Convert target size to KB
    target_size_kb = args.target if args.unit == "KB" else args.target * 1024

    compressor = ImageCompressor(step=args.step, max_iterations=args.max_iterations)

    if args.image:
        if not os.path.isfile(args.image):
            print(f"Error: Image '{args.image}' not found.")
            sys.exit(1)
        
        print(f"Compressing {args.image}...")
        try:
            output_path, final_size = compressor.compress(args.image, target_size_kb)
            print(f"Done! Compressed image saved at: {output_path}")
            print(f"Final size: {final_size:.2f} KB")
        except Exception as e:
            print(f"Error: {e}")

    elif args.folder:
        if not os.path.isdir(args.folder):
            print(f"Error: Folder '{args.folder}' not found.")
            sys.exit(1)
        
        images = compressor.get_images_in_folder(args.folder)
        if not images:
            print(f"No image files found in '{args.folder}'.")
            sys.exit(1)
        
        print(f"Found {len(images)} images. Starting batch compression...")
        for i, image in enumerate(images):
            print(f"[{i+1}/{len(images)}] Compressing {image}...", end="\r")
            try:
                compressor.compress(image, target_size_kb)
            except Exception as e:
                print(f"\nError compressing {image}: {e}")
        print("\nBatch compression completed!")

if __name__ == "__main__":
    main()
