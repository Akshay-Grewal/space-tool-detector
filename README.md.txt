# 🚀 Space Tool Detector – YOLOv8 + Gradio

A real-time object detection app that identifies **Fire Extinguishers**, **ToolBoxes**, and **Oxygen Tanks** in space station environments.  
Built using YOLOv8 and deployed with Gradio.

---

## 🔍 Try It Live

👉 [🧪 Live Demo – Space Tool Detector](https://434063984bf365d368.gradio.live)  
⚠️ *Note: This link is temporary and will expire in 7 days.*

---

## 💡 Use Case

Astronauts operate in high-pressure environments. Rapid identification of critical equipment like fire extinguishers or oxygen tanks is vital.  
This app demonstrates how **AI can support astronauts** using computer vision in space conditions.

---

## 🧠 Model Details

| Property           | Value                                         |
|--------------------|-----------------------------------------------|
| Model Architecture | YOLOv8s (Ultralytics)                         |
| Classes Detected   | FireExtinguisher, ToolBox, OxygenTank         |
| Training Epochs    | 5                                             |
| Inference Device   | CPU                                           |
| Dataset            | Falcon synthetic dataset (BuildWithIndia)     |

---

## 🖼️ How It Works

1. Upload an image from a space station or synthetic dataset  
2. The model detects tools and returns a **labeled preview**  
3. The result is displayed in the browser with **bounding boxes**  

---

## 🧪 Sample Output

![Detection Result](sample_output.jpg)

---

## 📁 Project Structure
bash
📦space-tool-detector/
 ┣ 📄 model.pt
 ┣ 📄 gradio_yolov8_app.py
 ┣ 📄 requirements.txt
 ┣ 📄 sample_output.jpg
 ┗ 📄 README.md

## 🔮 Future Enhancements

- 🎥 Add real-time webcam detection
- 📦 Deploy permanently on Hugging Face Spaces
- 🧠 Improve model accuracy with more training epochs
- 🔊 Add voice alert system for astronauts in space
- 📱 Build a mobile-responsive interface


## 💭 What We Learned

- How to fine-tune YOLOv8 on a custom dataset
- Building intuitive user interfaces with Gradio
- Managing environments and dependencies using Conda
- Handling real-world object detection inference on CPU
- Packaging and preparing apps for hackathon submission


---

## 🛠️ How to Run Locally

### 📦 Prerequisites

- Python 3.10+
- pip installed
- (Optional but recommended) Virtual environment or Conda

---

### 🚀 Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Akshay-Grewal/space-tool-detector.git
   cd space-tool-detector

2. **(Optional) Create and activate virtual environment**

bash
python -m venv venv
venv\Scripts\activate  # On Windows

Or with Conda:

conda create -n space-detector python=3.10 -y
conda activate space-detector

3. **Install dependencies**

bash
pip install -r requirements.txt

4. **Run the app**

bash
python gradio_yolov8_app.py

5. **Open the app**
Go to http://127.0.0.1:7860 in your browser.

⚠️ Ensure model.pt is in the same folder as gradio_yolov8_app.py.
