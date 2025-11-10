CXX = g++
CXXFLAGS = -std=c++17 -O2 -Wall `pkg-config --cflags opencv4`
LDFLAGS = `pkg-config --libs opencv4`
SRC = src/main.cpp src/image_processor.cpp
OBJ = $(SRC:.cpp=.o)
TARGET = processor
all: $(TARGET)
$(TARGET): $(OBJ)
	$(CXX) $(CXXFLAGS) -o $@ $^ $(LDFLAGS)
clean:
	rm -f $(OBJ) $(TARGET)
.PHONY: all clean
