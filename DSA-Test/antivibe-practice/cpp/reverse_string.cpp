// antivibe-problem: reverse-string
//
// Reverse a String  (C++ Fundamentals - Loops)
//
// Return the characters of s in reverse order. For practice, do it with a loop
// - not std::reverse or reverse iterators.
//
// Examples:
//   reverse_string("hello") -> "olleh"
//   reverse_string("ab") -> "ba"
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

string reverse_string(const string& s) {
    // your code here
    int count = 0;
    string rev = "";

    for (char chr: s){
        count++;
    }

    while (count != 0){
        rev = rev + s[count-1];
        count = count - 1;
    }

    return rev;
}
