# 🔒 PrivacyLens - AI-Powered Document & Screenshot Sanitizer

[![Build and Release](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/actions/workflows/build-release.yml/badge.svg)](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/actions/workflows/build-release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**PrivacyLens** is a modern desktop application that automatically detects and redacts sensitive information from screenshots and images before sharing. Protect your privacy with AI-powered face detection, OCR text extraction, and PII identification.

![PrivacyLens Screenshot](https://via.placeholder.com/800x500/1e1e1e/14a085?text=PrivacyLens+Modern+UI)

## ✨ Features

- 🎯 **Automatic Face Detection** - Detects and blurs faces using OpenCV
- 📝 **OCR Text Extraction** - Extracts text from images using Tesseract
- 🔍 **PII Detection** - Identifies SSN, credit cards, emails, phone numbers, IP addresses
- 🖼️ **Interactive Preview** - Visual overlay with selective redaction controls
- 🎨 **Modern Dark UI** - Beautiful, professional interface with emoji icons
- 🗑️ **EXIF Metadata Removal** - Automatically strips metadata on export
- 💾 **Multiple Export Formats** - PNG, JPEG support with clean filenames

## 📥 Download

### Latest Release
Download the latest version from [Releases](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/releases):

- **Windows**: `PrivacyLens.exe` (No installation required)
- **macOS**: `PrivacyLens` (May require security permission)

### System Requirements
- **Windows**: Windows 10/11 (64-bit)
- **macOS**: macOS 10.14+ (Mojave or later)
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 200MB free space

## 🚀 Quick Start

1. **Download** the executable for your operating system
2. **Run** PrivacyLens (no installation needed)
3. **Load Image**: Click "📁 Open Image" or drag & drop
4. **Run Detection**: Click "🔍 Run All Detections" 
5. **Review Results**: Toggle detections on/off in the side panel
6. **Export Clean**: Click "💾 Export Clean Image" to save redacted version

## 🎮 Usage Guide

### Loading Images
- Use **File → Open Image** or toolbar button
- Supports: PNG, JPEG, BMP, TIFF formats
- Drag & drop support (coming soon)

### Running Detections
- **F8** or **Detections → Run All Detections**
- Processes faces, text, and PII simultaneously
- Results appear in the detection panel

### Managing Detections
- **Toggle individual items** with checkboxes
- **Filter by type**: All, Faces, Text, PII Only
- **Bulk actions**: Enable All / Disable All buttons
- **Visual feedback**: Color-coded bounding boxes

### Exporting Results
- **Ctrl+E** or **File → Export Clean Image**
- Automatically adds "_clean" suffix
- Removes EXIF metadata
- Preserves image quality

## 🛠️ Development

### Prerequisites
```bash
# Python 3.9+
python --version

# Install dependencies
pip install -r requirements.txt

# Install Tesseract OCR
# Windows: choco install tesseract
# macOS: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr
```

### Running from Source
```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run application
python -m app.main
```

### Building Executable
```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
python build_executable.py

# Output: dist/PrivacyLens.exe (Windows) or dist/PrivacyLens (macOS)
```

## 🏗️ Architecture

```
app/
├── main.py              # Application entry point
├── gui/                 # PyQt6 user interface
│   ├── main_window.py   # Main application window
│   ├── detection_panel.py # Detection results panel
│   └── image_canvas.py  # Image display with overlays
├── core/                # Detection engines
│   ├── detection_engine.py # Main detection coordinator
│   ├── face_detector.py    # OpenCV face detection
│   ├── ocr_engine.py       # Tesseract OCR wrapper
│   ├── pii_detector.py     # PII pattern matching
│   └── redactor.py         # Image redaction methods
├── models/              # Data models
└── utils/               # Helper utilities
```

## 🎨 UI Features

- **Modern Dark Theme** with professional color palette
- **Emoji Icons** for intuitive navigation
- **Welcome Screen** with feature overview
- **Real-time Preview** with detection overlays
- **Responsive Layout** with resizable panels
- **Status Messages** with progress feedback
- **Keyboard Shortcuts** for power users

## 🔧 Configuration

### Detection Settings
- Face detection sensitivity can be adjusted in `app/core/face_detector.py`
- OCR confidence threshold in `app/core/ocr_engine.py`
- PII patterns in `app/core/pii_detector.py`

### UI Customization
- Color scheme in `app/gui/main_window.py` (`_get_modern_stylesheet()`)
- Panel layout in `app/gui/detection_panel.py`

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Guidelines
- Follow PEP 8 style guidelines
- Add type hints for new functions
- Update tests for new features
- Maintain the modern UI design language

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenCV** for computer vision capabilities
- **Tesseract OCR** for text extraction
- **PyQt6** for the modern GUI framework
- **Pillow** for image processing
- **Contributors** who help improve PrivacyLens

## 📞 Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/issues)
- 💡 **Feature Requests**: [GitHub Discussions](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/discussions)
- 📧 **Contact**: your.email@example.com

---

**⭐ Star this repository if PrivacyLens helps protect your privacy!**