// antivibe-problem: classify-number
//
// Debug: Classify a Number  (C++ Fundamentals - Making Decisions)
//
// classify(n) should return "zero", "positive" or "negative". It compiles, but
// it gets most numbers wrong. Find the one-character bug.
//
// Examples:
//   classify(0) -> "zero"
//   classify(5) -> "positive"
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

string classify(int n) {
    if (n == 0) {
        return "zero";
    } else if (n > 0) {
        return "positive";
    } else {
        return "negative";
    }
}
