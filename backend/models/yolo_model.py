from ultralytics import YOLO

model = YOLO("yolo11n.pt")
# model = YOLO("yolov8n.pt") #load a pretrained model

model.train(data=r"D:\PracticeProgram\object_detection_project\backend\VOC.yaml",   # Path to dataset YAML
    epochs=30,                                                                      # Reduce epochs to speed up training
    imgsz=320,                                                                      # Reduce image size (default is 640)
    batch=4,                                                                        # Reduce batch size (default is 16)
    workers=2,                                                                      # Use only 2 workers for dataloading
    device="cpu",                                                                   # Force CPU usage
    optimizer="SGD"                                                                 # Use a lightweight optimizer (default is Adam)
    )





