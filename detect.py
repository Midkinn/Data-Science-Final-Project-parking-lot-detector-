from ultralytics import YOLO

model = YOLO('weights/best.pt')

# For images
results = model.predict(source='your_image_or_folder', save=True, project='results/predictions')

# For video uncomment below
# results = model.predict(source='your_video.mp4', save=True, project='results/predictions')
