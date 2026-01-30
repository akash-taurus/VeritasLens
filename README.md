# VeritasLens - AI Content Verification Suite

<div align="center">

![VeritasLens](https://img.shields.io/badge/VeritasLens-v1.0-blue)
![Python](https://img.shields.io/badge/Python-3.11-green)
![React](https://img.shields.io/badge/React-18-cyan)
![License](https://img.shields.io/badge/License-MIT-yellow)

**AI-powered media verification and deepfake detection for journalists and content creators**

[Features](#features) • [Architecture](#architecture) • [Installation](#installation) • [Usage](#usage) • [Deployment](#deployment)

</div>

---

## 🎯 Problem Statement

In 2026, synthetic media and deepfakes are increasingly used to manipulate public opinion. Student journalists and average citizens lack expensive forensic tools to verify media authenticity in real-time.

## 💡 Solution

VeritasLens is a **completely free**, browser-integrated verification engine that uses multi-modal forensics to analyze images for signs of AI manipulation. It provides explainable AI (XAI) reports rather than simple "Real/Fake" binary classifications.

## ✨ Features

### 🔬 Three-Tier Analysis Pipeline

1. **Level 1: Metadata & Provenance**
   - Checks EXIF data and C2PA manifests
   - Detects AI-generation software signatures
   - Validates camera metadata

2. **Level 2: Frequency Domain Analysis**
   - Uses Discrete Cosine Transform (DCT)
   - Detects GAN artifacts and grid patterns
   - Analyzes frequency distributions

3. **Level 3: Deep Learning Inference**
   - Statistical analysis of image properties
   - Pattern detection for AI-generated content
   - Phase 2: Pre-trained deepfake detection models

### 🎨 Chrome Extension UI

- **Drag-and-drop** file upload
- **Real-time** backend health monitoring
- **Animated trust score** visualization
- **Detailed breakdowns** for each analysis level
- **Color-coded findings** and recommendations

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│       Chrome Extension (React)          │
│  - File Upload                          │
│  - Verification Report UI               │
│  - Trust Score Dashboard                │
└──────────────┬──────────────────────────┘
               │ REST API
               ▼
┌─────────────────────────────────────────┐
│       FastAPI Backend (Python)          │
│  ┌─────────────────────────────────┐   │
│  │  Level 1: Metadata Analyzer     │   │
│  │  Level 2: Frequency Analyzer    │   │
│  │  Level 3: ML Analyzer           │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │  Credibility Scorer             │   │
│  │  S = w₁M + w₂F + w₃B           │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

## 📦 Installation

### Prerequisites

- **Python 3.11+**
- **Node.js 18+**
- **npm or yarn**

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Chrome Extension Setup

```bash
cd extension

# Install dependencies
npm install

# Development mode
npm run dev

# Build for production
npm run build
```

### Load Extension in Chrome

1. Open Chrome and navigate to `chrome://extensions/`
2. Enable **Developer mode** (top right)
3. Click **Load unpacked**
4. Select the `extension/dist` folder

## 🚀 Usage

### Using the Chrome Extension

1. Click the VeritasLens icon in your browser toolbar
2. Drag and drop an image or click "Select Image"
3. Click "Analyze Image"
4. Review the verification report with:
   - Overall trust score (0-100)
   - Breakdown by analysis method
   - Key findings and recommendations

### API Endpoints

#### Health Check
```bash
GET http://localhost:8000/
```

#### Analyze Image
```bash
POST http://localhost:8000/analyze/image
Content-Type: multipart/form-data

file: <image_file>
```

**Response:**
```json
{
  "status": "success",
  "file_name": "example.jpg",
  "final_score": 67.5,
  "trust_level": "Moderate Confidence - Probably Authentic",
  "analysis": {
    "metadata": { "score": 85, "findings": [...] },
    "frequency": { "score": 70, "findings": [...] },
    "ml": { "score": 50, "findings": [...] }
  },
  "findings": [...]
}
```

## 🌐 Deployment

### Backend Deployment (Render.com - FREE)

1. Push code to GitHub
2. Go to [Render.com](https://render.com)
3. Create new **Web Service**
4. Connect your GitHub repo
5. Use these settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Plan:** Free

Alternatively, use the provided `render.yaml`:
```bash
render deploy
```

### Extension Deployment

To publish on Chrome Web Store:

1. Build the extension: `npm run build`
2. Zip the `dist` folder
3. Go to [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole)
4. Pay one-time $5 developer fee
5. Upload the zip file

For **free testing**, simply load unpacked (see Installation)!

## 🧪 Testing

### Test with Sample Images

We recommend testing with:
- AI-generated images from Midjourney, DALL-E, Stable Diffusion
- Real photos from your camera
- Screenshots from websites
- Edited photos from Photoshop

### Example Test Commands

```bash
# Backend unit tests (Phase 2)
cd backend
pytest tests/

# Check API health
curl http://localhost:8000/
```

## 📊 Technical Details

### Credibility Scoring Formula

```
S = w₁M + w₂F + w₃B

Where:
- M = Metadata/Provenance Score (0-100)
- F = Frequency Analysis Score (0-100)
- B = ML/Biometric Score (0-100)
- w₁, w₂, w₃ = Weights (default: 0.3, 0.3, 0.4)
```

### Trust Levels

| Score Range | Trust Level |
|-------------|-------------|
| 80-100 | High Confidence - Likely Authentic |
| 60-79 | Moderate Confidence - Probably Authentic |
| 40-59 | Uncertain - Manual Review Recommended |
| 20-39 | Low Confidence - Likely AI-Generated |
| 0-19 | Very High Suspicion - Likely AI-Generated |

## 🗺️ Development Roadmap

### ✅ Phase 1: Core (Complete)
- [x] FastAPI backend with three-tier analysis
- [x] Chrome extension with React UI
- [x] Metadata analyzer
- [x] Frequency analyzer
- [x] Basic ML analyzer
- [x] Credibility scoring system

### 🚧 Phase 2: Enhanced (Planned)
- [ ] Integrate pre-trained deepfake detection model from Hugging Face
- [ ] Implement Grad-CAM heatmap visualization
- [ ] Add batch processing for multiple images
- [ ] Unit tests and integration tests

### 🔮 Phase 3: Advanced (Future)
- [ ] Video analysis with biometric checks
- [ ] Eye blink frequency analysis
- [ ] Trust score dashboard with history
- [ ] Export verification reports as PDF

## 💰 Cost Breakdown

**100% FREE to run:**
- ✅ All development tools
- ✅ Backend hosting (Render.com free tier)
- ✅ Chrome extension (sideload for free)
- ✅ Pre-trained models (Hugging Face)

**Optional costs:**
- Chrome Web Store publishing: $5 one-time (if you want public distribution)
- Scaling beyond free tiers: ~$5-20/month (only if you get thousands of users)

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Hugging Face for pre-trained models
- FastAPI for the amazing framework
- React and Vite for frontend tools
- The open-source community

---

<div align="center">

**Built with ❤️ for truth and transparency**

*Fighting misinformation, one pixel at a time* 🔍

</div>
