#include <iostream>
#include <vector>
#include <stdexcept>
#include <algorithm>

class DynamicArray {
private:
    std::vector<int*> _array;

    void resize() {
        int currentCapacity = _array.size();
        for (int i = 0; i < currentCapacity; ++i) {
            _array.push_back(nullptr);
        }
    }

public:
    // Constructor
    DynamicArray(int capacity) {
        _array = std::vector<int*>(capacity, nullptr);
    }

    // Get value at index i
    int get(int i) {
        if (i < 0 || i >= _array.size()) {
            throw std::out_of_range("Index out of range");
        }
        if (_array[i] == nullptr) {
            throw std::runtime_error("Accessing uninitialized value");
        }
        return *_array[i];
    }

    // Set value at index i
    void set(int i, int n) {
        if (i < 0 || i >= _array.size()) {
            throw std::out_of_range("Index out of range");
        }
        if (_array[i] == nullptr) {
            _array[i] = new int(n);
        } else {
            *_array[i] = n;
        }
    }

    // Push back a new value
    void pushback(int n) {
        // Sort so that nullptrs are at the end
        std::stable_sort(_array.begin(), _array.end(), [](int* a, int* b) { return a != nullptr && b == nullptr; });

        if (_array.back() != nullptr) {
            resize();
        }

        for (int i = 0; i < _array.size(); ++i) {
            if (_array[i] == nullptr) {
                _array[i] = new int(n);
                break;
            }
        }
    }

    // Pop the last value
    int popback() {
        for (int i = _array.size() - 1; i >= 0; --i) {
            if (_array[i] != nullptr) {
                int value = *_array[i];
                delete _array[i];
                _array[i] = nullptr;
                return value;
            }
        }
        throw std::runtime_error("Array is empty");
    }

    // Get the number of initialized elements
    int getSize() {
        int count = 0;
        for (int* ele : _array) {
            if (ele != nullptr) {
                ++count;
            }
        }
        return count;
    }

    // Get the total capacity of the array
    int getCapacity() {
        return _array.size();
    }

    // Destructor to clean up dynamic memory
    ~DynamicArray() {
        for (int* ele : _array) {
            delete ele;
        }
    }
};
