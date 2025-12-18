# Livestockify Bird Analysis API

### 🚀 Overview
A FastAPI-based prototype for detecting, tracking, and estimating the weight of poultry from CCTV footage.

### 🛠️ Implementation Details
- **Detection & Tracking**: Uses **YOLOv8** for high-precision detection. Stable tracking is achieved via **BoT-SORT**, which assigns unique IDs to birds to avoid double-counting.
- **Weight Estimation**: Implemented a **Relative Weight Index** using **Bounding Box Area** ($Width \times Height$).
- **Gram Conversion**: To convert the current index to grams, a labeled dataset of known bird weights at this fixed camera height is required to train a regression model.

### 📂 API Endpoints
- `GET /health`: Returns system status.
- `POST /analyze_video`: Accepts `.mp4` files and returns JSON tracking and weight data.

### 🎬 Demo
[Link to your Google Drive video here]