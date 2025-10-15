# AI Vision Hub 🔍

**See Your Images Through AI's Eyes**

A full-stack application for object detection using YOLOv8 with a beautiful React frontend and FastAPI backend. Upload images, get real-time AI analysis, and track detection patterns through an interactive dashboard.

## 🌟 Features

- **AI-Powered Vision**: Advanced YOLOv8 object detection with real-time analysis
- **Lightning Fast**: Process images in seconds with optimized inference pipeline  
- **Privacy First**: All processing happens locally - your data never leaves your machine
- **Smart Analytics**: Track detection patterns and confidence trends over time
- **Beautiful UI**: Modern React interface with dark mode and smooth animations
- **Drag & Drop Upload**: Intuitive image upload with bounding box visualization
- **Interactive Dashboard**: Charts showing detection statistics and trends
- **Automatic Organization**: Images sorted by detected objects

## 🏗️ Architecture

```
ai-vision-hub/
├── backend/           # FastAPI server
│   ├── app.py        # Main API application
│   ├── predict.py    # YOLO inference logic
│   └── requirements.txt
├── frontend/         # React application
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── utils/
│   └── package.json
├── data/            # JSON logs storage
├── uploads/         # Uploaded images
└── sorted/          # Images sorted by detection
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+**
- **Node.js 16+** 
- **npm or yarn**

### 1. Backend Setup

**Option A: Automated Setup (Windows)**

1. Navigate to the backend directory:
```bash
cd ai-vision-hub/backend
```

2. Run the setup script:
```bash
setup.bat
```

3. **Place your YOLO model file**:
   - Copy your `yolo8s.pt` file to the `backend/` directory
   - The file should be at: `backend/yolo8s.pt`

4. Start the server:
```bash
start.bat
```

**Option B: Manual Setup**

1. **Install Python 3.8+** (if not installed):
   - Download from: https://www.python.org/downloads/
   - ⚠️ **Important**: Check "Add Python to PATH" during installation

2. Verify installation:
```bash
python check_python.py
```

3. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux
```

4. Install dependencies:
```bash
pip install -r requirements.txt
# If issues occur, try: pip install -r requirements-minimal.txt
```

5. **Place your YOLO model file**:
   - Copy your `yolo8s.pt` file to the `backend/` directory

6. Start the FastAPI server:
```bash
uvicorn app:app --reload
```

The backend will be available at: http://localhost:8000

### 2. Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
```bash
cd ai-vision-hub/frontend
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at: http://localhost:3000

## 📱 Usage

### 1. Landing Page
- Beautiful animated hero section with "See Your Images Through AI's Eyes" tagline
- Feature overview and call-to-action buttons
- Dark/light mode toggle

### 2. Upload & Analysis
- Drag and drop images or click to select
- Real-time processing with animated loader
- Bounding box visualization on detected objects
- Detection summary with confidence scores

### 3. Dashboard Analytics
- **Total Detections**: Count of all detected objects
- **Images Processed**: Number of analyzed images  
- **Unique Labels**: Different object types detected
- **Average Confidence**: Mean detection confidence score
- **Most Detected Objects**: Bar chart of frequent labels
- **Confidence Trends**: Line chart showing confidence over time
- **Detection Distribution**: Pie chart of label distribution

## 🛠️ API Endpoints

### Backend API (http://localhost:8000)

- `POST /predict` - Upload and analyze an image
- `GET /logs` - Retrieve analytics data and logs
- `DELETE /logs` - Clear all detection logs
- `GET /health` - Health check endpoint
- `GET /` - API info and version

### Example API Response

```json
{
  "success": true,
  "filename": "image.jpg",
  "detections": [
    {
      "label": "car",
      "confidence": 0.91,
      "bbox": [100, 50, 300, 200]
    }
  ],
  "total_detections": 1,
  "top_label": "car",
  "upload_path": "uploads/abc123.jpg",
  "sorted_to": "sorted/car"
}
```

## 🎨 Customization

### Adding New Object Classes
1. Replace `yolo8s.pt` with your custom-trained model
2. The system automatically detects available classes from the model

### Styling and Themes
- Modify `frontend/tailwind.config.js` for colors and styling
- Update `frontend/src/index.css` for custom CSS
- Dark mode automatically syncs with system preferences

### API Configuration
- Change backend URL in `frontend/src/utils/api.js`
- Modify confidence thresholds in `backend/predict.py`

## 🐛 Troubleshooting

### Backend Issues

**Model not found error:**
```bash
FileNotFoundError: Model file not found at backend/yolo8s.pt
```
→ Ensure `yolo8s.pt` is in the `backend/` directory

**CUDA/GPU issues:**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

**Port already in use:**
```bash
uvicorn app:app --reload --port 8001
```

### Frontend Issues

**Dependencies not installing:**
```bash
rm -rf node_modules package-lock.json
npm install
```

**Port 3000 in use:**
```bash
npm run dev -- --port 3001
```

**API connection errors:**
- Ensure backend is running on http://localhost:8000
- Check CORS settings in `backend/app.py`

## 📊 Data Storage

The application uses a simple JSON file for data persistence:

- **Detection logs**: `data/logs.json`
- **Uploaded images**: `uploads/`  
- **Sorted images**: `sorted/<label>/`

To reset all data, simply delete these directories and restart the application.

## 🔧 Development

### Backend Development
```bash
cd backend
pip install -e .
uvicorn app:app --reload --host 0.0.0.0
```

### Frontend Development  
```bash
cd frontend
npm run dev
npm run build    # Production build
npm run preview  # Preview production build
```

### Code Formatting
```bash
# Backend
black backend/
isort backend/

# Frontend  
npm run lint
npm run lint:fix
```

## 🚢 Production Deployment

### Backend (FastAPI)
```bash
pip install gunicorn
gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend (React)
```bash
npm run build
# Serve the dist/ directory with nginx or similar
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Ultralytics YOLOv8** for the object detection model
- **FastAPI** for the high-performance backend framework
- **React + Vite** for the modern frontend development experience
- **Tailwind CSS** for beautiful, responsive styling
- **Framer Motion** for smooth animations
- **Recharts** for interactive data visualizations

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Search existing GitHub issues
3. Create a new issue with detailed information
4. Include system info, error messages, and steps to reproduce

---

**Built with ❤️ for the AI community**

*Transform your visual world with cutting-edge object detection!*