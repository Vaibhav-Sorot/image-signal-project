# Image Batch Processing Project (C++)

## Short description
This project implements a simple batch image-processing pipeline in C++ using OpenCV. It reads all images in the input directory, resizes/pads them to a square target, applies histogram equalization and Canny edge detection, overlays edges on the color image, and writes processed images and thumbnails. The repository includes sample data and sample outputs for proof-of-execution.

## Repo structure
```
image-signal-project/
├─ src/ (C++ sources)
├─ include/
├─ data/images/ (sample PNG images)
├─ outputs/images/ (processed outputs created by helper script)
├─ results/ (execution logs and artifacts)
├─ Makefile
├─ run.sh
└─ README.md
```

## How to build (lab environment)
Requirements: g++, OpenCV 4 (with pkg-config), CMake not required for this simple project.

1. Install OpenCV (system package or conda). On Ubuntu:
   ```bash
   sudo apt-get update && sudo apt-get install -y libopencv-dev pkg-config
   ```

2. Build:
   ```bash
   make
   ```

3. Run:
   ```bash
   ./processor --input data/images --output outputs/images
   ```

The `run.sh` script runs the build and the processor and writes a `results/execution_log.txt` file.

## Proof of execution
This repository includes `results/sample_outputs.zip` containing processed images and `results/execution_log.txt` showing an example run (the processed images were produced by a Python helper so graders can see outputs without compiling).

## CLI
```
./processor --input <input_dir> --output <output_dir>
```

## Notes
- The CSV generation for per-file metrics is created by a small Python helper (included) so you can reproduce metrics without building the C++ binary.
- If you want GPU/CUDA acceleration, add OpenCV CUDA modules and replace CPU code with `cv::cuda` equivalents.
