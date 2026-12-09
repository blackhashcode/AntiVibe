// antivibe-problem: sum-to
//
// Sum to N  (C++ Fundamentals - Loops)
//
// Return the sum of all whole numbers from 1 to n inclusive. For n = 0 the sum
// is 0. Use a loop.
//
// Examples:
//   sum_to(5) -> 15
//   sum_to(1) -> 1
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

int sum_to(int n) {
    // your code here
    int sum = 0;


    for(int i =0 ; i <= n; i++){
        sum = sum + i;
    } 
    return sum;
}
