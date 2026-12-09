"""Java track 1: Java Fundamentals. The format is described in problems.py and porting.py."""
from languages import JAVA_HEADER, java_class
from porting import fn
from porting import port_java as port


def in_class(problem_id, body):
    """Starter code: methods (already indented) inside the exercise's class."""
    return f"{JAVA_HEADER}\nclass {java_class(problem_id)} {{\n{body.strip(chr(10))}\n}}\n"


TRACK = {
    "id": "java-fundamentals",
    "title": "Java Fundamentals",
    "description": "The Java language: types, decisions, loops, arrays and lists, strings, maps, methods, exceptions and recursion.",
    "milestones": [
        # ------------------------------------------------------------------
        {
            "id": "java-basics",
            "title": "Classes, Types & Methods",
            "summary": "How a Java file is built, why every value has a type, and methods that return a result.",
            "lesson": [
                {
                    "heading": "From Python to Java",
                    "text": "Java asks you to say more up front. Every variable and every method has a declared type, statements end with `;`, and blocks are wrapped in `{ }` instead of being marked by indentation. In return, the compiler checks your whole program before it runs and catches many mistakes that Python only finds when that line executes.\n\nThe problem-solving method is exactly the same as before: understand, solve an example by hand, plan, code one step at a time, and trace when a test fails. A compile error is not a failure - it is the compiler doing the first round of checking for you. Read it: it names the line.",
                },
                {
                    "heading": "Everything lives in a class",
                    "text": "Java has no free-standing functions: every method belongs to a class. Each exercise file has one class named after the exercise, and the method you write goes inside it. `public static` in front of a method means it can be called on its own, without creating an object first - that is what the tests do. (Objects come in the OOP track.) The `import java.util.*;` line at the top brings in lists, maps and sets.\n\nA stand-alone program would also need a `main` method where it starts, but in Antivibe the tests call your methods directly, so you never need one.",
                    "code": "import java.util.*;\n\nclass DoubleIt {\n    public static int doubleIt(int n) {\n        return n * 2;\n    }\n}",
                },
                {
                    "heading": "Types",
                    "text": "`int` holds whole numbers (up to about 2.1 billion), `long` bigger whole numbers, `double` decimals, `boolean` is `true` or `false`, `char` is one character in single quotes, and `String` (capital S) is text in double quotes. A variable is declared with its type and keeps that type forever. `var` asks the compiler to work the type out from the value.",
                    "code": "int age = 21;\ndouble price = 2.5;\nboolean done = false;\nchar initial = 'A';\nString name = \"Ada\";\nvar total = age + 1;      // an int",
                },
                {
                    "heading": "Arithmetic - watch the division",
                    "text": "`+ - * %` work as in Python. Division is the big difference: if both sides of `/` are whole numbers, Java does whole-number division and throws the remainder away, so `7 / 2` is `3`. Make one side a `double` to get `3.5`: write `7 / 2.0`, or convert a variable with a cast, `(double) a`. There is no `**`; `Math.pow(2, 3)` returns a double.",
                    "code": "int a = 7 / 2;                 // 3\ndouble b = 7 / 2;              // 3.0 - the division already happened in ints\ndouble c = 7 / 2.0;            // 3.5\ndouble d = (double) 7 / 2;     // 3.5\nint r = 7 % 2;                 // 1",
                },
                {
                    "heading": "Methods",
                    "text": "A method names the type it returns, then each parameter with its type. `return` hands the result back. A method that returns nothing has the return type `void`. Java method names are written in camelCase: `fullName`, not `full_name`.",
                    "code": "public static double average(int a, int b) {\n    return (a + b) / 2.0;\n}\n\npublic static String greet(String name) {\n    return \"Hello, \" + name + \"!\";\n}",
                },
                {
                    "heading": "Building strings",
                    "text": "Strings join with `+`. Unlike Python, Java turns numbers into text for you as soon as one side of the `+` is a String: `\"Item \" + 3` is `\"Item 3\"`. Careful with the order: `1 + 2 + \"x\"` is `\"3x\"`, because the two numbers are added first.",
                    "code": "String first = \"Ada\";\nString full = first + \" \" + \"Lovelace\";\nString label = \"Item \" + 3;      // \"Item 3\"\nString odd = 1 + 2 + \"x\";        // \"3x\"",
                },
                {
                    "heading": "Common mistakes",
                    "text": "A missing `;` - the compiler reports \"';' expected\".\n\nWhole-number division when you wanted a decimal.\n\nA method with a return type must return a value on every path - Java refuses to compile it otherwise (\"missing return statement\").\n\n`System.out.println(x);` prints; it does not return anything to the caller.",
                },
            ],
            "quiz": [
                {
                    "question": "What are `a`, `b` and `c`?",
                    "code": "int a = 7 / 2;\ndouble b = 7 / 2;\ndouble c = 7 / 2.0;",
                    "answer": "`a` is `3`, `b` is `3.0` (the int division happened first, then 3 was turned into 3.0), and `c` is `3.5`.",
                },
                {
                    "question": "What is `x` at the end?",
                    "code": "int x = 5;\nx = x + 2;\nx *= 2;",
                    "answer": "`14`. `x *= 2` is short for `x = x * 2`.",
                },
                {
                    "question": "What are `s` and `t`?",
                    "code": "String s = \"ab\" + 1 + 2;\nString t = 1 + 2 + \"ab\";",
                    "answer": "`s` is `\"ab12\"` and `t` is `\"3ab\"`. `+` works from left to right: once one side is a String, the rest is joined as text; before that, numbers are added.",
                },
                {
                    "question": "What is `c`?",
                    "code": "char c = (char) ('a' + 1);",
                    "answer": "`'b'`. A char is stored as a small number (its character code), so adding 1 gives the next character. The `(char)` cast turns the int result back into a char.",
                },
            ],
            "problems": [
                port(
                    "rectangle-area",
                    signature=fn("rectangle_area", "float", width="float", height="float"),
                    hints=[
                        "The area of a rectangle is a single arithmetic operation on its two sides.",
                        "Your method already receives both numbers as parameters. Combine them and send the result back.",
                        "`*` multiplies. The method's return type is double, so the result is returned as a decimal number.",
                        "Structure: one line - return width * height;",
                    ],
                    questions=[
                        "What is the difference between returning a value and printing it?",
                        "What does the compiler say if you delete the return line, and why?",
                    ],
                ),
                port(
                    "full-name",
                    signature=fn("full_name", "str", first="str", last="str"),
                    hints=[
                        "You are building one string out of three pieces: the first name, a space, and the last name.",
                        "Strings join with + in Java too.",
                        "A space is written \" \". first + \" \" + last joins all three.",
                        "Structure: return first + \" \" + last;",
                    ],
                    questions=[
                        "What do you get if you forget the space?",
                        "Why is String written with a capital S, when int and double are not?",
                    ],
                ),
                {
                    "id": "average-of-two",
                    "title": "Debug: Average of Two",
                    "difficulty": "warm-up",
                    "description": "This method should return the average of a and b as a decimal number, but most tests fail. Find the bug - it is the most common Java arithmetic mistake - and fix it.",
                    "signature": fn("average_of_two", "float", a="int", b="int"),
                    "starter": in_class("average-of-two", "    public static double averageOfTwo(int a, int b) {\n        return (a + b) / 2;\n    }\n"),
                    "compare": "exact",
                    "tests": [
                        {"args": [1, 2], "expected": 1.5},
                        {"args": [3, 4], "expected": 3.5},
                        {"args": [2, 4], "expected": 3.0},
                        {"args": [0, 0], "expected": 0.0},
                        {"args": [-2, 2], "expected": 0.0},
                        {"args": [10, 5], "expected": 7.5},
                    ],
                    "hints": [
                        "Look at which tests pass and which fail. What do the passing ones have in common?",
                        "The answer is right whenever a + b is even. Something is throwing away the .5.",
                        "a + b is an int and 2 is an int, so / does whole-number division - before the result is turned into a double. One side of the division has to be a double already.",
                        "Structure: divide by 2.0 instead of 2 (or cast a + b to double first).",
                    ],
                    "questions": [
                        "Why does the return type double not fix the problem on its own?",
                        "Which tests passed even with the bug, and why?",
                    ],
                },
                port(
                    "hours-and-minutes",
                    signature=fn("hours_and_minutes", "array[int]", total_minutes="int"),
                    description="Convert a number of minutes into whole hours and leftover minutes. Return the two numbers as an int array: {hours, minutes}.",
                    hints=[
                        "How many full groups of 60 fit into the total? And what is left over once you take those groups out?",
                        "With two ints, / already does whole-number division in Java - for once that is exactly what you want. % gives the remainder.",
                        "135 / 60 is 2 and 135 % 60 is 15. An array can be created straight from its values: new int[]{a, b}.",
                        "Structure: return new int[]{totalMinutes / 60, totalMinutes % 60};",
                    ],
                    questions=[
                        "Why is whole-number division helpful here but a bug in Average of Two?",
                        "How would you also split out the days?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-conditionals",
            "title": "Making Decisions",
            "summary": "Compare values and choose what to do with if, else if, else and switch.",
            "lesson": [
                {
                    "heading": "Comparisons and boolean",
                    "text": "Comparisons give a `boolean`: `true` or `false` (lower case). The operators are the same as Python's: `== != < > <= >=`. Combine conditions with `&&` (and), `||` (or) and `!` (not).",
                    "code": "int age = 20;\nboolean adult = age >= 18;              // true\nboolean workingAge = age >= 18 && age < 65;\nboolean childOrSenior = age < 18 || age >= 65;",
                },
                {
                    "heading": "if, else if, else",
                    "text": "The condition goes in round brackets and the block in braces. Exactly like Python's elif chain, Java checks from the top and runs only the first branch that matches. Java is strict about conditions: they must be booleans, so `if (n = 0)` - a typo for `==` - is a compile error, not a silent bug.",
                    "code": "public static String describe(int temperature) {\n    if (temperature > 30) {\n        return \"hot\";\n    } else if (temperature > 15) {\n        return \"mild\";\n    } else {\n        return \"cold\";\n    }\n}",
                },
                {
                    "heading": "switch - and break",
                    "text": "`switch` compares one value against several `case` labels. Execution jumps to the matching label and then carries on downwards - through the following cases too - until it reaches `break` (or `return`). Forgetting `break` is the classic switch bug. Several labels can share code by being written one after another.",
                    "code": "String size;\nswitch (code) {\n    case 1:\n        size = \"small\";\n        break;\n    case 2:\n    case 3:\n        size = \"medium\";     // for 2 and for 3\n        break;\n    default:\n        size = \"large\";\n}",
                },
                {
                    "heading": "Remainders of negative numbers",
                    "text": "In Java, the result of `%` takes the sign of the left side: `-7 % 2` is `-1`, not `1` as in Python. So `n % 2 == 1` is false for odd negative numbers. `n % 2 == 0` and `n % 2 != 0` work for every sign.",
                },
                {
                    "heading": "Common mistakes",
                    "text": "Order matters: put the most specific condition first.\n\nA comparison is already a boolean, so `return n % 2 == 0;` replaces an if that returns true and an else that returns false.\n\nA switch case without `break` falls through into the next case.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `r` at the end?",
                    "code": "int n = 15;\nString r = \"\";\nif (n % 3 == 0) r += \"A\";\nif (n % 5 == 0) r += \"B\";",
                    "answer": "`\"AB\"`. Two separate ifs are both checked. With `else if` for the second, r would be just \"A\".",
                },
                {
                    "question": "What are these two values?",
                    "code": "-7 % 2\n7 > 5 && 7 % 2 == 0",
                    "answer": "`-1` (the sign follows the left side in Java) and `false` (7 % 2 is 1).",
                },
                {
                    "question": "What is `s` at the end?",
                    "code": "int x = 1;\nString s = \"\";\nswitch (x) {\n    case 1:\n        s += \"one \";\n    case 2:\n        s += \"two \";\n        break;\n    case 3:\n        s += \"three\";\n}",
                    "answer": "`\"one two \"`. Case 1 has no break, so execution falls through into case 2, which ends with break.",
                },
            ],
            "problems": [
                port(
                    "is-even",
                    signature=fn("is_even", "bool", n="int"),
                    description="Return true if n is an even number and false if it is odd. n may be negative.",
                    hints=[
                        "What is special about an even number when you divide it by 2?",
                        "The remainder operator tells you what is left over. For an even number that leftover is always the same value.",
                        "Compare n % 2 with 0, not with 1: in Java, -3 % 2 is -1, so a 'remainder is 1' test gets negative odd numbers wrong.",
                        "Structure: return n % 2 == 0;",
                    ],
                    questions=[
                        "Why does `n % 2 == 1` fail for -3 in Java?",
                        "Why is no if statement needed?",
                    ],
                ),
                port(
                    "sign-of",
                    signature=fn("sign_of", "str", n="float"),
                    hints=[
                        "There are three possible situations, and exactly one of them is true for any number.",
                        "Three exclusive cases map onto if / else if / else.",
                        "Compare n with 0 using > and <. If neither is true, only one possibility is left, so the last branch needs no condition.",
                        "Structure: if (n > 0) return \"positive\"; else if (n < 0) return \"negative\"; else return \"zero\";",
                    ],
                    questions=[
                        "Why can the last branch be a plain else?",
                        "What does the compiler say if your method can reach its end without a return?",
                    ],
                ),
                {
                    "id": "day-type",
                    "title": "Debug: Weekday or Weekend",
                    "difficulty": "warm-up",
                    "description": "Days are numbered 1 (Monday) to 7 (Sunday). dayType(day) should return \"weekend\" for 6 and 7 and \"weekday\" for every other day. It compiles, but it never says \"weekend\". Find the missing word.",
                    "signature": fn("day_type", "str", day="int"),
                    "starter": in_class("day-type", """
    public static String dayType(int day) {
        String type;
        switch (day) {
            case 6:
            case 7:
                type = "weekend";
            default:
                type = "weekday";
        }
        return type;
    }
"""),
                    "compare": "exact",
                    "tests": [
                        {"args": [6], "expected": "weekend"},
                        {"args": [1], "expected": "weekday"},
                        {"args": [7], "expected": "weekend", "edge": "last day of the week"},
                        {"args": [3], "expected": "weekday"},
                        {"args": [5], "expected": "weekday", "edge": "the day before the weekend"},
                    ],
                    "hints": [
                        "Trace dayType(6) by hand, line by line. Which assignments run, and in what order?",
                        "type is set to \"weekend\" - and then set again. Why does execution reach the default branch?",
                        "In a switch, execution carries on into the next case until it meets break. Without one, the weekend case falls through into default.",
                        "Structure: add break; after type = \"weekend\";",
                    ],
                    "questions": [
                        "Why did every weekday test pass with the bug?",
                        "How could you rewrite this with if / else and no switch at all?",
                    ],
                },
                port(
                    "letter-grade",
                    signature=fn("letter_grade", "str", score="int"),
                    hints=[
                        "The score falls into exactly one of five bands. You need to find which one.",
                        "An if / else if chain checks conditions from top to bottom and stops at the first true one.",
                        "Test the highest band first, so each later branch already knows the score was too low for the bands above it - one comparison per condition is enough.",
                        "Structure: if (score >= 90) return \"A\"; else if (score >= 80) return \"B\"; ... down to 60; else return \"F\";",
                    ],
                ),
                port(
                    "leap-year",
                    signature=fn("is_leap_year", "bool", year="int"),
                    description="Return true if the year is a leap year, otherwise false. A year is a leap year if it is divisible by 4 - except years divisible by 100, which are not leap years unless they are also divisible by 400.",
                    hints=[
                        "The rule has three layers: a general rule, an exception, and an exception to the exception.",
                        "'Divisible by' is a remainder check. With exceptions, test the most specific case first.",
                        "year % 400 == 0 settles it at once; otherwise year % 100 == 0 settles it the other way; only then does divisible-by-4 decide.",
                        "Structure: if (year % 400 == 0) return true; if (year % 100 == 0) return false; return year % 4 == 0;",
                    ],
                    questions=[
                        "Which two test cases would a simple 'divisible by 4' solution get wrong?",
                        "Could you write the whole rule as one expression using && and ||?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-loops",
            "title": "Loops",
            "summary": "Counting loops, while loops, for-each loops and the accumulator pattern.",
            "lesson": [
                {
                    "heading": "The counting for loop",
                    "text": "Java's classic for loop has three parts in its brackets: where the counter starts, the condition to keep going, and how the counter changes after each pass. `i++` adds one. `for (int i = 1; i <= n; i++)` visits 1 to n inclusive - note the `<=`.",
                    "code": "for (int i = 0; i < 3; i++) {\n    // i is 0, 1, 2\n}\nfor (int i = 1; i <= 3; i++) {\n    // i is 1, 2, 3\n}\nfor (int i = 10; i > 0; i -= 3) {\n    // i is 10, 7, 4, 1\n}",
                },
                {
                    "heading": "Looping over the characters",
                    "text": "`s.length()` is the length of a String and `s.charAt(i)` the character at position i. To visit every character directly - like Python's `for ch in s` - loop over `s.toCharArray()` with a for-each loop.",
                    "code": "String word = \"hey\";\nfor (char ch : word.toCharArray()) {\n    // 'h', 'e', 'y'\n}\nfor (int i = 0; i < word.length(); i++) {\n    char ch = word.charAt(i);   // the same characters, with their positions\n}",
                },
                {
                    "heading": "Character helpers",
                    "text": "The `Character` class has tests and conversions for single characters: `Character.isDigit`, `isLetter`, `isLetterOrDigit`, `isWhitespace`, `toLowerCase`, `toUpperCase`. To check whether a character is one of several, look for it in a string: `\"aeiou\".indexOf(c) >= 0` (indexOf gives -1 when it is missing).",
                    "code": "char c = 'E';\nCharacter.isLetter(c)              // true\nchar low = Character.toLowerCase(c);   // 'e'\nboolean vowel = \"aeiou\".indexOf(low) >= 0;   // true",
                },
                {
                    "heading": "The accumulator pattern",
                    "text": "Exactly as in Python: create the variable before the loop, update it inside, return it after.",
                    "code": "public static int sumTo(int n) {\n    int total = 0;\n    for (int i = 1; i <= n; i++) {\n        total += i;\n    }\n    return total;\n}",
                },
                {
                    "heading": "while loops",
                    "text": "`while (condition) { ... }` repeats as long as the condition holds. Peeling digits off a number works the same as in Python: `n % 10` is the last digit and `n / 10` (whole-number division!) removes it.",
                    "code": "int n = 472;\nwhile (n > 0) {\n    int digit = n % 10;   // 2, then 7, then 4\n    n = n / 10;           // 47, then 4, then 0\n}",
                },
                {
                    "heading": "Building a string in a loop",
                    "text": "Java strings can never be changed, so `result += c` in a loop builds a brand-new string every time. For text built piece by piece, use a `StringBuilder`: `append` adds to the end, `insert(0, x)` puts x in front, and `toString()` gives the finished String.",
                    "code": "StringBuilder sb = new StringBuilder();\nsb.append(\"ab\");\nsb.append('c');\nsb.insert(0, 'z');\nString done = sb.toString();   // \"zabc\"",
                },
                {
                    "heading": "Common mistakes",
                    "text": "`<` versus `<=` in the loop condition (off by one).\n\n`int` overflows silently above about 2.1 billion - the value wraps around to a negative number. Use `long` for big totals.\n\nA `return` inside the loop ends the method on the spot - right for a search that has found its answer, wrong for anything that needs every item.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `total` at the end?",
                    "code": "int total = 0;\nfor (int i = 1; i < 4; i++) {\n    total += i * i;\n}",
                    "answer": "`14`: i is 1, 2 and 3 (the loop stops when i reaches 4), so 1 + 4 + 9.",
                },
                {
                    "question": "What are `n` and `s` at the end?",
                    "code": "int n = 305;\nint s = 0;\nwhile (n > 0) {\n    s += n % 10;\n    n = n / 10;\n}",
                    "answer": "`n` is `0` and `s` is `8`: 5, then 0, then 3 are added, while n goes 30, 3, 0.",
                },
                {
                    "question": "What is `big`?",
                    "code": "int big = 2147483647;\nbig = big + 1;",
                    "answer": "`-2147483648`. 2147483647 is the largest int; adding 1 wraps around to the smallest. Java does not warn you.",
                },
                {
                    "question": "What does `f(\"x7\")` return?",
                    "code": "public static boolean f(String s) {\n    for (char c : s.toCharArray()) {\n        if (Character.isDigit(c)) {\n            return true;\n        }\n        return false;\n    }\n    return false;\n}",
                    "answer": "`false`. The first `return false` is inside the loop, so the method gives up after looking at the 'x'.",
                },
            ],
            "problems": [
                port(
                    "sum-to",
                    signature=fn("sum_to", "int", n="int"),
                    description="Return the sum of all whole numbers from 1 to n inclusive. For n = 0 the sum is 0. Use a loop.",
                    hints=[
                        "Visit each number from 1 to n once and keep a running total.",
                        "The accumulator pattern: a total that starts at 0 before the loop and grows inside it.",
                        "for (int i = 1; i <= n; i++) visits 1 to n inclusive. Keep the return after the closing brace of the loop.",
                        "Structure: int total = 0; loop i from 1 to n adding i to total; return total;",
                    ],
                    questions=[
                        "What does your method return for n = 0, and why?",
                        "What changes if the return moves inside the loop?",
                    ],
                ),
                port(
                    "sum-of-evens",
                    signature=fn("sum_of_evens", "int", n="int"),
                    hints=[
                        "This is Sum to N with one extra question for every number: should it be added?",
                        "Loop over 1..n and use an if inside the loop.",
                        "Even means i % 2 == 0. (Or start at 2 and step by 2 with i += 2, and you need no if at all.)",
                        "Structure: int total = 0; for (int i = 1; i <= n; i++) if (i % 2 == 0) total += i; return total;",
                    ],
                    questions=[
                        "How could the loop itself skip the odd numbers, so no if is needed?",
                        "Why does n = 7 give the same answer as n = 6?",
                    ],
                ),
                port(
                    "count-char",
                    signature=fn("count_char", "int", s="str", ch="char"),
                    hints=[
                        "Look at the characters of s one at a time and keep a tally.",
                        "Use a counter that starts at 0 and a for-each loop over s.toCharArray().",
                        "Compare each character with ch using == (they are both chars, so == compares the characters).",
                        "Structure: int count = 0; for (char c : s.toCharArray()) if (c == ch) count++; return count;",
                    ],
                    questions=[
                        "Why is a for-each loop simpler here than a counting loop?",
                        "ch is a char in single quotes. What would change if it were a one-letter String?",
                    ],
                ),
                port(
                    "count-vowels",
                    signature=fn("count_vowels", "int", s="str"),
                    hints=[
                        "For each character the question is: is this a vowel?",
                        "Loop over the string with a counter, and lower-case each character so one check covers both cases.",
                        "char low = Character.toLowerCase(c); then \"aeiou\".indexOf(low) >= 0 is true for a vowel.",
                        "Structure: int count = 0; for (char c : s.toCharArray()) { char low = Character.toLowerCase(c); if (\"aeiou\" contains low) count++; } return count;",
                    ],
                    questions=[
                        "How does your solution handle an empty string?",
                        "Why is lower-casing easier than listing all ten upper- and lower-case vowels?",
                    ],
                ),
                {
                    "id": "has-digit",
                    "title": "Debug: Has a Digit",
                    "difficulty": "easy",
                    "description": "hasDigit should return true if s contains at least one digit (0-9) and false otherwise. Some tests pass, some fail. Trace a failing case by hand, find the bug and fix it.",
                    "signature": fn("has_digit", "bool", s="str"),
                    "starter": in_class("has-digit", """
    public static boolean hasDigit(String s) {
        for (char ch : s.toCharArray()) {
            if (Character.isDigit(ch)) {
                return true;
            } else {
                return false;
            }
        }
        return false;
    }
"""),
                    "compare": "exact",
                    "tests": [
                        {"args": ["abc1"], "expected": True},
                        {"args": ["x7"], "expected": True},
                        {"args": ["7up"], "expected": True},
                        {"args": ["hello"], "expected": False},
                        {"args": [""], "expected": False},
                        {"args": ["a b 9"], "expected": True},
                    ],
                    "hints": [
                        "Trace hasDigit(\"abc1\"). Which character is the loop looking at when the method returns?",
                        "The method decides 'no digit' after looking at one character. When can you actually conclude there is no digit?",
                        "Finding a digit settles it, so return true inside the loop is fine. 'No digit' is only known once the loop has looked at every character - and there is already a return false after the loop for that.",
                        "Structure: delete the else branch, so the loop keeps going until it finds a digit or runs out of characters.",
                    ],
                    "questions": [
                        "Why did \"7up\" pass with the bug?",
                        "Why does Java insist on the return false after the loop, even in the buggy version?",
                    ],
                },
                port(
                    "sum-of-digits",
                    signature=fn("sum_of_digits", "int", n="int"),
                    description="Return the sum of the digits of the whole number n (n is 0 or more). Use a while loop with % and / - do not convert n to a String.",
                    hints=[
                        "Peel digits off the right-hand end of the number one at a time until nothing is left.",
                        "One operator gives you the last digit, the other removes it. Keep going while the number is above 0.",
                        "n % 10 is the last digit; n / 10 (int division) removes it. Changing the parameter n inside the method does not affect the caller.",
                        "Structure: int total = 0; while (n > 0) { total += n % 10; n /= 10; } return total;",
                    ],
                    questions=[
                        "Why does the loop need no special case for n = 0?",
                        "How many times does the loop run for a number with d digits?",
                    ],
                ),
                port(
                    "reverse-string",
                    signature=fn("reverse_string", "str", s="str"),
                    description="Return the characters of s in reverse order. For practice, do it with a loop - not StringBuilder's reverse().",
                    hints=[
                        "The last character becomes the first. Where does each new character have to go as you build the answer?",
                        "Either walk s from the front and put each character in FRONT of what you have, or walk s from the back and add each character to the END.",
                        "Walking backwards: for (int i = s.length() - 1; i >= 0; i--) adds s.charAt(i). Build the result in a StringBuilder.",
                        "Structure: StringBuilder sb = new StringBuilder(); loop i from the last index down to 0, sb.append(s.charAt(i)); return sb.toString();",
                    ],
                    questions=[
                        "Why is a StringBuilder faster than result += c for long strings?",
                        "What does your loop do for the empty string, and why does it not crash?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-arrays",
            "title": "Arrays & Lists",
            "summary": "Store many values in order with arrays and ArrayList, and learn when Java shares instead of copying.",
            "lesson": [
                {
                    "heading": "Arrays",
                    "text": "An array holds a fixed number of values of one type. `int[] nums = {3, 1, 4};` creates one with three ints; `new int[5]` creates five zeros. Read and write with `nums[i]`; the length is `nums.length` (no brackets - it is not a method). An array can never grow or shrink.",
                    "code": "int[] scores = {70, 85, 90};\nscores[0] = 75;               // {75, 85, 90}\nint n = scores.length;        // 3\nint last = scores[n - 1];     // 90\nint[] empty = new int[0];",
                },
                {
                    "heading": "ArrayList - a growable list",
                    "text": "`List<Integer> list = new ArrayList<>();` is Java's growable list. `add(x)` appends, `get(i)` reads, `set(i, x)` replaces, `remove(i)` removes by position, and `size()` counts. Lists hold objects, not primitives, so a list of ints is written `List<Integer>` (and `List<Character>`, `List<Double>`...). Java converts between `int` and `Integer` for you.",
                    "code": "List<Integer> list = new ArrayList<>();\nlist.add(70);\nlist.add(85);             // [70, 85]\nlist.set(0, 75);          // [75, 85]\nint first = list.get(0);  // 75\nlist.remove(1);           // [75] - removes position 1\nint n = list.size();      // 1",
                },
                {
                    "heading": "Looping",
                    "text": "A for-each loop reads every item of an array or a list. When you need positions, use a counting loop over the indexes - `i < nums.length` for an array, `i < list.size()` for a list.",
                    "code": "int total = 0;\nfor (int x : scores) {\n    total += x;\n}\nfor (int i = 0; i < scores.length; i++) {\n    // scores[i] and its position i\n}",
                },
                {
                    "heading": "Sharing, not copying - like Python",
                    "text": "Arrays and lists are objects, and a variable only holds a reference to the object. `int[] b = a;` makes a second name for the same array, just like Python's `b = a`. A method that receives an array or a list works on the caller's object, so changes inside the method are visible outside. To get a separate copy, ask for one: `nums.clone()` for an array, `new ArrayList<>(list)` for a list.",
                    "code": "int[] a = {1, 2};\nint[] b = a;            // the same array\nb[0] = 99;              // a is now {99, 2}\n\nint[] c = a.clone();    // a separate copy\nc[1] = 0;               // a is still {99, 2}",
                },
                {
                    "heading": "Building and returning a new list",
                    "text": "Start with an empty list, `add` what you want to keep, and return it - the accumulator pattern. Use a list rather than an array when you do not know the size in advance.",
                    "code": "public static List<Integer> doubled(int[] nums) {\n    List<Integer> result = new ArrayList<>();\n    for (int n : nums) {\n        result.add(n * 2);\n    }\n    return result;\n}",
                },
                {
                    "heading": "Common mistakes",
                    "text": "An index that does not exist throws `ArrayIndexOutOfBoundsException` (or `IndexOutOfBoundsException` for a list). An empty array has no `nums[0]`.\n\n`length` for arrays, `length()` for Strings, `size()` for lists.\n\nRemoving items while walking forwards through the same list skips the item after each one you remove.\n\nTwo `Integer` objects should be compared with `.equals`, not `==` - `==` only works reliably for small numbers.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `a[0]` at the end?",
                    "code": "int[] a = {1, 2};\nint[] b = a;\nb[0] = 5;",
                    "answer": "`5`. b and a are two names for the same array. (In C++ the answer would be 1, because there b would be a copy.)",
                },
                {
                    "question": "What is `v` after calling `addNine(v)`?",
                    "code": "static void addNine(List<Integer> nums) {\n    nums.add(9);\n}\n\nList<Integer> v = new ArrayList<>(List.of(1));\naddNine(v);",
                    "answer": "`[1, 9]`. The method received a reference to the caller's list and changed it.",
                },
                {
                    "question": "What is `list` at the end?",
                    "code": "List<Integer> list = new ArrayList<>(List.of(10, 20, 30));\nlist.remove(1);",
                    "answer": "`[10, 30]`. `remove(1)` with an int removes the item at position 1. To remove the value 1 you would write `list.remove(Integer.valueOf(1))`.",
                },
                {
                    "question": "What does this print?",
                    "code": "Integer x = 1000;\nInteger y = 1000;\nSystem.out.println(x == y);\nSystem.out.println(x.equals(y));",
                    "answer": "`false`, then `true`. `==` asks whether x and y are the same object; equals compares the values. Always compare Integer objects with equals.",
                },
            ],
            "problems": [
                port(
                    "largest-number",
                    signature=fn("largest", "int", nums="array[int]"),
                    description="Return the largest number in the non-empty array nums. Do not use a library method - write the loop yourself.",
                    hints=[
                        "Read the numbers one by one while remembering only the biggest so far.",
                        "Keep a 'best so far' variable. Each new number either beats it and replaces it, or does not.",
                        "Start best at nums[0], not 0 - an array of negative numbers would break a start at 0.",
                        "Structure: int best = nums[0]; for (int x : nums) if (x > best) best = x; return best;",
                    ],
                    questions=[
                        "Why does starting with best = 0 fail for {-3, -1, -2}?",
                        "How many comparisons does your loop make for an array of n numbers?",
                    ],
                ),
                port(
                    "index-of",
                    signature=fn("index_of", "int", nums="array[int]", target="int"),
                    description="Return the index of the first occurrence of target in nums, or -1 if it is not there.",
                    hints=[
                        "The answer is a position, so you need to know where you are as you loop.",
                        "Use a counting loop over the indexes and look at nums[i]. The first match settles the answer.",
                        "Return i as soon as nums[i] == target. If the loop finishes, the target is not there.",
                        "Structure: for (int i = 0; i < nums.length; i++) if (nums[i] == target) return i; return -1;",
                    ],
                    questions=[
                        "Why is this a case where looping over positions is the right choice?",
                        "Why must return -1 come after the loop rather than in an else?",
                    ],
                ),
                port(
                    "only-evens",
                    signature=fn("only_evens", "list[int]", nums="array[int]"),
                    description="Return a new list containing only the even numbers from nums, in their original order.",
                    hints=[
                        "You are filtering: every number is either kept or skipped.",
                        "Build a new ArrayList and add only the numbers that pass the test.",
                        "Even means n % 2 == 0 - which also works for negative numbers in Java.",
                        "Structure: List<Integer> result = new ArrayList<>(); for (int n : nums) if (n % 2 == 0) result.add(n); return result;",
                    ],
                    questions=[
                        "Why does the result have to be a list and not an array?",
                        "What does your method return when no number is even?",
                    ],
                ),
                port(
                    "average",
                    signature=fn("average", "float", nums="array[int]"),
                    description="Return the average (mean) of the numbers in nums as a double. If the array is empty, return 0.",
                    hints=[
                        "An average is the total divided by how many values there are.",
                        "Add everything up, then divide by the length. Deal with the empty array before dividing.",
                        "The total and the length are both whole numbers, so dividing them directly is whole-number division. Cast one of them to double first.",
                        "Structure: if (nums.length == 0) return 0; int total = 0; add each number; return (double) total / nums.length;",
                    ],
                    questions=[
                        "Which test fails if you forget the cast, and why?",
                        "Why check nums.length == 0 rather than whether the total is 0?",
                    ],
                ),
                port(
                    "fizz-buzz",
                    signature=fn("fizz_buzz", "list[str]", n="int"),
                    description="Return a list of strings for the numbers 1 to n inclusive: \"Fizz\" for multiples of 3, \"Buzz\" for multiples of 5, \"FizzBuzz\" for multiples of both, and otherwise the number itself as a string. If n is 0, return an empty list.",
                    hints=[
                        "Look at every number from 1 to n once and decide which of four strings to add.",
                        "% tells you whether one number divides another. Build the result list as you loop.",
                        "Test 'multiple of both' first, or 15 is caught by the 'multiple of 3' branch. String.valueOf(i) turns a number into text.",
                        "Structure: List<String> result = new ArrayList<>(); for i from 1 to n: if both add \"FizzBuzz\", else if 3 add \"Fizz\", else if 5 add \"Buzz\", else add String.valueOf(i); return result;",
                    ],
                    questions=[
                        "Why does `i < n` give the wrong answer here?",
                        "Which order of checks breaks the 15 test, and why?",
                    ],
                ),
                port(
                    "running-total",
                    signature=fn("running_total", "list[int]", nums="array[int]"),
                    description="Return a new list in which each position holds the sum of all the numbers up to and including that position in nums. Do not change nums.",
                    hints=[
                        "Each output value is the previous output value plus one new number.",
                        "Keep two accumulators: a running sum and the result list.",
                        "Update the sum first, then add its current value to the result. Do not write into nums - it is the caller's array.",
                        "Structure: int total = 0; List<Integer> result = new ArrayList<>(); for (int n : nums) { total += n; result.add(total); } return result;",
                    ],
                    questions=[
                        "Why would re-adding everything from the start for each position be slower?",
                        "If you wrote the totals back into nums, who else would see the change?",
                    ],
                ),
                {
                    "id": "without-negatives",
                    "title": "Debug: Remove the Negatives",
                    "difficulty": "easy",
                    "description": "This method should return the numbers of nums without the negative ones, in the original order. It looks reasonable but gets several tests wrong. Trace withoutNegatives([-1, -2, 3]) by hand to see why, then fix it.",
                    "signature": fn("without_negatives", "list[int]", nums="list[int]"),
                    "starter": in_class("without-negatives", """
    public static List<Integer> withoutNegatives(List<Integer> nums) {
        for (int i = 0; i < nums.size(); i++) {
            if (nums.get(i) < 0) {
                nums.remove(i);
            }
        }
        return nums;
    }
"""),
                    "compare": "exact",
                    "tests": [
                        {"args": [[-1, -2, 3]], "expected": [3]},
                        {"args": [[1, -5, -6, 2]], "expected": [1, 2]},
                        {"args": [[]], "expected": []},
                        {"args": [[4, 5]], "expected": [4, 5]},
                        {"args": [[-1]], "expected": []},
                    ],
                    "hints": [
                        "Trace it: at i = 0 the loop removes -1, and everything shifts left one place. Then i becomes 1. Which number is at index 1 now - and which number was never looked at?",
                        "Removing while walking forward through the same list skips the item right after each removed one.",
                        "The simplest fix avoids removing altogether: build a separate result list and add only the numbers you want to keep. That also leaves the caller's list alone.",
                        "Structure: List<Integer> result = new ArrayList<>(); for (int n : nums) if (n >= 0) result.add(n); return result;",
                    ],
                    "questions": [
                        "Why did [-1] and [4, 5] pass with the bug?",
                        "The buggy version also changed the caller's list. Why is that a problem of its own?",
                    ],
                },
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-strings",
            "title": "Strings",
            "summary": "Index, cut, search, split and rebuild Strings - which can never be changed.",
            "lesson": [
                {
                    "heading": "String basics",
                    "text": "`s.charAt(i)` is the character at position i (a `char`), `s.length()` the length, `s.isEmpty()` checks for the empty string. Strings in Java are immutable: no method ever changes a String. Methods like `toUpperCase()` and `trim()` return a new String, and the original stays as it was.",
                    "code": "String word = \"python\";\nchar first = word.charAt(0);                  // 'p'\nchar last = word.charAt(word.length() - 1);   // 'n'\nString loud = word.toUpperCase();             // \"PYTHON\"\n// word is still \"python\"",
                },
                {
                    "heading": "substring and indexOf",
                    "text": "`s.substring(start, end)` copies the characters from start up to (not including) end - like Python's `s[start:end]`. `s.substring(start)` takes everything from start. `s.indexOf(text)` returns the position of the first match, or -1 if there is none; `s.contains(text)` just says whether it is there.",
                    "code": "String s = \"python\";\ns.substring(1, 4)     // \"yth\"\ns.substring(2)        // \"thon\"\ns.indexOf(\"th\")       // 2\ns.indexOf(\"z\")        // -1",
                },
                {
                    "heading": "Comparing strings: equals, never ==",
                    "text": "For objects, `==` asks 'is this the very same object?', not 'do these hold the same text?'. Two Strings with the same text can be different objects - for example one typed in the code and one built by `substring` - and then `==` is false. Always compare text with `a.equals(b)` (or `equalsIgnoreCase`). `==` is right for `char`, `int` and the other primitives.",
                    "code": "String a = \"hello\";\nString b = \"hello world\".substring(0, 5);\na == b          // false: two different objects\na.equals(b)     // true: the same text",
                },
                {
                    "heading": "Splitting into words",
                    "text": "`s.split(\" \")` cuts at every single space, so two spaces in a row give an empty piece. `s.trim().split(\"\\\\s+\")` cuts at any run of whitespace after removing spaces at both ends (`\\\\s+` is a pattern meaning 'one or more whitespace characters'). One trap: splitting an empty string gives an array with one empty string in it, not an empty array.",
                    "code": "\"a  b\".split(\" \")                 // {\"a\", \"\", \"b\"}\n\"  a  b \".trim().split(\"\\\\s+\")    // {\"a\", \"b\"}\n\"\".split(\"\\\\s+\")                 // {\"\"} - one empty piece!",
                },
                {
                    "heading": "Building strings",
                    "text": "Because Strings cannot change, build new ones: with `+` for a few pieces, or with a `StringBuilder` in a loop. A StringBuilder can also change one character with `setCharAt(i, c)`. `String.join(\" \", words)` joins an array or list of strings with a separator.",
                    "code": "StringBuilder sb = new StringBuilder(\"cat\");\nsb.setCharAt(0, 'C');          // \"Cat\"\nsb.append(\"s\");                // \"Cats\"\nString s = sb.toString();\nString.join(\"-\", List.of(\"a\", \"b\"))   // \"a-b\"",
                },
                {
                    "heading": "Common mistakes",
                    "text": "`s.toUpperCase();` on a line of its own does nothing useful - the new String is thrown away. Write `s = s.toUpperCase();`.\n\nComparing Strings with `==`.\n\n`charAt` with an index past the end throws `StringIndexOutOfBoundsException`.",
                },
            ],
            "quiz": [
                {
                    "question": "What are these three values?",
                    "code": "String s = \"python\";\ns.substring(1, 3)\ns.indexOf(\"th\")\ns.substring(4)",
                    "answer": "`\"yt\"` (from index 1 up to, not including, index 3), `2`, and `\"on\"`.",
                },
                {
                    "question": "What is `s` at the end?",
                    "code": "String s = \"ab\";\ns.toUpperCase();\ns.concat(\"c\");",
                    "answer": "Still `\"ab\"`. Both methods returned new Strings, which were thrown away. `s = s.toUpperCase();` would keep the result.",
                },
                {
                    "question": "How many pieces does each split give?",
                    "code": "\"a,b,,c\".split(\",\")\n\"  hi  there \".trim().split(\"\\\\s+\")",
                    "answer": "`4` (\"a\", \"b\", \"\" and \"c\") and `2` (\"hi\" and \"there\").",
                },
                {
                    "question": "What does this print?",
                    "code": "String a = \"java\";\nString b = \"javascript\".substring(0, 4);\nSystem.out.println(a == b);\nSystem.out.println(a.equals(b));",
                    "answer": "`false`, then `true`. substring built a new String object with the same text.",
                },
            ],
            "problems": [
                port(
                    "count-words",
                    signature=fn("count_words", "int", s="str"),
                    hints=[
                        "If you could get the words as an array, you would just count them.",
                        "s.trim().split(\"\\\\s+\") gives the words, however many spaces separate them.",
                        "Careful: splitting an empty string gives one empty piece. After trimming, check isEmpty() first - a string of only spaces has no words.",
                        "Structure: String t = s.trim(); if (t.isEmpty()) return 0; return t.split(\"\\\\s+\").length;",
                    ],
                    questions=[
                        "What does \"a  b\".split(\" \") give, and why is that a problem here?",
                        "How would you count words with a loop over the characters and no split?",
                    ],
                ),
                port(
                    "capitalize-words",
                    signature=fn("capitalize_words", "str", s="str"),
                    description="Return s with the first letter of every word in upper case and the rest of each word unchanged. Words are separated by single spaces.",
                    hints=[
                        "A word starts at position 0 and right after every space.",
                        "Strings cannot be changed, but a StringBuilder can: copy s into one and capitalise the right characters in it.",
                        "Character i starts a word when i == 0 or s.charAt(i - 1) == ' '. sb.setCharAt(i, Character.toUpperCase(s.charAt(i))) changes one character.",
                        "Structure: StringBuilder sb = new StringBuilder(s); for each index i: if (i == 0 || s.charAt(i - 1) == ' ') set character i to its upper case; return sb.toString();",
                    ],
                    questions=[
                        "Why must you check i == 0 before looking at s.charAt(i - 1)?",
                        "How would the solution change if words could be separated by several spaces?",
                    ],
                ),
                port(
                    "initials",
                    signature=fn("initials", "str", name="str"),
                    hints=[
                        "Two smaller jobs: get the words, then take one letter from each.",
                        "trim and split on \"\\\\s+\" give the words. Watch out for the empty name: it still gives one empty piece.",
                        "word.charAt(0) is the first character and Character.toUpperCase capitalises it. Skip empty pieces, and add each letter to a StringBuilder.",
                        "Structure: StringBuilder sb = new StringBuilder(); for (String word : name.trim().split(\"\\\\s+\")) if (!word.isEmpty()) sb.append(Character.toUpperCase(word.charAt(0))); return sb.toString();",
                    ],
                    questions=[
                        "Why does splitting at \"\\\\s+\" handle double spaces when splitting at \" \" does not?",
                        "Which test crashes if you forget the empty-piece check?",
                    ],
                ),
                port(
                    "is-palindrome-word",
                    signature=fn("is_palindrome_word", "bool", word="str"),
                    description="Return true if word reads the same forwards and backwards, treating upper and lower case as the same, and false otherwise. An empty string counts as a palindrome.",
                    hints=[
                        "A palindrome matches itself when reversed - or, equivalently, its first and last characters match, then the second and second-to-last, and so on.",
                        "Compare characters from both ends, moving inwards, after making the case the same.",
                        "Use two indexes, left = 0 and right = word.length() - 1, and compare Character.toLowerCase of both characters. Stop when they meet.",
                        "Structure: int left = 0, right = word.length() - 1; while (left < right) { if (the lower-cased characters differ) return false; left++; right--; } return true;",
                    ],
                    questions=[
                        "Why does \"Level\" fail without lower-casing?",
                        "Why does the empty word need no special case?",
                    ],
                ),
                port(
                    "longest-word",
                    signature=fn("longest_word", "str", s="str"),
                    hints=[
                        "Largest Number again, but comparing the lengths of words.",
                        "Go through the words and keep a 'best so far' word that is replaced only by a strictly longer one.",
                        "Start best as \"\": every real word is longer, and with no words \"\" is already the answer. Use > so the first of equally long words wins.",
                        "Structure: String best = \"\"; for (String word : s.trim().split(\"\\\\s+\")) if (word.length() > best.length()) best = word; return best;",
                    ],
                    questions=[
                        "Which test fails if you use >= instead of >?",
                        "Why does the empty piece from splitting \"\" do no harm here?",
                    ],
                ),
                {
                    "id": "shout",
                    "title": "Debug: Shout",
                    "difficulty": "easy",
                    "description": "shout(s) should return s with every letter in upper case. It compiles and runs, but returns the text unchanged. Find out why and fix it.",
                    "signature": fn("shout", "str", s="str"),
                    "starter": in_class("shout", "    public static String shout(String s) {\n        s.toUpperCase();\n        return s;\n    }\n"),
                    "compare": "exact",
                    "tests": [
                        {"args": ["hello"], "expected": "HELLO"},
                        {"args": ["Hi there"], "expected": "HI THERE"},
                        {"args": [""], "expected": ""},
                        {"args": ["ABC"], "expected": "ABC"},
                        {"args": ["a1!"], "expected": "A1!"},
                    ],
                    "hints": [
                        "toUpperCase is called - so where do the upper-case letters go?",
                        "Re-read 'String basics' in the lesson: what does toUpperCase do to the String it is called on?",
                        "Strings never change. toUpperCase returns a new String, and this code throws it away.",
                        "Structure: return s.toUpperCase(); (or assign it: s = s.toUpperCase();)",
                    ],
                    "questions": [
                        "Why did \"\" and \"ABC\" pass with the bug?",
                        "Why can Java share one String object between many variables safely?",
                    ],
                },
                port(
                    "valid-palindrome",
                    signature=fn("is_palindrome", "bool", s="str"),
                    description="Return true if s reads the same forwards and backwards once you ignore upper/lower case and skip every character that is not a letter or a digit. Otherwise return false. An empty string counts as a palindrome.",
                    hints=[
                        "Two jobs: throw away what does not count, then check what is left reads the same both ways.",
                        "Build a cleaned string with only letters and digits, lower-cased, then compare it from both ends.",
                        "Character.isLetterOrDigit(c) is true for letters and digits. Append Character.toLowerCase(c) to a StringBuilder, then use the two-index comparison from Palindrome Word.",
                        "Structure: StringBuilder sb = new StringBuilder(); for (char c : s.toCharArray()) if (Character.isLetterOrDigit(c)) sb.append(Character.toLowerCase(c)); then compare from both ends of sb; return true if no mismatch.",
                    ],
                    questions=[
                        "Could you skip the cleaned copy and move the two indexes past punctuation instead? What would that save?",
                        "What should happen for a string made only of punctuation?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-maps",
            "title": "Maps & Sets",
            "summary": "Count, group and look things up with HashMap, TreeMap and HashSet.",
            "lesson": [
                {
                    "heading": "HashMap and TreeMap",
                    "text": "`Map<String, Integer> ages = new HashMap<>();` maps keys to values like a Python dictionary. `put(key, value)` stores, `get(key)` reads, `containsKey(key)` checks. A `TreeMap` does the same and keeps the keys sorted. Like lists, maps hold objects: `Map<Character, Integer>`, not `Map<char, int>`.",
                    "code": "Map<String, Integer> ages = new HashMap<>();\nages.put(\"Ada\", 36);\nages.put(\"Alan\", 41);\nint a = ages.get(\"Ada\");                   // 36\nboolean known = ages.containsKey(\"Grace\");  // false",
                },
                {
                    "heading": "Missing keys give null",
                    "text": "`get` for a key that is not there returns `null` - no error yet. But storing that null in an `int`, or doing arithmetic with it, throws a `NullPointerException`. `getOrDefault(key, 0)` returns 0 instead of null, which makes counting short.",
                    "code": "Map<Character, Integer> counts = new HashMap<>();\nfor (char c : \"hello\".toCharArray()) {\n    counts.put(c, counts.getOrDefault(c, 0) + 1);\n}\n// {e=1, h=1, l=2, o=1}\n\nint x = counts.get('z');    // NullPointerException!",
                },
                {
                    "heading": "Looping over a map",
                    "text": "`keySet()` gives the keys, `values()` the values, and `entrySet()` both together: each entry has `getKey()` and `getValue()`. A `HashMap` visits its keys in no particular order; a `TreeMap` in sorted order.",
                    "code": "for (Map.Entry<String, Integer> entry : ages.entrySet()) {\n    String name = entry.getKey();\n    int age = entry.getValue();\n}",
                },
                {
                    "heading": "Grouping",
                    "text": "A map of lists needs its list created the first time a key appears. Either check `containsKey` and `put` a new list, or use `computeIfAbsent`, which creates the list only when the key is missing and returns the list either way.",
                    "code": "Map<Character, List<String>> byInitial = new HashMap<>();\nfor (String name : List.of(\"Ann\", \"Bob\", \"Amy\")) {\n    char first = name.charAt(0);\n    if (!byInitial.containsKey(first)) {\n        byInitial.put(first, new ArrayList<>());\n    }\n    byInitial.get(first).add(name);\n}\n// {A=[Ann, Amy], B=[Bob]}\n// the same, shorter: byInitial.computeIfAbsent(first, k -> new ArrayList<>()).add(name);",
                },
                {
                    "heading": "Sets",
                    "text": "`Set<Integer> seen = new HashSet<>();` holds each value at most once. `add` returns true if the value was new and false if it was already there; `contains` checks; `size` counts. `equals` between two maps (or two sets) compares their contents.",
                    "code": "Set<Integer> seen = new HashSet<>();\nseen.add(3);              // true\nseen.add(3);              // false - already there\nboolean has = seen.contains(3);   // true\nint n = seen.size();      // 1",
                },
                {
                    "heading": "Common mistakes",
                    "text": "Using the value of `get` for a key that may be missing - it is null.\n\nExpecting a `HashMap` to come out in any particular order.\n\nComparing two maps with `==` instead of `equals`.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `m.size()` at the end?",
                    "code": "Map<String, Integer> m = new HashMap<>();\nm.put(\"a\", 1);\nm.put(\"a\", 2);\nInteger x = m.get(\"b\");",
                    "answer": "`1`. The second put replaced the value for \"a\", and get never adds a key - x is just null.",
                },
                {
                    "question": "What is `s.size()`, and in what order does a loop visit s?",
                    "code": "Set<Integer> s = new TreeSet<>(List.of(3, 1, 3, 2));",
                    "answer": "`3` - duplicates are dropped - and a TreeSet visits its values in sorted order: 1, 2, 3.",
                },
                {
                    "question": "What does the last line do?",
                    "code": "Map<String, Integer> m = new HashMap<>();\nm.put(\"x\", 1);\nint v = m.get(\"y\");",
                    "answer": "It throws a `NullPointerException`: get returns null for the missing key, and null cannot be stored in an int. `m.getOrDefault(\"y\", 0)` would give 0.",
                },
            ],
            "problems": [
                port(
                    "char-count",
                    signature=fn("char_count", "dict[char,int]", s="str"),
                    description="Return a map from each character in s to the number of times it appears. Upper and lower case are different characters, and spaces count too.",
                    hints=[
                        "For every character you need to remember one number: how many times you have seen it.",
                        "A Map<Character, Integer> holds exactly that.",
                        "counts.getOrDefault(c, 0) is the count so far - 0 the first time you meet c. Put back one more than that.",
                        "Structure: Map<Character, Integer> counts = new HashMap<>(); for (char c : s.toCharArray()) counts.put(c, counts.getOrDefault(c, 0) + 1); return counts;",
                    ],
                    questions=[
                        "What goes wrong with counts.put(c, counts.get(c) + 1) on a new character?",
                        "How would you find the most common character from the finished map?",
                    ],
                ),
                port(
                    "unique-count",
                    signature=fn("unique_count", "int", nums="array[int]"),
                    description="Return how many different values the array nums contains.",
                    hints=[
                        "Duplicates should only be counted once. Which container ignores duplicates?",
                        "Put every value into a set and look at its size.",
                        "Set<Integer> s = new HashSet<>(); then add each number - adding a duplicate changes nothing.",
                        "Structure: build a HashSet from nums with a loop and return its size().",
                    ],
                    questions=[
                        "How would you do this without a set, and how much slower would it be?",
                        "What does a set lose that a list keeps?",
                    ],
                ),
                port(
                    "contains-duplicate",
                    signature=fn("contains_duplicate", "bool", nums="array[int]"),
                    description="Return true if any value appears at least twice in nums, and false if every element is distinct.",
                    hints=[
                        "As you walk through the array, the question for each number is: have I seen it before?",
                        "Comparing every pair is O(n^2). A container with fast membership checks makes it O(n).",
                        "A HashSet<Integer> seen: seen.contains(x) tells you whether x is there. (seen.add(x) even returns false when x was already there.)",
                        "Structure: Set<Integer> seen = new HashSet<>(); for (int x : nums) { if (seen.contains(x)) return true; seen.add(x); } return false;",
                    ],
                    questions=[
                        "What is the time complexity of the brute-force (every pair) approach?",
                        "How could you use the true/false that add returns to shorten your loop?",
                    ],
                ),
                port(
                    "first-unique-char",
                    signature=fn("first_unique_char", "str", s="str"),
                    description="Return the first character in s that appears exactly once, as a one-character String. If every character repeats (or s is empty), return an empty String.",
                    hints=[
                        "You cannot know whether a character is unique until you have seen the whole string.",
                        "Go through the string twice: once to count, once to find.",
                        "First pass: count into a Map<Character, Integer>. Second pass: walk s in order and look each count up. String.valueOf(c) makes a one-character String.",
                        "Structure: count every character; for (char c : s.toCharArray()) if (counts.get(c) == 1) return String.valueOf(c); return \"\";",
                    ],
                    questions=[
                        "Why must the second loop go over the string rather than over the map?",
                        "How many times is each character looked at in total?",
                    ],
                ),
                port(
                    "most-common-char",
                    signature=fn("most_common_char", "str", s="str"),
                    description="Return the character that appears most often in s, as a one-character String. If several share the highest count, return the one that appears first in s. Return an empty String for an empty s.",
                    hints=[
                        "Two things you have done before, glued together: count, then find the largest.",
                        "First pass: count into a map. Second pass: a 'best so far' search over s, comparing counts.",
                        "To get the earliest on a tie, walk s itself in order and replace the best only on a strictly greater count.",
                        "Structure: count; String best = \"\"; int bestCount = 0; for (char c : s.toCharArray()) if (counts.get(c) > bestCount) { best = String.valueOf(c); bestCount = counts.get(c); } return best;",
                    ],
                    questions=[
                        "Which earlier exercises did you combine here?",
                        "Why does >= instead of > break the 'mississippi' test?",
                    ],
                ),
                port(
                    "valid-anagram",
                    signature=fn("is_anagram", "bool", s="str", t="str"),
                    description="Return true if t is an anagram of s - the same characters, the same number of times each, in any order. Otherwise return false.",
                    hints=[
                        "Anagrams contain the same letters the same number of times; only the order differs.",
                        "Count the characters of both strings.",
                        "Two maps are equal with equals() when they hold exactly the same keys and values. A small helper method that counts a string avoids writing the loop twice.",
                        "Structure: build a Map<Character, Integer> of counts for s and for t; return countsS.equals(countsT);",
                    ],
                    questions=[
                        "Strings of different lengths can never be anagrams. Where could you check that first?",
                        "Why would == between the two maps give the wrong answer?",
                    ],
                ),
                port(
                    "group-by-first-letter",
                    signature=fn("group_by_first_letter", "dict[char,list[str]]", words="array[str]"),
                    description="words is an array of non-empty lower-case words. Return a map from each first letter to the list of words starting with it, keeping the words in their original order.",
                    hints=[
                        "Each first letter needs its own list. A map from Character to List<String> holds that.",
                        "For each word, find its group - creating it if the letter is new - and add the word to it.",
                        "If !groups.containsKey(c), put a new ArrayList<>() for c first. Then groups.get(c).add(word).",
                        "Structure: Map<Character, List<String>> groups = new HashMap<>(); for (String w : words) { char c = w.charAt(0); create the list if missing; groups.get(c).add(w); } return groups;",
                    ],
                    questions=[
                        "What happens if you call groups.get(c).add(w) before creating the list?",
                        "How would you group by word length instead?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-functions",
            "title": "Methods & Exceptions",
            "summary": "Split problems into small methods, overload them, and throw and catch exceptions.",
            "lesson": [
                {
                    "heading": "Small methods that call each other",
                    "text": "Decomposition works the same in every language: name a piece of the problem, solve it in its own method, then use it. Inside one class, methods can call each other in any order - a helper can be written above or below the method that uses it.",
                    "code": "public static boolean isVowel(char c) {\n    return \"aeiou\".indexOf(Character.toLowerCase(c)) >= 0;\n}\n\npublic static int countVowels(String s) {\n    int count = 0;\n    for (char c : s.toCharArray()) {\n        if (isVowel(c)) count++;\n    }\n    return count;\n}",
                },
                {
                    "heading": "Overloading instead of default values",
                    "text": "Java has no default parameter values. Instead, a class can have several methods with the same name and different parameters - overloading. The short version usually calls the long one with the default filled in.",
                    "code": "public static String greet(String name, String greeting) {\n    return greeting + \", \" + name + \"!\";\n}\n\npublic static String greet(String name) {\n    return greet(name, \"Hello\");\n}\n\ngreet(\"Ada\");               // \"Hello, Ada!\"\ngreet(\"Ada\", \"Welcome\");    // \"Welcome, Ada!\"",
                },
                {
                    "heading": "Throwing exceptions",
                    "text": "`throw` stops the method and reports an error. Exceptions are objects, created with `new`. `IllegalArgumentException` is for a bad value (Python's ValueError); `IllegalStateException` for an object that cannot do this right now. Give it a message.",
                    "code": "public static double squareRoot(double n) {\n    if (n < 0) {\n        throw new IllegalArgumentException(\"n must not be negative\");\n    }\n    return Math.sqrt(n);\n}",
                },
                {
                    "heading": "Catching exceptions",
                    "text": "`try { ... } catch (NumberFormatException e) { ... }` runs the try block and jumps to the catch block if that exception is thrown. `Integer.parseInt(text)` converts text to an int and throws `NumberFormatException` unless the whole text is a whole number - \"12abc\", \"3.5\", \" 12\" (with a space) and \"\" all throw. An optional + or - sign is allowed.",
                    "code": "int number;\ntry {\n    number = Integer.parseInt(\"abc\");\n} catch (NumberFormatException e) {\n    number = 0;\n}",
                },
                {
                    "heading": "Checked and unchecked",
                    "text": "The exceptions in this course are unchecked: any method may throw them without warning. Java also has checked exceptions (like `IOException` for files) that a method must declare with `throws` - you will meet them when your programs read files.",
                },
                {
                    "heading": "Common mistakes",
                    "text": "Catching every exception with `catch (Exception e)` hides real bugs too - name the exception you expect.\n\nForgetting `new`: `throw IllegalArgumentException(...)` does not compile.",
                },
            ],
            "quiz": [
                {
                    "question": "What do these two calls return?",
                    "code": "static int f(int x, int y) {\n    return x * y;\n}\nstatic int f(int x) {\n    return f(x, 2);\n}\n\nf(3)\nf(3, 3)",
                    "answer": "`6` and `9`. f(3) calls the one-parameter version, which calls the other with y = 2.",
                },
                {
                    "question": "Which of these throw NumberFormatException?",
                    "code": "Integer.parseInt(\"42\")\nInteger.parseInt(\"-7\")\nInteger.parseInt(\"4 2\")\nInteger.parseInt(\"+5\")\nInteger.parseInt(\"\")",
                    "answer": "Only `\"4 2\"` and `\"\"`. A leading + or - is fine; anything else that is not a digit makes parseInt throw.",
                },
                {
                    "question": "What is `result`?",
                    "code": "static int parse(String t) {\n    try {\n        return Integer.parseInt(t);\n    } catch (NumberFormatException e) {\n        return -1;\n    }\n}\n\nint[] result = {parse(\"12\"), parse(\"x\"), parse(\"7\")};",
                    "answer": "`{12, -1, 7}`. parseInt(\"x\") throws, and the catch turns that into -1.",
                },
            ],
            "problems": [
                port(
                    "safe-divide",
                    signature=fn("safe_divide", "float", a="float", b="float"),
                    description="Return a divided by b. If b is zero, throw an IllegalArgumentException.",
                    hints=[
                        "There is one input your method must refuse. Everything else is an ordinary division.",
                        "Check for the bad input first.",
                        "throw new IllegalArgumentException(\"b must not be zero\"); stops the method with an error.",
                        "Structure: if (b == 0) throw new IllegalArgumentException(...); return a / b;",
                    ],
                    questions=[
                        "What does dividing a double by zero give in Java if you do not check? And an int by zero?",
                        "Why is an exception better than returning 0?",
                    ],
                ),
                port(
                    "to-int",
                    signature=fn("to_int", "int", text="str", fallback=("int", 0)),
                    starter=in_class("to-int", """
    public static int toInt(String text, int fallback) {
        // your code here
        return 0;
    }

    // With no fallback given, the fallback is 0
    public static int toInt(String text) {
        return toInt(text, 0);
    }
"""),
                    description="Convert text to a whole number. If text is not exactly a whole number - digits with an optional + or - sign, and nothing else, not even spaces - return fallback instead. The one-parameter version, already written, uses 0 as the fallback.",
                    tests=[
                        {"args": ["42"], "expected": 42},
                        {"args": ["abc", -1], "expected": -1},
                        {"args": ["-7"], "expected": -7},
                        {"args": ["abc"], "expected": 0},
                        {"args": ["", 5], "expected": 5},
                        {"args": ["3.5"], "expected": 0, "edge": "text after the number"},
                        {"args": ["12abc"], "expected": 0, "edge": "text after the number"},
                        {"args": [" 12"], "expected": 0, "edge": "spaces around the number"},
                    ],
                    hints=[
                        "Integer.parseInt already converts text. Your job is the cases where it refuses.",
                        "parseInt throws NumberFormatException for anything that is not exactly a whole number. Catch that.",
                        "Return the parsed value inside the try block, and the fallback inside the catch block.",
                        "Structure: try { return Integer.parseInt(text); } catch (NumberFormatException e) { return fallback; }",
                    ],
                    questions=[
                        "How does overloading do the job of a default parameter value here?",
                        "parseInt also throws for \"99999999999\". Why?",
                    ],
                ),
                port(
                    "parse-scores",
                    signature=fn("parse_scores", "list[int]", text="str"),
                    description="text holds scores separated by commas, like \"90,80,abc,70\". Return a list of the pieces that are whole numbers, as ints, in order - skip every piece that is not entirely a number.",
                    tests=[
                        {"args": ["90,80,abc,70"], "expected": [90, 80, 70]},
                        {"args": ["1,2,3"], "expected": [1, 2, 3]},
                        {"args": [""], "expected": []},
                        {"args": ["x,y"], "expected": []},
                        {"args": ["7"], "expected": [7]},
                        {"args": ["10,,20"], "expected": [10, 20]},
                        {"args": ["5x,6"], "expected": [6], "edge": "text after the number"},
                    ],
                    hints=[
                        "Plan: cut the text into pieces at the commas, try to turn each piece into a number, keep the ones that work.",
                        "text.split(\",\") gives the pieces. Empty pieces (from \"\" or \",,\") are not numbers, so they are skipped like any other bad piece.",
                        "Turning a piece into a number is To Int again: Integer.parseInt inside try/catch. Add the number inside the try block, so a bad piece adds nothing.",
                        "Structure: List<Integer> result = new ArrayList<>(); for (String piece : text.split(\",\")) { try { result.add(Integer.parseInt(piece)); } catch (NumberFormatException e) { } } return result;",
                    ],
                    questions=[
                        "Why does the empty string give an empty list, not an error?",
                        "Why does \"10,,20\" produce an empty piece?",
                    ],
                ),
                port(
                    "primes",
                    description="Write two methods. isPrime(n) returns true if n is a prime number - a whole number greater than 1 whose only divisors are 1 and itself - and false otherwise. primesUpTo(n) returns a list of all the primes from 2 to n inclusive, in order, and must use isPrime to decide.",
                    starter=in_class("primes", """
    public static boolean isPrime(int n) {
        // your code here
        return false;
    }

    public static List<Integer> primesUpTo(int n) {
        // your code here
        return new ArrayList<>();
    }
"""),
                    hints=[
                        "Solve the small problem first: write isPrime on its own. Then primesUpTo is the filtering pattern with isPrime as the test.",
                        "Numbers below 2 are never prime. Otherwise n is prime if no d from 2 to n - 1 divides it evenly - and the first divisor you find settles the answer.",
                        "A divisor test is n % d == 0. Return false inside the loop, true after it.",
                        "Structure: isPrime: if (n < 2) return false; for (int d = 2; d < n; d++) if (n % d == 0) return false; return true. primesUpTo: List<Integer> result = new ArrayList<>(); for k from 2 to n: if (isPrime(k)) result.add(k); return result;",
                    ],
                    questions=[
                        "Why is it enough to check divisors d with d * d <= n?",
                        "How did splitting the problem into two methods make each part easier?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-recursion",
            "title": "Recursion",
            "summary": "Solve a problem by solving a smaller version of the same problem.",
            "lesson": [
                {
                    "heading": "The same idea as in Python",
                    "text": "A recursive method calls itself on a smaller problem until it reaches a base case it can answer directly. Every recursive method needs both parts: a base case, and a recursive case that makes the input smaller.",
                    "code": "public static long factorial(int n) {\n    if (n == 0) {\n        return 1;                    // base case\n    }\n    return n * factorial(n - 1);     // smaller problem\n}",
                },
                {
                    "heading": "No slicing: pass a position instead",
                    "text": "Python's `nums[1:]` makes a new, shorter list. Java arrays cannot be sliced, and copying part of the array at every step would be slow. The usual Java way is a helper method with an extra parameter that says where 'the rest' starts.",
                    "code": "public static int totalFrom(int[] nums, int start) {\n    if (start == nums.length) {\n        return 0;                                // nothing left\n    }\n    return nums[start] + totalFrom(nums, start + 1);\n}\n\npublic static int total(int[] nums) {\n    return totalFrom(nums, 0);\n}",
                },
                {
                    "heading": "Strings",
                    "text": "For strings, `s.substring(1)` is 'everything after the first character' - a smaller string to recurse on, like Python's `s[1:]`.",
                },
                {
                    "heading": "When it goes wrong",
                    "text": "If the input never gets smaller, or the base case is never reached, the calls pile up until Java runs out of stack space and throws a `StackOverflowError`. Antivibe reports it as a stack overflow.",
                },
                {
                    "heading": "Trust the recursion",
                    "text": "As in Python: get the base case right, assume the call on the smaller input already works, and ask only how to turn that answer into the answer for the whole.",
                },
            ],
            "quiz": [
                {
                    "question": "What does `r(3)` return?",
                    "code": "static int r(int n) {\n    if (n == 0) return 0;\n    return n + r(n - 1);\n}",
                    "answer": "`6`: 3 + 2 + 1 + 0.",
                },
                {
                    "question": "What does `w(\"abc\")` return?",
                    "code": "static String w(String s) {\n    if (s.isEmpty()) return \"\";\n    return w(s.substring(1)) + s.charAt(0);\n}",
                    "answer": "`\"cba\"`: w(\"abc\") = w(\"bc\") + 'a' = (w(\"c\") + 'b') + 'a' = ((\"\" + 'c') + 'b') + 'a'.",
                },
                {
                    "question": "What happens when you call `h(3)`?",
                    "code": "static int h(int n) {\n    if (n == 0) return 0;\n    return h(n) + 1;\n}",
                    "answer": "A `StackOverflowError`: h(3) calls h(3) forever, because the input never gets smaller.",
                },
            ],
            "problems": [
                port(
                    "factorial",
                    signature=fn("factorial", "long", n="int"),
                    hints=[
                        "5! is 5 x 4 x 3 x 2 x 1. The part after the 5 is 4!.",
                        "The factorial of n is n times the factorial of n - 1.",
                        "The chain has to stop: the factorial of 0 is 1 with no calculation. The return type is long because factorials grow very fast.",
                        "Structure: if (n == 0) return 1; return n * factorial(n - 1);",
                    ],
                    questions=[
                        "What happens if you leave out the base case?",
                        "For which n does the answer stop fitting in a long?",
                    ],
                ),
                port(
                    "power",
                    signature=fn("power", "long", base="int", exp="int"),
                    description="Return base raised to the power exp, where exp is a whole number 0 or greater. Write it recursively, without Math.pow().",
                    hints=[
                        "2 to the power 10 is 2 times 2 to the power 9 - the same shape as factorial.",
                        "Find the smallest exponent whose answer needs no multiplication. That is the base case.",
                        "Anything to the power 0 is 1. Otherwise multiply base by power(base, exp - 1).",
                        "Structure: if (exp == 0) return 1; return base * power(base, exp - 1);",
                    ],
                    questions=[
                        "How many calls does power(2, 10) make?",
                        "power(2, 10) = power(2, 5) squared. How could that idea make far fewer calls?",
                    ],
                ),
                {
                    "id": "count-down",
                    "title": "Debug: Count Down",
                    "difficulty": "easy",
                    "description": "countDown(n) should return the list [n, n - 1, ..., 1, 0]. Instead it crashes for most inputs. Find the bug and fix it.",
                    "signature": fn("count_down", "list[int]", n="int"),
                    "starter": in_class("count-down", """
    public static List<Integer> countDown(int n) {
        if (n == 0) {
            List<Integer> base = new ArrayList<>();
            base.add(0);
            return base;
        }
        List<Integer> result = new ArrayList<>();
        result.add(n);
        result.addAll(countDown(n));
        return result;
    }
"""),
                    "compare": "exact",
                    "tests": [
                        {"args": [3], "expected": [3, 2, 1, 0]},
                        {"args": [1], "expected": [1, 0]},
                        {"args": [0], "expected": [0]},
                        {"args": [5], "expected": [5, 4, 3, 2, 1, 0]},
                        {"args": [2], "expected": [2, 1, 0]},
                    ],
                    "hints": [
                        "The results panel says 'stack overflow'. Write out the calls by hand for countDown(1). What does the second call receive?",
                        "Every recursive call must get a smaller problem, so it eventually reaches the base case.",
                        "The base case is fine. The recursive call passes n unchanged, so n never reaches 0.",
                        "Structure: the recursive call should count down from n - 1.",
                    ],
                    "questions": [
                        "Why did countDown(0) pass with the bug?",
                        "What would happen with countDown(-1), and how could you guard against it?",
                    ],
                },
                port(
                    "sum-list",
                    signature=fn("sum_list", "int", nums="array[int]"),
                    description="Return the sum of the numbers in nums, recursively - no loops. You may write a helper method.",
                    hints=[
                        "The lesson's 'pass a position instead' example is exactly this problem. Try it without looking back.",
                        "The sum is the first item plus the sum of the rest. With no slicing, 'the rest' means 'from the next position onwards'.",
                        "Write a helper sumFrom(nums, start). Its base case is start == nums.length: nothing left, so 0.",
                        "Structure: static int sumFrom(int[] nums, int start) { if (start == nums.length) return 0; return nums[start] + sumFrom(nums, start + 1); } and sumList returns sumFrom(nums, 0).",
                    ],
                    questions=[
                        "Trace sumList({1, 2, 3}) on paper the way the lesson does.",
                        "What happens to the recursive version for an array of a million numbers, and why?",
                    ],
                ),
                port(
                    "reverse-recursive",
                    signature=fn("reverse_recursive", "str", s="str"),
                    description="Return s reversed, using recursion - no loops and no StringBuilder.reverse().",
                    hints=[
                        "Split the string into its first character and the rest. If the rest were already reversed, where does the first character go?",
                        "Reverse of \"abc\" = (reverse of \"bc\") followed by 'a'.",
                        "s.charAt(0) is the first character and s.substring(1) the rest. The empty string is its own reverse.",
                        "Structure: if (s.isEmpty()) return \"\"; return reverseRecursive(s.substring(1)) + s.charAt(0);",
                    ],
                    questions=[
                        "Trace reverseRecursive(\"abc\") and write each call's result.",
                        "Could the base case be a one-character string instead? What else would have to change?",
                    ],
                ),
            ],
        },
    ],
}
