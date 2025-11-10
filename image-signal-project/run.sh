#!/bin/bash
set -e
echo "Building..."
make
echo "Running image processor on sample data..."
mkdir -p outputs/images
./processor --input data/images --output outputs/images | tee results/execution_log.txt
echo "Done. Check outputs/images and results/execution_log.txt"
