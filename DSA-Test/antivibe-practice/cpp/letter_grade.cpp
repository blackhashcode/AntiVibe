// antivibe-problem: letter-grade
//
// Letter Grade  (C++ Fundamentals - Making Decisions)
//
// Convert a score from 0 to 100 into a letter grade: 90 or more is "A", 80 or
// more is "B", 70 or more is "C", 60 or more is "D", and anything lower is
// "F".
//
// Examples:
//   letter_grade(95) -> "A"
//   letter_grade(72) -> "C"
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

string letter_grade(int score) {
    if (score >= 90){
        return "A";
    }
    else if (score < 90 && score >= 80){
        return "B";
    }
    else if (score < 80 && score >= 70){
        return "C";
    }
    else if (score < 70 && score >= 60){
        return "D";
    }
    else{
        return "F";
    }
}
