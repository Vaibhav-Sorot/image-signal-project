#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import numpy as np
import csv
import os
import cv2

base = Path(__file__).resolve().parent
data_dir = base / "data" / "images"
outputs = base / "outputs" / "images"
thumbs = outputs / "thumbs"
outputs.mkdir(parents=True, exist_ok=True)
thumbs.mkdir(parents=True, exist_ok=True)

# Create 5 sample images with simple shapes
for i in range(5):
    im = Image.new("RGB", (640 + i*100, 480 + i*50), (255 - i*20, 200 + i*10, 200 + i*5))
    d = ImageDraw.Draw(im)
    d.ellipse((50+i*10,50+i*5,200+i*20,200+i*10), outline=(255,0,0), width=5)
    d.rectangle((300,100,500,300), outline=(0,255,0), width=5)
    fname = data_dir / f"sample_{i+1}.png"
    im.save(fname)

# Process these images similarly to C++ code (resize/pad/equalize/edge overlay)
csv_path = outputs / "image_metrics.csv"
with open(csv_path, "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["filename","orig_w","orig_h","mean_intensity","edge_pixels","out_image","thumb","status","err"])
    for p in sorted(data_dir.iterdir()):
        img = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_COLOR)
        if img is None:
            writer.writerow([p.name,"ERR"])
            continue
        orig_h, orig_w = img.shape[:2]
        target = 1024
        scale = min(target/orig_w, target/orig_h)
        new_w, new_h = max(1,int(orig_w*scale)), max(1,int(orig_h*scale))
        resized = cv2.resize(img, (new_w,new_h), interpolation=cv2.INTER_AREA)
        canvas = np.zeros((target, target, 3), dtype=np.uint8)
        top = (target - new_h)//2
        left = (target - new_w)//2
        canvas[top:top+new_h, left:left+new_w] = resized
        gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
        eq = cv2.equalizeHist(gray)
        edges = cv2.Canny(eq,100,200)
        overlay = canvas.copy()
        overlay[edges>0] = (0,0,255)
        out_name = "processed_" + p.name
        thumb_name = "thumb_" + p.name
        cv2.imwrite(str(outputs / out_name), overlay)
        thumb = cv2.resize(overlay, (256,256), interpolation=cv2.INTER_AREA)
        cv2.imwrite(str(thumbs / thumb_name), thumb)
        mean_intensity = float(eq.mean())
        edge_pixels = int((edges>0).sum())
        writer.writerow([p.name, orig_w, orig_h, f"{mean_intensity:.2f}", edge_pixels, out_name, thumb_name, "OK",""])

# Write an execution log
with open(base / "results" / "execution_log.txt", "w") as lf:
    lf.write("Sample helper run completed. Created processed images and CSV metrics.\\n")
    lf.write("Processed files:\\n")
    for p in sorted(data_dir.iterdir()):
        lf.write(f" - {p.name}\\n")
    lf.write("Outputs are in outputs/images/ and outputs/images/thumbs/\\n")
print("Helper done. Outputs created.")
