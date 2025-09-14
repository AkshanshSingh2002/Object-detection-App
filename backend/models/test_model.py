from ultralytics import YOLO

# Load a Model
model = YOLO(r"D:\PracticeProgram\object_detection_project\backend\runs\detect\train3\weights\best.pt")

# Perform Object detection on an image
result = model(
    r"D:\PracticeProgram\object_detection_project\backend\testing_image\Screenshot 2024-03-27 010949.png", 
    save=True, 
    project=r"D:\PracticeProgram\object_detection_project\backend\runs\detect", 
    name="pridiction"
)

print(result)
result[0].show()
