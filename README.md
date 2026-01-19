# Background Remover with Google Cloud Vision

A Python tool that removes backgrounds from images using Google Cloud's Vision API.

## Quick Start

### Prerequisites

- Python 3.13+
- Google Cloud project with Vision API enabled
- Google Cloud credentials configured on your machine

### Installation

```bash
# Install dependencies
pip install -e .
```

### Usage

```bash
# Basic usage (output: image_no_bg.png)
python main.py image.jpg

# With custom output path
python main.py image.jpg -o output.png

# Get help
python main.py --help
```

### Configuration

Set your Google Cloud project ID before running:

```bash
export GCP_PROJECT_ID="your-gcp-project-id"
```

Or create a `.env` file in the project directory:

```
GCP_PROJECT_ID=your-gcp-project-id
```

For detailed setup instructions, architecture information, and troubleshooting, see [CLAUDE.md](CLAUDE.md).

## Supported Formats

**Input formats:**
- JPG/JPEG
- PNG
- WebP

**Output format:** PNG (to preserve transparency)

## How It Works

The tool uses Google Cloud Vision API's object localization to:
1. Detect the main subject in your image
2. Create a mask around the detected object
3. Apply the mask to create a transparent background
4. Save the result as PNG

## License

MIT
