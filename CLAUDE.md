# CLAUDE.md - Background Remover with Google Cloud Vision

## Project Overview

This project removes backgrounds from images using Google Cloud's Vision API object detection capabilities. It's a simple, single-file Python application designed for straightforward background removal tasks.

**Current State:** Implementation complete with CLI interface and Google Cloud Vision integration.

**Technology Stack:**
- Python 3.13+
- Google Cloud Vision API (`google-cloud-vision`)
- Pillow for image processing
- python-dotenv for local credential management

## Quick Start

### Prerequisites

1. **Google Cloud Project:** You must have a GCP project with Vision API enabled
2. **Credentials:** Set up authentication via one of these methods:
   - Service account JSON file: `export GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json`
   - ADC (Application Default Credentials): `gcloud auth application-default login`

### Setup & Installation

```bash
# Activate virtual environment (if using one)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e .
```

### Environment Variables

Set these environment variables before running:

```bash
export GCP_PROJECT_ID="your-gcp-project-id"
export GCP_LOCATION="us-central1"  # Optional, defaults to us-central1
```

Alternatively, create a `.env` file (never commit this):

```
GCP_PROJECT_ID=your-gcp-project-id
GCP_LOCATION=us-central1
```

The script will automatically load it using python-dotenv.

### Running the Script

```bash
# Basic usage (creates input_image_no_bg.png)
python main.py input_image.jpg

# With custom output path
python main.py input_image.jpg -o output.png

# Get help
python main.py --help
```

**Supported image formats:** `.jpg`, `.jpeg`, `.png`, `.webp`

**Output format:** Always PNG to preserve transparency

## Architecture

### Main Components

**File: `main.py`**

The entire application is contained in a single file with these key functions:

1. **`setup_google_cloud()`** (main.py:23-38)
   - Initializes Google Cloud authentication
   - Reads `GCP_PROJECT_ID` from environment
   - Loads `.env` file automatically via python-dotenv
   - Returns the project ID
   - Raises ValueError if credentials aren't properly configured

2. **`remove_background(image_path, output_path)`** (main.py:41-159)
   - Validates input image exists and has supported format
   - Loads image using Pillow and converts to RGBA for transparency
   - Calls Google Cloud Vision API's object localization feature
   - Detects the main subject in the image
   - Creates a mask based on the detected object's bounding box
   - Applies the mask to create a transparent background
   - Saves processed image as PNG to preserve transparency
   - Handles errors with descriptive messages

3. **`main()`** (main.py:162-189)
   - Parses command-line arguments
   - Orchestrates the setup and background removal process
   - Exits with appropriate status codes on error

### Google Cloud Integration

The script uses `google-cloud-vision` to access Google's Vision API:

```python
from google.cloud import vision

client = vision.ImageAnnotatorClient()
response = client.object_localization(image=vision_image)
```

The Vision API's `object_localization` feature:
- Detects objects and their locations in images
- Returns confidence scores for each detection
- Provides normalized bounding box coordinates
- Works reliably with common objects and scenes

## How It Works

1. **Image Input:** User provides an image file (JPG, PNG, WebP)
2. **Format Conversion:** Image is converted to RGBA to support transparency
3. **Object Detection:** Google Cloud Vision API identifies the main subject
4. **Mask Creation:** A mask is generated from the object's bounding box with padding
5. **Background Removal:** The mask is applied to make everything except the object transparent
6. **PNG Export:** Result is saved as PNG to preserve the transparency

## Testing

### Manual Testing

```bash
# Test with a sample image
python main.py sample.jpg

# Check that output file is created
ls -la sample_no_bg.png
```

### Error Scenarios to Test

1. **Missing image file:** `python main.py nonexistent.jpg` → FileNotFoundError
2. **Unsupported format:** `python main.py image.bmp` → ValueError about format
3. **Missing credentials:** `python main.py image.jpg` (without GCP_PROJECT_ID set) → ValueError about GCP configuration
4. **Invalid GCP credentials:** Should display error about Google Cloud authentication

## Dependencies

See `pyproject.toml` for the complete list:

- `google-cloud-vision>=3.0.0` - Google Cloud Vision API access
- `Pillow>=10.0.0` - Image processing and mask creation
- `python-dotenv>=1.0.0` - Environment variable management from .env files

## Troubleshooting

**"GCP_PROJECT_ID environment variable not set"**
- Solution: Set the environment variable before running
  ```bash
  export GCP_PROJECT_ID="your-project-id"
  ```
- Or create a `.env` file in the project directory with this value

**"Image file not found"**
- Solution: Provide the correct path to an existing image file

**"Unsupported image format"**
- Solution: Convert image to JPG, PNG, or WebP format

**Google Cloud authentication errors**
- Solution: Ensure your credentials are properly configured
  ```bash
  gcloud auth application-default login
  # or
  export GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json
  ```

**"No objects detected" warning**
- The script detected no objects in the image. This can happen with:
  - Completely abstract images
  - Very low quality images
  - Images without clear subjects
- In this case, the image is saved as-is with transparency support

## Future Improvements

- Advanced background removal using semantic segmentation
- Batch processing for multiple images
- Configuration file support for common settings
- Custom confidence thresholds for object detection
- Integration with more sophisticated image editing APIs
- Progress indicators for large image processing

## Notes for Future Development

- The project uses Python 3.13 as specified in `pyproject.toml`
- Keep implementation in single `main.py` file unless it grows significantly
- All external dependencies are listed in `pyproject.toml`—add there, not separately
- CLI interface uses standard `argparse` module
- Error messages go to stderr, status messages to stdout
- Uses `python-dotenv` to automatically load `.env` files for local development
- Vision API object localization is simple but effective for most use cases
- Consider upgrading to semantic segmentation APIs for more precise background removal if needed in the future
