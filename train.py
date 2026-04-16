from ultralytics import YOLO

model = YOLO('yolov3-tiny.pt')

results = model.train(
    data='dataset/parking.yaml',
    epochs=100,
    imgsz=416,
    batch=16,
    name='parking-detector',
    project='results',
    save=True,
    save_period=1,
    plots=True
)
