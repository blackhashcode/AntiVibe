// antivibe-problem: largest-number
//
// Largest Number  (C++ Fundamentals - Vectors)
//
// Return the largest number in the non-empty vector nums. Do not use
// std::max_element - write the loop yourself.
//
// Examples:
//   largest([3, 1, 4, 1, 5]) -> 5
//   largest([-3, -1, -2]) -> -1
//
// Plan - before any code, write the steps in plain words:
//   1.
//   2.
//   3.
// If you cannot write the plan, solve example 1 by hand first and note
// what you did. Still stuck? Re-read the lesson, then ask for hint 1.
//
// Write your solution below. No AI, no copy-paste - that is the point.
//   Antivibe: Check My Solution  (Ctrl+Alt+T)    run the tests
//   Antivibe: Get Hint           (Ctrl+Shift+H)  reveal the next hint

#include <algorithm>
#include <cctype>
#include <climits>
#include <cmath>
#include <iostream>
#include <map>
#include <queue>
#include <set>
#include <sstream>
#include <stack>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int largest(const vector<int>& nums) {
    // your code here
    int temp = nums[0];

    for (int i: nums){
        if (nums[i] > temp){
            temp = nums[i];
        }
    }
    return temp;
}
