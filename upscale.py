from PIL import Image, ImageEnhance, ImageFilter
import os


def upscale_and_enhance(image_path, output_path, scale_factor=4):
    """
    Upscales an image while preserving texture and subtly enhancing clarity.
    """
    try:
        with Image.open(image_path) as img:
            print(f"Original size: {img.size}")

            # 1. Upscale using Lanczos Resampling
            # Lanczos is ideal for preserving original data without adding AI 'hallucinations'
            new_width = img.width * scale_factor
            new_height = img.height * scale_factor
            print(f"Upscaling to: {new_width}x{new_height}...")

            upscaled_img = img.resize(
                (new_width, new_height), resample=Image.Resampling.LANCZOS
            )

            # 2. Enhance Clarity and Texture (Unsharp Mask)
            # This sharpens edges and texture (canvas grain) without creating pixelated noise.
            # Radius is adjusted for the new high resolution.
            print("Enhancing clarity and texture...")
            final_img = upscaled_img.filter(
                ImageFilter.UnsharpMask(radius=2, percent=110, threshold=3)
            )

            # 3. Subtle Lighting Improvement
            # A very slight contrast boost helps separate colors and improve 'lighting' evenly.
            enhancer = ImageEnhance.Contrast(final_img)
            final_img = enhancer.enhance(1.05)  # 5% boost to avoid dramatic shifts

            # 4. Save with high quality
            final_img.save(output_path, compression="tiff_lzw")
            print(f"Success! Saved to: {output_path}")

    except Exception as e:
        print(f"An error occurred: {e}")


# Usage
file_name = "source.tiff"
output_name = "destination.tiff"

# Check if file exists before running
if os.path.exists(file_name):
    upscale_and_enhance(file_name, output_name, scale_factor=4)
else:
    print(f"File not found: {file_name}")
