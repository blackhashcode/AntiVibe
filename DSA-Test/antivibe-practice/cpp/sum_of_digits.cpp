// antivibe-problem: sum-of-digits
//
// Sum of Digits  (C++ Fundamentals - Loops)
//
// Return the sum of the digits of the whole number n (n is 0 or more). Use a
// while loop with % and / - do not convert n to a string.
//
// Examples:
//   sum_of_digits(123) -> 6
//   sum_of_digits(9) -> 9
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

int sum_of_digits(int n) {
    // your code here
    int sum = 0;
    while (n>0){
        int digit = n % 10;
        sum = sum + digit;
        n = n / 10;

    }

    return sum;
}
