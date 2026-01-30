# 🚀 Quick Start Guide - VeritasLens

## ✅ Current Status

**Everything is ready and running!**

- ✅ Backend API is running at `http://localhost:8000`
- ✅ Extension is built in `extension/dist/`
- ✅ All dependencies installed

---

## 📝 Load the Chrome Extension

### Step 1: Open Chrome Extensions Page

1. Open Google Chrome
2. Navigate to: `chrome://extensions/`
3. Enable **Developer mode** (toggle in top-right corner)

### Step 2: Load Unpacked Extension

1. Click **"Load unpacked"** button
2. Navigate to and select: `Z:\CodeBase\VeritasLens\extension\dist`
3. Click **"Select Folder"**

### Step 3: You should see:

- ✅ VeritasLens extension with the blue gradient icon
- ✅ Extension ID assigned
- ✅ No errors in the console

---

## 🧪 Testing the Extension

### Test 1: Check Backend Connection

1. Click the VeritasLens icon in your Chrome toolbar
2. You should see a **green dot** next to "Backend Online"
3. This confirms the extension can talk to your local API

### Test 2: Test with a Real Photo

1. Find any photo from your camera on your computer
2. Drag and drop it into the VeritasLens popup
3. Click **"Analyze Image"**
4. You should see:
   - Trust score (likely 70-90 for real photos)
   - Breakdown of all three analyzers
   - Recommendations

### Test 3: Test with an AI-Generated Image

1. Download an AI image from:
   - [Lexica.art](https://lexica.art) (Stable Diffusion)
   - [Midjourney Showcase](https://midjourney.com/showcase)
   - Or use any AI art generator
2. Upload it to VeritasLens
3. You should see:
   - Lower trust score (likely 20-40)
   - Red/yellow warning indicators
   - Findings about missing metadata, resolution patterns, etc.

---

## 🔍 What to Look For

### Successful Analysis Shows:

- ✅ Animated circular progress bar (0-100)
- ✅ Color coding:
  - **Green** (70-100): Likely authentic
  - **Yellow** (40-69): Uncertain
  - **Red** (0-39): Likely AI-generated
- ✅ Three analysis cards:
  - **Blue**: Metadata (EXIF, camera info)
  - **Purple**: Frequency (DCT analysis)
  - **Pink**: ML model (statistical analysis)
- ✅ Key findings with checkmarks (✓) and warnings (⚠)
- ✅ Personalized recommendation

---

## 🐛 Troubleshooting

### Extension doesn't load?

- Make sure you selected the `dist` folder, not the `extension` folder
- Check for errors in Chrome Extensions page
- Try refreshing the extension page

### Backend offline (red dot)?

- Make sure the backend server is running
- Check terminal for errors
- Visit `http://localhost:8000/` in browser - should show JSON response

### Analysis fails?

- Check file size (must be < 10MB)
- Check file type (must be image: jpg, png, webp)
- Look at browser console (F12) for errors

---

## 📊 Understanding the Results

### High Score (70-100) 🟢
- Strong camera metadata present
- Natural frequency patterns
- Normal color variance and noise
- **Likely a real photograph**

### Medium Score (40-69) 🟡
- Missing or incomplete metadata
- Some suspicious patterns
- **Manual review recommended**

### Low Score (0-39) 🔴
- AI software markers detected
- Unusual frequency artifacts
- Common AI resolutions
- **Likely AI-generated or heavily edited**

---

## 🎯 Next Steps

1. **Test the extension** with various images
2. **Try the Swagger API docs** at `http://localhost:8000/docs`
3. **Deploy to Render.com** when ready for production
4. **Phase 2**: Integrate pre-trained deepfake models from Hugging Face

---

## 📁 Project Files

- **Backend Code**: `z:\CodeBase\VeritasLens\backend\`
- **Extension Code**: `z:\CodeBase\VeritasLens\extension\`
- **Built Extension**: `z:\CodeBase\VeritasLens\extension\dist\`
- **Documentation**: `z:\CodeBase\VeritasLens\README.md`

---

## 🛠️ Development Commands

```bash
# Backend
cd backend
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload

# Extension
cd extension
npm run dev        # Development mode
npm run build      # Production build

# API Documentation
# Visit: http://localhost:8000/docs
```

---

**🎉 You're all set! Start testing and have fun catching deepfakes!** 🔍
