// antivibe-problem: is-even
//
// Even or Odd  (C++ Fundamentals - Making Decisions)
//
// Return true if n is an even number and false if it is odd. n may be
// negative.
//
// Examples:
//   is_even(4) -> true
//   is_even(7) -> false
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

bool is_even(int n) {
    // your code here
    if(n % 2 == 0){
        return true;
    }
    else{
        return false;
    }
}
