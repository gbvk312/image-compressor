---
description: How to use and develop the Image Compressor project
---

# Image Compressor Workflow

This workflow provides instructions for common tasks in the Image Compressor project.

## Development

### Running Tests
To run the automated tests, use the following command from the project root:
```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)/src && .venv/bin/python3 -m pytest tests/test_compressor.py
```

### Adding New Features
1. Update `src/utils/compressor.py` with the new logic.
2. Add corresponding tests in `tests/`.
3. Update `src/compress_image.py` if the CLI interface needs changes.
4. Run tests to ensure no regressions.

## Usage

### Simple Compression
To compress an image to a target size (default 500KB):
```bash
.venv/bin/python3 src/compress_image.py --image path/to/image.jpg
```

### Batch Compression
To compress all images in a folder:
```bash
.venv/bin/python3 src/compress_image.py --folder path/to/folder --target 1024
```

### Advanced Options
Adjust quality step and max iterations:
```bash
.venv/bin/python3 src/compress_image.py --image path/to/image.jpg --target 100 --step 2 --max-iterations 20
```
