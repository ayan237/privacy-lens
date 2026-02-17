# 🚀 Release Guide for PrivacyLens

This guide explains how to create releases and distribute PrivacyLens executables.

## 📋 Prerequisites

1. **Push your code** to GitHub
2. **Ensure all tests pass** locally
3. **Update version** in relevant files
4. **Test the build** locally first

## 🏗️ Local Build Testing

### Test Build Locally (Windows)
```bash
# Activate virtual environment
venv\Scripts\activate

# Install PyInstaller
pip install pyinstaller

# Run build script
python build_executable.py

# Test the executable
dist\PrivacyLens.exe
```

### Test Build Locally (macOS/Linux)
```bash
# Activate virtual environment
source venv/bin/activate

# Install PyInstaller
pip install pyinstaller

# Run build script
python build_executable.py

# Test the executable
./dist/PrivacyLens
```

## 🏷️ Creating a Release

### Method 1: Automatic Release (Recommended)

1. **Create and push a version tag:**
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```

2. **GitHub Actions will automatically:**
   - Build Windows executable
   - Build macOS executable
   - Create GitHub release
   - Upload executables as assets

3. **Monitor the build:**
   - Go to your repo → Actions tab
   - Watch the "Build and Release" workflow

### Method 2: Manual Release

1. **Build locally** using the build script
2. **Go to GitHub** → Your repo → Releases
3. **Click "Create a new release"**
4. **Fill in the details:**
   - Tag: `v1.0.0`
   - Title: `PrivacyLens v1.0.0`
   - Description: Copy from the workflow template
5. **Upload executables** as assets
6. **Publish release**

## 📝 Release Checklist

### Before Release
- [ ] All features working correctly
- [ ] UI looks good and responsive
- [ ] No console errors or warnings
- [ ] Test with different image types
- [ ] Test all detection types (faces, text, PII)
- [ ] Test export functionality
- [ ] Update README.md if needed
- [ ] Update version numbers

### During Release
- [ ] Create descriptive release notes
- [ ] Include screenshots if UI changed
- [ ] List new features and bug fixes
- [ ] Mention any breaking changes
- [ ] Include installation instructions

### After Release
- [ ] Test download links work
- [ ] Test executables on clean systems
- [ ] Update documentation if needed
- [ ] Announce on social media/forums
- [ ] Monitor for user feedback

## 🔧 Troubleshooting Builds

### Common Issues

**PyInstaller fails:**
```bash
# Clear PyInstaller cache
pyinstaller --clean PrivacyLens.spec
```

**Missing dependencies:**
```bash
# Add to hiddenimports in PrivacyLens.spec
hiddenimports=['missing_module']
```

**Large executable size:**
```bash
# Use UPX compression (already enabled)
# Or exclude unnecessary modules
excludes=['tkinter', 'matplotlib']
```

**Tesseract not found:**
- Ensure Tesseract is installed on build system
- Check path configuration in ocr_engine.py

### Build Optimization

**Reduce file size:**
- Exclude unused modules in `.spec` file
- Use UPX compression
- Remove debug symbols

**Improve startup time:**
- Use `--onefile` for single executable
- Optimize imports in Python code
- Consider `--noupx` if UPX causes issues

## 📊 Release Metrics

Track these metrics for each release:
- Download counts per platform
- User feedback and issues
- Performance improvements
- File size changes
- Build time

## 🎯 Version Numbering

Use semantic versioning (semver):
- **Major** (1.0.0): Breaking changes
- **Minor** (1.1.0): New features, backward compatible
- **Patch** (1.1.1): Bug fixes, backward compatible

Examples:
- `v1.0.0` - Initial release
- `v1.1.0` - Added new detection types
- `v1.1.1` - Fixed UI bug
- `v2.0.0` - Major UI redesign

## 🔄 Automated Release Workflow

The GitHub Actions workflow automatically:

1. **Triggers on:**
   - Version tags (`v*`)
   - Manual workflow dispatch

2. **Builds for:**
   - Windows (latest)
   - macOS (latest)

3. **Includes:**
   - Tesseract OCR installation
   - All Python dependencies
   - PyInstaller executable creation

4. **Outputs:**
   - `PrivacyLens.exe` (Windows)
   - `PrivacyLens` (macOS)
   - GitHub release with assets

## 📞 Support

If you encounter issues with releases:
1. Check GitHub Actions logs
2. Test build locally first
3. Review this guide
4. Open an issue with build logs