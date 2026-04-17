from ultralytics import YOLO
import cv2

def execute_yolo(image: str):
    # CAN part
    model = YOLO("yolov8n.pt")

    results = model(image, save = True, save_txt = True, save_conf = True, verbose=False)
