# SnapScript

Batch-transcribe photos of text into plain text files using EasyOCR — no cloud, no API keys, runs fully offline.

## Overview

SnapScript is a command-line tool for converting large batches of camera-phone screenshots into a single, organized text file. It was built for cases like transcribing photos taken of a screen — slides, documents, whiteboards — where typing everything out by hand isn't practical.

- 🖼️ Processes JPG and PNG images in bulk
- 🔒 Fully offline — no API keys, no internet connection required
- 📄 Outputs one clean, organized `.txt` file
- 📊 Progress bar for long batches
- 🛠️ Logs failed images instead of crashing mid-run

## Requirements

- Python 3.8+
- pip

## Installation

```bash
git clone https://github.com/yourusername/snapscript.git
cd snapscript
pip install -r requirements.txt
```

> **Note:** EasyOCR will download its language model files on first run (a few hundred MB). After that, it works fully offline.

## Usage

```bash
python transcribe.py ./images
```

Where `./images` is a folder containing your `.jpg` / `.png` files.

### Output

- **`output.txt`** — transcribed text from all images, in sorted filename order, each separated by a header:

  ```
  --- IMG_0001.jpg ---
  <transcribed text>

  --- IMG_0002.jpg ---
  <transcribed text>
  ```

- **`errors.log`** — any images that failed to process, with the reason

### Example run

```
$ python transcribe.py ./images
Processing images: 100%|████████████████| 134/134 [03:12<00:00,  1.43s/img]

Summary:
  Processed: 131
  Skipped:   3
  Output:    output.txt
  Errors:    errors.log
```

## How it works

SnapScript uses [EasyOCR](https://github.com/JaidedAI/EasyOCR), a deep learning–based OCR engine, running on CPU by default. Images are read in sorted filename order so the output preserves your original sequence (e.g. slide order).

## Project structure

```
snapscript/
├── transcribe.py      # main script
└── requirements.txt   # dependencies
```

## Limitations

- Optimized for clean, well-lit, reasonably straight photos of text/screens
- Heavily blurred, rotated, or low-contrast images may reduce accuracy
- CPU-only processing is slower than GPU; large batches (500+ images) may take a while

## License

MIT
