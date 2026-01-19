#!/usr/bin/env python3
"""
Background remover using rembg.

This script removes backgrounds from images using the rembg library,
which provides state-of-the-art background removal capabilities.
"""

import argparse
import io
import sys
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from PIL import Image
from rembg import remove

# Load environment variables from .env file if it exists
load_dotenv()


def remove_background(image_path: str, output_path: Optional[str] = None) -> str:
    """
    Remove background from an image using rembg.

    Uses advanced deep learning models to perform accurate semantic segmentation
    and background removal while preserving fine details of the subject.

    Args:
        image_path: Path to the input image file
        output_path: Optional path for the output image. If not provided,
                    saves to {input_name}_no_bg.png

    Returns:
        Path to the saved output image

    Raises:
        FileNotFoundError: If input image doesn't exist
        ValueError: If image format is not supported
    """
    # Validate input image exists
    input_file = Path(image_path)
    if not input_file.exists():
        raise FileNotFoundError(f"Image file not found: {image_path}")

    # Validate image format
    supported_formats = {".jpg", ".jpeg", ".png", ".webp"}
    if input_file.suffix.lower() not in supported_formats:
        raise ValueError(
            f"Unsupported image format: {input_file.suffix}. "
            f"Supported formats: {', '.join(supported_formats)}"
        )

    # Determine output path (always PNG to support transparency)
    if output_path is None:
        output_path = str(input_file.parent / f"{input_file.stem}_no_bg.png")

    print(f"Processing image: {image_path}")

    try:
        # Load the original image for info
        image = Image.open(image_path)
        print(f"Image loaded: {image.size[0]}x{image.size[1]} pixels")

        # Read image data
        with open(image_path, "rb") as f:
            input_data = f.read()

        # Remove background
        print("Removing background...")
        output_data = remove(input_data)

        # Save the result
        output_image = Image.open(io.BytesIO(output_data))
        output_image.save(output_path)

        print(f"✓ Image saved to: {output_path}")
        return output_path

    except FileNotFoundError as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        raise
    except ValueError as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        raise
    except Exception as e:
        print(
            f"✗ Error processing image: {e}",
            file=sys.stderr,
        )
        raise


def main() -> None:
    """Parse arguments and run background removal."""
    parser = argparse.ArgumentParser(
        description="Remove background from images using rembg"
    )
    parser.add_argument("image", help="Path to the input image file")
    parser.add_argument(
        "-o",
        "--output",
        help="Path for the output image (default: input_name_no_bg.png)",
    )

    args = parser.parse_args()

    try:
        output = remove_background(args.image, args.output)
        print(f"\nSuccess! Background-removed image saved to: {output}")
    except (FileNotFoundError, ValueError) as e:
        sys.exit(1)
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
