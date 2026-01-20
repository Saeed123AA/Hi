# Photo Editor App Setup Guide

This guide outlines a simple cross-platform approach to building a photo editor app.

## Options

- **Android app:** Kotlin/Java
- **iPhone app:** Swift
- **Web app:** HTML/JS
- **Cross-platform (recommended):** Flutter (Android + iPhone from one codebase)

## Step 2) Install what you need

1. Install **Flutter SDK**.
2. Install **Android Studio**.
3. In Android Studio, install:
   - Android SDK
   - Android Emulator
4. *(Optional for iPhone)* Install **Xcode** on a Mac.

**Check setup:**

```bash
flutter doctor
```

## Step 3) Create the project

```bash
flutter create photo_editor_app
```

Open the folder in VS Code or Android Studio.

Run the app:

```bash
flutter run
```

## Step 4) Add packages (features)

In `pubspec.yaml` add packages like:

- Image picker (choose photo)
- Image editing / cropper
- Filters
- Save to gallery
- Text overlay

Then run:

```bash
flutter pub get
```

*(When you know the exact feature list, choose the best packages.)*

## Step 5) Plan the screens (simple)

**Screen 1: Home**

- Button: “Pick Image”
- Recent edits list (optional)

**Screen 2: Editor**

Tabs/buttons:

- Crop
- Adjust (brightness/contrast/saturation)
- Filters
- Text
- Save

## Step 6) Build “Pick Image”

- Add button “Pick Image”.
- Open gallery/camera.
- Load the image into memory.
- Send it to Editor screen.

## Step 7) Build Crop tool

- Open crop screen.
- User crops image.
- Replace current image with cropped result.

## Step 8) Build Adjust sliders

Add sliders for:

- Brightness
- Contrast
- Saturation

**How it works:**

When slider changes, re-render image preview with that value.

## Step 9) Add Filters

- Show a horizontal list of filter previews.
- When user taps a filter, apply it to the image.

Common filters:

- B&W
- Sepia
- Vintage
- Cinematic
- Cool/Warm

## Step 10) Add Text tool

- “Add Text” button.
- User types text.
- Show text on top of image.
- Allow:
  - drag to move
  - pinch to resize
  - color picker
  - font picker (optional)

## Step 11) Add Undo / Redo (important)

Maintain a history stack:

- Every edit pushes a new image state.
- Undo pops back.
- Redo re-applies.

## Step 12) Export / Save

- Render the final edited image (image + text overlays).
- Save as PNG/JPG.
- Save to gallery / share.

## Step 13) Permissions

Add permissions:

- Photos/Gallery access
- Storage access (Android)
- iOS photo library permissions

## Step 14) Test on real device

Test on Android phone (USB debugging).

Test on iPhone (if you have Mac).

Check:

- image loads fast
- export works
- no crashes

## Step 15) Optimize

- Reduce image size for preview (faster)
- Export in high quality
- Prevent memory crashes on large photos

## Step 16) Make an app icon + name

- App icon (1024x1024)
- Splash screen
- Name + package id

## Step 17) Build release version

**Android:**

```bash
flutter build apk
# or
flutter build appbundle
```

**iPhone:**

```bash
flutter build ios
```

## Step 18) Publish (optional)

- Google Play Console (Android)
- Apple App Store Connect (iOS)
