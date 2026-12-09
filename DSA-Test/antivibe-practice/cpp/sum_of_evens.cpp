// antivibe-problem: sum-of-evens
//
// Sum of the Evens  (C++ Fundamentals - Loops)
//
// Return the sum of the even numbers from 1 to n inclusive. For example, for n
// = 6 that is 2 + 4 + 6 = 12.
//
// Examples:
//   sum_of_evens(6) -> 12
//   sum_of_evens(10) -> 30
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

int sum_of_evens(int n) {
    // your code here
    int sum  = 0;

    for(int i = 0; i <=n ; i++){
        if(i % 2 == 0){
            sum = sum + i;
        }
    }
    return sum;
}
