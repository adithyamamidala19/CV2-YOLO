# 🎥 Real-Time Video Recording & YOLOv8 Object Segmentation

A Python-based computer vision project that combines **webcam video recording** with **real-time object detection and segmentation** using the **YOLOv8 Segmentation Model**.

## 🚀 Features

- 📹 Record live webcam video
- 💾 Save recorded video in AVI format
- 🤖 Perform real-time object detection
- 🎯 Display segmented objects using YOLOv8
- ⚡ Live webcam inference with OpenCV
- ⌨️ Press **Q** to quit the application

---

## 🛠️ Technologies Used

- Python
- OpenCV
- Ultralytics YOLOv8
- NumPy

---

## 📂 Project Structure

```
.
├── camera_1stvideoprogam.py   # Webcam video recording
├── yolo_1.py                  # YOLOv8 segmentation
├── yolov8n-seg.pt             # YOLOv8 segmentation model
├── MY_VIDEO.avi               # Recorded output video
└── README.md
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/your-repository.git
```

### 2. Navigate into the project

```bash
cd your-repository
```

### 3. Install dependencies

```bash
pip install opencv-python ultralytics
```

---

## ▶️ Usage

### Record Webcam Video

```bash
python camera_1stvideoprogam.py
```

The recorded video will be saved as:

```
MY_VIDEO.avi
```

---

### Run YOLOv8 Segmentation

Download the YOLOv8 segmentation model (`yolov8n-seg.pt`) if it is not already available.

Run:

```bash
python yolo_1.py
```

A window will open displaying live object detection and segmentation.

Press **Q** to exit.

---

## 📸 Output

- Live webcam recording
- Saved AVI video
- Real-time segmented object visualization

---

## 📋 Requirements

- Python 3.9+
- OpenCV
- Ultralytics
- Webcam

---

## 🔮 Future Improvements

- Save segmented output video
- Image and video file detection
- Confidence score display
- FPS counter
- Custom YOLO model support
- Object tracking
- GUI interface

---

## 👨‍💻 Author

**Adithya Mamidala**

Passionate about Artificial Intelligence, Machine Learning, Computer Vision, and Python Development.

---

## ⭐ If you found this project helpful

Please consider giving this repository a ⭐ on GitHub!