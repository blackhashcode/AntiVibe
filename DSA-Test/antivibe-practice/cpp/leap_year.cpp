// antivibe-problem: leap-year
//
// Leap Year  (C++ Fundamentals - Making Decisions)
//
// Return true if the year is a leap year, otherwise false. A year is a leap
// year if it is divisible by 4 - except years divisible by 100, which are not
// leap years unless they are also divisible by 400.
//
// Examples:
//   is_leap_year(2024) -> true
//   is_leap_year(2023) -> false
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

bool is_leap_year(int year) {
    // your code here
    if (year % 4 == 0 && year % 100 != 0 || year % 400 == 0){
        return true;
    }else{
        return false; 
    }
}
