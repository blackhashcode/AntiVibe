// antivibe-problem: count-vowels
//
// Count the Vowels  (C++ Fundamentals - Loops)
//
// Return how many vowels (a, e, i, o, u) the string s contains. Upper-case and
// lower-case vowels both count.
//
// Examples:
//   count_vowels("hello") -> 2
//   count_vowels("sky") -> 0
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

int count_vowels(const string& s) {
    // your code here

    string vowel = "AEIOUaeiou";
    int count = 0;

    for (char chr:s){
        if(vowel.find(chr) != string::npos){
            count++;
        }
    }

    return count;
    
}
