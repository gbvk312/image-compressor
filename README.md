# Image Compressor

A simple, fast, and efficient image compression tool built with Python. This application allows you to compress images to a specified file size while maintaining good visual quality.

## Features

- **Lossy Compression**: Uses `Pillow` to compress images with adjustable quality settings.
- **Iterative Optimization**: Automatically adjusts compression quality to meet the target file size.
- **Batch Processing**: Compress multiple images at once.
- **Progress Tracking**: Real-time feedback on compression progress.
- **File Size Control**: Set a target file size (in KB or MB) and the tool will optimize the image to meet it.

## Project Structure

```text
image-compressor/
├── src/                # Source code
│   ├── utils/          # Utility modules (compressor logic)
│   └── compress_image.py # Main CLI script
├── tests/              # Unit tests
├── .agents/            # Agent workflows and rules
├── requirements.txt    # Project dependencies
├── LICENSE             # Project license
└── README.md           # Project documentation
```

## Prerequisites

- Python 3.6+
- `Pillow` library

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd image-compressor
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # .venv\Scripts\activate  # On Windows
   ```

3. Install the required dependencies:
   ```bash
   python3 -m pip install -r requirements.txt
   ```

## Usage

### Basic Compression

To compress a single image to a target size (default 500KB):

```bash
.venv/bin/python3 src/compress_image.py --image path/to/your/image.jpg
```

- `--image`: Path to the image file.
- `--target`: Target file size (default: 500).
- `--unit`: Unit for the target size (`KB` or `MB`, default: `KB`).

### Batch Compression

To compress all images in a directory:

```bash
.venv/bin/python3 src/compress_image.py --folder path/to/folder --target 1 --unit MB
```

- `--folder`: Path to the directory containing images.

### Advanced Options

```bash
.venv/bin/python3 src/compress_image.py --image path/to/image.jpg --target 2 --unit MB --step 5 --max-iterations 10
```

- `--step`: The increment/decrement step for quality adjustment (default: 5).
- `--max-iterations`: Maximum number of compression iterations (default: 10).

## Running Tests

To run the automated tests:

```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)/src && .venv/bin/python3 -m pytest tests/test_compressor.py
```

## How It Works

The tool uses an iterative approach to achieve the target file size:

1. It starts with a default quality setting (e.g., 85).
2. It compresses the image and checks the file size.
3. If the file size is larger than the target, it reduces the quality and tries again.
4. If the file size is smaller than the target, it increases the quality (up to the initial setting) to get closer to the target.
5. The process repeats until the target size is met or the maximum number of iterations is reached.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.