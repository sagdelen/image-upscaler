# Image Upscaler

A Python tool for upscaling images using Lanczos resampling with clarity and texture enhancement.

## Features

- **Lanczos Resampling** - High-quality upscaling that preserves original data without AI artifacts
- **Unsharp Mask Filter** - Enhances edges and texture (ideal for canvas grain preservation)
- **Contrast Enhancement** - Subtle 5% boost for better color separation
- **TIFF Output** - Lossless compression for maximum quality

## Requirements

- Python 3.8+
- Pillow >= 9.0.0

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd image-upscaler

# Run setup script
bash setup.sh

# Or manual installation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Basic Usage

1. Place your source image in the project directory
2. Edit `upscale.py` to set your input/output filenames:

```python
file_name = "source.tiff"         # Your input file
output_name = "destination.tiff"  # Output file
```

3. Run the script:

```bash
source .venv/bin/activate
python upscale.py
```

### Custom Scale Factor

The default scale factor is 4x. You can modify it in the script:

```python
upscale_and_enhance(file_name, output_name, scale_factor=4)  # 4x upscale
upscale_and_enhance(file_name, output_name, scale_factor=2)  # 2x upscale
```

### How It Works

1. **Upscaling** - Uses Lanczos resampling to resize the image (e.g., 1000x1000 → 4000x4000)
2. **Sharpening** - Applies UnsharpMask filter (radius=2, percent=110, threshold=3)
3. **Contrast** - Adds subtle 5% contrast boost
4. **Export** - Saves as TIFF with LZW compression

## Project Structure

```
image-upscaler/
├── upscale.py          # Main upscaling script
├── requirements.txt    # Dependencies (Pillow)
├── setup.sh            # Environment setup script
├── images/             # Image storage (git-ignored)
└── README.md
```

> **Note:** The `images/` directory is git-ignored to keep the repository lightweight. Only `.gitkeep` is tracked to preserve the folder structure.

## License

MIT
