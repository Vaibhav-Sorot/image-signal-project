#include <iostream>
#include <string>
#include <vector>
#include <filesystem>
#include "image_processor.h"

namespace fs = std::filesystem;

void usage(const char* prog) {
    std::cout << "Usage: " << prog << " --input <input_dir> --output <output_dir>\\n";
}

int main(int argc, char** argv) {
    if (argc < 5) {
        usage(argv[0]);
        return 1;
    }
    std::string input_dir, output_dir;
    for (int i=1;i<argc;i++) {
        std::string a = argv[i];
        if (a == "--input" && i+1<argc) input_dir = argv[++i];
        else if (a == "--output" && i+1<argc) output_dir = argv[++i];
    }
    if (input_dir.empty() || output_dir.empty()) {
        usage(argv[0]);
        return 1;
    }
    ImageProcessor proc;
    std::vector<std::string> files;
    for (auto &p : fs::directory_iterator(input_dir)) {
        if (p.is_regular_file()) files.push_back(p.path().string());
    }
    proc.process_batch(files, output_dir);
    return 0;
}
