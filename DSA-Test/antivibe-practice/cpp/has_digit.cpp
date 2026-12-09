// antivibe-problem: has-digit
//
// Debug: Has a Digit  (C++ Fundamentals - Loops)
//
// has_digit should return true if s contains at least one digit (0-9) and
// false otherwise. Some tests pass, some fail. Trace a failing case by hand,
// find the bug and fix it.
//
// Examples:
//   has_digit("abc1") -> true
//   has_digit("x7") -> true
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

bool has_digit(const string& s) {
    for (char ch : s) {
        if (isdigit(ch)) {
            return true;
        }
    }
    return false;
}
