#pragma once
#include <string>
#include <vector>

class ImageProcessor {
public:
    ImageProcessor();
    void process_batch(const std::vector<std::string>& paths, const std::string& output_dir);
private:
    void process_single(const std::string& path, const std::string& output_dir);
};
