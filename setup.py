from setuptools import setup, find_packages


setup(
    name="privacylens",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "opencv-python>=4.10",
        "Pillow>=10.0",
        "numpy>=2.1",
        "pytesseract>=0.3.10",
        "PyQt6>=6.6",
        "piexif>=1.1",
        "tqdm>=4.66",
    ],
    entry_points={
        "console_scripts": [
            "privacylens=app.main:main",
        ],
    },
    author="PrivacyLens",
    description="AI-powered document and screenshot sanitizer",
    keywords="privacy, PII, redaction, AI, computer vision",
    python_requires=">=3.9",
)

