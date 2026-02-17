PrivacyLens - AI-Powered Document & Screenshot Sanitizer
========================================================

This is the MVP implementation of **PrivacyLens**, a desktop application that
detects and redacts sensitive information (PII) from screenshots and images
before sharing. It follows the requirements described in `PrivacyLens_PRD.txt`.

### Features (MVP)

- Automatic **face detection** and blur/black-box redaction
- **OCR** text extraction from images
- **PII detection** (SSN, credit cards, emails, phone numbers, IPs)
- Interactive **desktop UI** for loading an image, running detections,
  previewing overlays, and exporting a redacted copy
- **EXIF metadata removal** on export

### Project Layout (high level)

- `app/` – application code
  - `main.py` – entry point (`python -m app.main`)
  - `gui/` – PyQt6 GUI (main window, image canvas, detection panel)
  - `core/` – detection engines (face, OCR, PII) and redactor
  - `models/` – data models (`Detection`, `ImageDocument`, `AppSettings`)
  - `utils/` – helpers, regex constants, metadata utilities
- `tests/` – unit test skeletons
- `resources/` – icons, styles, sample images

See the PRD for the full specification and roadmap.

### Quick Start

```bash
cd c:\privacy_lens
python -m venv venv
venv\Scripts\activate  # On Windows

pip install -r requirements.txt
python -m spacy download en_core_web_lg

python -m app.main
```

### Status

This codebase is structured and implemented for an MVP:

- Core detection/redaction engines are present but tuned for practicality over
  perfect recall.
- The GUI supports loading a single image, running detections, visualising
  bounding boxes, enabling/disabling detections, and exporting a redacted copy.
- Batch mode, advanced PII categories, and PDF/video support are not yet
  implemented.

