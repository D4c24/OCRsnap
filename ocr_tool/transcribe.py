import argparse
import logging
import sys
from pathlib import Path

from tqdm import tqdm
import easyocr


def main():
    parser = argparse.ArgumentParser(description="Batch-transcribe images using EasyOCR.")
    parser.add_argument("folder", help="Path to folder containing JPG/PNG images")
    args = parser.parse_args()

    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"Error: '{folder}' is not a valid directory.")
        sys.exit(1)

    extensions = {".jpg", ".jpeg", ".png"}
    images = sorted(
        [p for p in folder.iterdir() if p.suffix.lower() in extensions],
        key=lambda p: p.name,
    )

    if not images:
        print("No JPG/PNG images found in the specified folder.")
        sys.exit(0)

    output_path = Path("output.txt")
    errors_log_path = Path("errors.log")

    logging.basicConfig(
        filename=str(errors_log_path),
        level=logging.ERROR,
        format="%(asctime)s %(message)s",
    )

    print("Initializing EasyOCR (CPU mode)...")
    reader = easyocr.Reader(["en"], gpu=False)

    processed = 0
    skipped = 0
    output_lines = []

    for image_path in tqdm(images, desc="Transcribing", unit="img"):
        try:
            results = reader.readtext(str(image_path), detail=0)
            text = "\n".join(results)
            output_lines.append(f"=== {image_path.name} ===\n{text}\n")
            processed += 1
        except Exception as e:
            logging.error("Failed to process '%s': %s", image_path.name, e)
            skipped += 1

    output_path.write_text("\n".join(output_lines), encoding="utf-8")

    print(f"\nProcessed: {processed} | Skipped: {skipped} | Output: {output_path.resolve()}")
    if skipped:
        print(f"Errors logged to: {errors_log_path.resolve()}")


if __name__ == "__main__":
    main()
