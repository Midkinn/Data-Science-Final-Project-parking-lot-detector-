# Parking Spot Detector
A YOLOv3-tiny object detection model that detects empty and occupied parking spots from parking lot camera feeds, trained on the PKLot dataset.

## Results
| Metric | Score |
|--------|-------|
| mAP50 | 97.2% |
| mAP50-95 | 86.4% |

## Dataset
This project uses the [PKLot Dataset](https://web.inf.ufpr.br/vri/databases/parking-lot-database/), which contains 12,416 images captured from two parking lots (PUCPR, UFPR04, UFPR05) under sunny, cloudy, and rainy conditions. Each image includes XML annotations labeling every parking space as occupied or vacant.

- **Total images:** 12,416
- **Training set:** 9,932 images (80%)
- **Validation set:** 2,484 images (20%)
- **Classes:** `empty` (0), `occupied` (1)

## Model
- **Architecture:** YOLOv3-tiny
- **Framework:** Ultralytics
- **Input size:** 416x416
- **Epochs:** 100
- **Batch size:** 16

## Results Graphs
All training graphs are available in the `results/graphs/` folder including:
- Training loss curves
- Precision & Recall curves
- Precision-Recall curve
- F1 curve
- Confusion matrix
- Sample validation predictions

## Project Structure
parking-spot-detector/
├── convert.py          # Converts PKLot XML annotations to YOLO format
├── train.py            # Training script
├── detect.py           # Run inference on images or video
├── requirements.txt    # Dependencies
├── weights/
│   └── best.pt         # Trained model weights
└── results/
├── results.csv     # Training metrics per epoch
└── graphs/         # All evaluation plots

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Prepare the dataset
Download the PKLot dataset from https://web.inf.ufpr.br/vri/databases/parking-lot-database/ and place it in the project root, then run:
```bash
python convert.py
```

### 3. Train the model
```bash
python train.py
```

### 4. Run inference
```bash
python detect.py
```

## References
Almeida, P., Oliveira, L. S., Silva Jr, E., Britto Jr, A., Koerich, A., PKLot - A robust dataset for parking lot classification, Expert Systems with Applications, 42(11):4937-4949, 2015.
