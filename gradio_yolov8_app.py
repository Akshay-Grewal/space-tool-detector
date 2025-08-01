import gradio as gr
from ultralytics import YOLO
from PIL import Image

# Load your trained model
model = YOLO("model.pt")

def predict(image):
    results = model.predict(image, conf=0.25, save=False)[0]
    annotated_img = results.plot()
    return Image.fromarray(annotated_img)

demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="numpy", label="Upload Image"),
    outputs=gr.Image(type="pil", label="Detection Output"),
    title="YOLOv8 Space Tool Detector",
    description="Detects Fire Extinguisher, ToolBox, and Oxygen Tank using a YOLOv8 model trained on synthetic space station images."
)

demo.launch(share=True)

