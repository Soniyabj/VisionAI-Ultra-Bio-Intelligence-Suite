# AI-Powered Face Recognition Attendance System

A professional, modular, and production-ready attendance system using Python, OpenCV, and Streamlit.

## 🚀 Features
- **Real-time Face Recognition**: Detects and matches faces from webcam feed.
- **Anti-Spoofing**: Blink detection logic to prevent photo/video spoofing.
- **Automated Attendance**: Marks attendance in a CSV file with date and time.
- **Duplicate Prevention**: Prevents marking attendance multiple times on the same day.
- **Streamlit Dashboard**: User-friendly UI to view and download attendance logs.
- **Modular Architecture**: Clean separation of concerns (dataset loading, encoding, attendance management).

## 📂 Project Structure
```
attendence/
├── dataset/            # Store student images (e.g., John.jpg)
├── logs/               # System and application logs
├── utils/              # Core utility modules
│   ├── dataset_loader.py
│   ├── encoder.py
│   ├── attendance.py
│   └── anti_spoofing.py
├── main.py             # Real-time recognition entry point
├── app.py              # Streamlit dashboard
├── requirements.txt    # Project dependencies
└── README.md           # Documentation
```

## 🛠️ Setup Instructions (The Fast Way)

Since you are using Anaconda, installing into the `base` environment is very slow. **Creating a fresh environment will take minutes instead of hours.**

### 1. Create and Activate a New Environment
Run these in your terminal (one by one):
```powershell
conda create -n face_app python=3.11 -y
conda activate face_app
```

### 2. Install dlib (Fast in new environment)
```powershell
conda install -c conda-forge dlib -y
```

### 3. Install Other Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Prepare Dataset
- Create the folders if they don't exist:
```powershell
mkdir dataset, logs, utils -Force
```
- Add student images to the `dataset/` folder (e.g., `John.jpg`).

### 4. Encode Faces
```powershell
python -m utils.encoder
```

### 5. Start Attendance System
```powershell
python main.py
```

### 6. View Dashboard
**To run on Localhost:**
```powershell
streamlit run app.py
```

**To run on your Local Network (so other devices can see it):**
1. Get your Local IP (run `ipconfig` in terminal, look for IPv4 Address).
2. Run this command:
```powershell
streamlit run app.py --server.address 0.0.0.0
```
3. Now you can access it from other devices on your WiFi using `http://YOUR_IP:8501`.

## 🚀 How to Deploy to GitHub

1. **Initialize Git**:
   ```powershell
   git init
   git add .
   git commit -m "Initial commit: VisionAI Ultra"
   ```

2. **Create a Repository on GitHub**:
   - Go to [GitHub](https://github.com/new).
   - Create a repository (do not initialize with README).

3. **Link and Push**:
   ```powershell
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

> [!NOTE]
> I have already created a `.gitignore` file for you, which ensures your private student images and the `attendance.csv` file are **not** uploaded for privacy reasons.
- **Thresholds**: Adjust blink detection sensitivity in `utils/anti_spoofing.py`.
- **Logging**: Check `logs/` for system activity and errors.

## 🤝 Contributing
Feel free to fork and submit pull requests for features like multi-face tracking or database integration.
