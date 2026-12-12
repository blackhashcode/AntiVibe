# AntiVibe
### SAY RIP TO VIBE CODING

# Antivibe.ai VS Code Extension

🚀 **Learn to code, don't just copy-paste!** Antivibe.ai is a coding tutor inside VS Code. It takes you from your first function to data structures and algorithms, one milestone at a time, in **Python**, **C++** or **Java**. You write every line. Antivibe gives you lessons, tests your code, and nudges you with hints instead of solutions.

## Features

### Three languages, one path

- 🌐 **Python, C++ and Java**: each language has its own learning path, with lessons written for that language. Switch with the 🌐 button at the top of the Learning Path (or **Antivibe: Choose Language**). Progress is kept separately per language, and exercise files go in their own folder (`antivibe-practice/`, `antivibe-practice/cpp/`, `antivibe-practice/java/`)
- 🗺️ **Three tracks per language**: Fundamentals, Object-Oriented Programming, and Data Structures & Algorithms - 19 milestones in all
- 🏋️ **81-82 exercises per language** (Python 81, C++ 82, Java 82), from Rectangle Area to Binary Search Trees and Dynamic Programming
- 🐞 **Debug exercises**: start from code that almost works - trace it, find the bug and fix it. C++ and Java have their own language-specific bugs (integer division, a `switch` without `break`, a string method whose result is thrown away, a field that hides the parent's, removing from a list while walking it)

### Learning

- 📖 **Lessons**: each milestone starts with a short lesson - the concept, examples, and the mistakes beginners make
- ❓ **Check-yourself quizzes**: predict what a piece of code does, then reveal the answer
- 📝 **Starter files with a plan**: each exercise opens as a file with the task, examples, a Plan section to fill in, and an empty function or class to complete. Files are never overwritten
- 🔒 **Milestones unlock in order**: solve every exercise in a milestone to open the next one (can be turned off)
- 💡 **Progressive hints**: four hints per exercise, unlocked one at a time - from a conceptual nudge to the code structure, never the full solution
- 🔍 **Free-form hints**: select any code in any file, describe the problem, and get a hint even outside the learning path

### Checking your code

- 🧪 **Check My Solution** (`Ctrl+Alt+T`): runs your code against the tests and shows, for every test, the code that ran, the expected value and what you got
- 🧱 **Edge cases called out**: tests for empty input, zero, negative numbers, a single item, invalid input or a brand-new object are labelled, so you learn to think of them yourself
- 🚨 **Clear errors**: syntax and compile errors, exceptions and crashes point at the line in your file; infinite loops are stopped and reported; a forgotten `return` or a renamed function is explained
- ⚙️ **Real compilers**: C++ is built with g++ (or clang++), Java with your JDK's `javac`, and both run on your own machine
- 🧑‍🏫 **Code review** (Python): after each check, notes on how the code is written - looping over positions instead of items, `if ...: return True else: return False`, changing a list you were given, and more

### Your progress

- 🗂️ **Learning Path sidebar**: every track and milestone, what you have solved, and what is still locked
- ▶️ **Continue Learning**: one click opens your next unsolved exercise, and the lesson when you start a new milestone
- 💾 **Auto-save**: exercise files save themselves a moment after you stop typing - never an Untitled document or a Save As dialog
- 📈 **Learning history**: every exercise opened, lesson read, hint revealed, check run and large paste is appended to `antivibe-practice/history.jsonl`, with your code and the results, for analysing your progress later

## Quick Start

### Prerequisites

- VS Code 1.85 or newer
- Node.js (to build the VS Code extension)
- Python 3.9+ (for the backend server and for running your solutions)
- For C++: g++ (or clang++) on the PATH - on Windows, for example from MSYS2
- For Java: a JDK, version 17 or newer (`javac -version` should work in a terminal)

### Installation & Setup

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd AntiVibe
```

2. **Setup Backend Server**
```bash
cd antivibe-backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Setup VS Code Extension**
```bash
cd antivibe-ai
npm install
```

### Running the Application

1. **Start the Backend Server** (Terminal 1):
```bash
cd antivibe-backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn main:app --reload --port 8000
```

2. **Run the VS Code Extension**: open the `antivibe-ai` folder in VS Code, run `npm run compile`, then press `F5` to launch the extension development window. Your exercise files are kept in `antivibe-practice/` inside the folder you have open - or in `~/antivibe/antivibe-practice` if no folder is open (set `antivibe.practiceFolder` to choose another place). They are saved automatically, so there is never a Save As dialog.

### Usage

1. Click the **Antivibe flag** in the activity bar (far left) to open the **Learning Path**. It shows every track and milestone, what you have solved, and what is still locked.
2. Press the **▶ Continue Learning** button at the top of the Learning Path (or run `Antivibe: Continue Learning` from the Command Palette, `Ctrl+Shift+P`). It opens your next unsolved exercise - and the lesson, when you start a new milestone.
3. **Read the lesson** and answer its "Check yourself" questions, then **write a plan and your solution** in the exercise file. Keep the function and class names from the starter code. Exercise files live in `antivibe-practice/` and are never overwritten.
4. **Antivibe: Check My Solution** (`Ctrl+Alt+T`) - runs the tests and opens a results panel. Syntax errors, exceptions (with line numbers), infinite loops and a forgotten `return` are all reported.
5. **Antivibe: Get Hint** (`Ctrl+Shift+H`) - reveals the next hint for the exercise:
   - 🚀 Hint 1: Conceptual nudge
   - 💡 Hint 2: Approach
   - 🔧 Hint 3: Implementation hint
   - 🎯 Hint 4: Code structure
6. When every exercise in a milestone passes, the next milestone unlocks.

Other commands: **Antivibe: Pick an Exercise** (any exercise in an unlocked milestone), **Antivibe: Open Lesson**, **Antivibe: Open My History**, **Antivibe: Refresh Learning Path** and **Antivibe: Reset Progress**.

**Your history:** `antivibe-practice/history.jsonl` gets one line (a JSON object) per event: `open`, `lesson`, `hint`, `check` (attempt number, hints used so far, each test's result and edge case, the code-review notes and your code) and `large_insert` (80+ characters arriving in one go, which is usually a paste). It stays on your machine; delete the file to start a fresh history.

**Free-form hints:** in any file that is not an exercise, select some code and run **Antivibe: Get Hint**. Choose a hint level and describe the problem to get a general hint.

### Settings

- `antivibe.apiUrl` - backend address (default `http://localhost:8000/api`)
- `antivibe.pythonPath` - Python interpreter used to run your solutions (default `python`)
- `antivibe.lockMilestones` - keep milestones locked until the previous one is finished (default on; turn off to open any exercise)
- `antivibe.language` - the language the Learning Path shows: `python`, `cpp` or `java`
- `antivibe.cppCompiler` - the C++ compiler (default `g++`)
- `antivibe.javaHome` - the JDK folder, if `javac` is not on the PATH and JAVA_HOME is not set
- `antivibe.autoSave` - save exercise files automatically a moment after you stop typing (default on); a check always saves too
- `antivibe.practiceFolder` - where to keep `antivibe-practice/` (default: the open folder, or `~/antivibe`)

### Keyboard shortcuts

| Shortcut | Command |
| --- | --- |
| `Ctrl+Alt+T` | Check My Solution |
| `Ctrl+Shift+H` | Get Hint |

## The Learning Path

All three languages follow the same path, so you can learn a concept in one language and practise it again in another. The tables show the Python path; the C++ and Java differences are listed after them.

### Track 1: Python Fundamentals

| # | Milestone | Exercises |
| --- | --- | --- |
| 1 | Values, Variables & Functions | Rectangle Area, Full Name, Debug: Average of Two, Hours and Minutes |
| 2 | Making Decisions | Even or Odd, Sign of a Number, Letter Grade, Leap Year |
| 3 | Loops | Sum to N, Sum of the Evens, Count a Character, Count the Vowels, Debug: Has a Digit, Sum of Digits, Reverse a String |
| 4 | Lists | Largest Number, Index Of, Keep the Evens, Average, Fizz Buzz, Running Total, Debug: Remove the Negatives |
| 5 | Strings | Count the Words, Capitalise Each Word, Initials, Palindrome Word, Longest Word, Debug: Remove the Spaces, Valid Palindrome |
| 6 | Dictionaries & Sets | Character Count, Count the Different Values, Contains Duplicate, First Unique Character, Most Common Character, Valid Anagram, Group by First Letter |
| 7 | Functions & Errors | Safe Divide, Text to Number, Parse the Scores, Primes (Two Functions) |
| 8 | Recursion | Factorial, Power, Debug: Count Down, Sum a List Recursively, Reverse a String Recursively |

### Track 2: Object-Oriented Programming

| # | Milestone | Exercises |
| --- | --- | --- |
| 1 | Classes & Objects | Counter, Debug: Light Switch, Rectangle, Playlist |
| 2 | Protecting State & Special Methods | Bank Account, Point, Inventory |
| 3 | Inheritance & Polymorphism | Animal Sounds, Debug: Vehicles, Shapes |
| 4 | Building Data Structures | Stack, Queue, Text Editor with Undo |

### Track 3: Data Structures & Algorithms

| # | Milestone | Exercises |
| --- | --- | --- |
| 1 | Complexity, Arrays & Hashing | Pair With Sum, Two Sum, Missing Number |
| 2 | Two Pointers | Pair Sum in a Sorted List, Merge Two Sorted Lists, Is Subsequence |
| 3 | Stacks in Action | Valid Parentheses, Remove Adjacent Duplicates, Reverse Polish Notation |
| 4 | Binary Search | Binary Search, Whole Square Root, First Element At Least X |
| 5 | Linked Lists | Search a Linked List, Linked List, Reverse a Linked List |
| 6 | Binary Search Trees | Insert and Search, In-Order Traversal, Height, Minimum and Maximum, Debug: Is It a BST?, Remove a Value |
| 7 | From Recursion to Dynamic Programming | Fibonacci, Fast, Climbing Stairs, Maximum Subarray |

### C++ and Java

Same 19 milestones and exercises, with lessons rewritten for each language:

| Python | C++ | Java |
| --- | --- | --- |
| Values, Variables & Functions | Programs, Types & Functions | Classes, Types & Methods |
| Making Decisions | + Debug: Classify a Number | + Debug: Weekday or Weekend (`switch` without `break`) |
| Lists | Vectors | Arrays & Lists |
| Strings: Debug: Remove the Spaces | Debug: Shout | Debug: Shout (`toUpperCase()` result thrown away) |
| Dictionaries & Sets | Maps & Sets | Maps & Sets |
| Functions & Errors | Functions & Exceptions | Methods & Exceptions (default parameters become overloads) |
| Classes & Objects: Debug: Light Switch | Debug: Thermostat | Debug: Thermostat (a parameter shadows the field) |
| Protecting State & Special Methods | Encapsulation & Operators | Encapsulation, equals & toString |
| Inheritance & Polymorphism | Inheritance & Virtual Functions | Inheritance & Polymorphism |
| Linked Lists | Linked Lists & Pointers | Linked Lists & References |

In Java every exercise is a small class named after it, in a file of the same name - for example `RectangleArea.java` with `public static double rectangleArea(...)`.

**Debug exercises** start from code that almost works. Your job is to trace it, find the bug and fix it - the skill you need most when your own code fails.

**Adding content:** the Python tracks live in `antivibe-backend/curriculum_python.py`, `curriculum_oop.py` and `curriculum_dsa.py`, the C++ tracks in `curriculum_cpp_*.py` and the Java tracks in `curriculum_java_*.py`; the format is described at the top of `problems.py`. Add a reference solution to `tests/reference_solutions*.py`, and `pytest` checks that the lesson and exercise are complete, that the starter code fails, and that the tests can actually be passed.

## API Endpoints

- `GET /api/languages` - Languages with a curriculum
- `GET /api/curriculum?language=cpp` - Tracks, milestones and exercise titles in learning order (all exercise routes take `?language=`, default `python`)
- `GET /api/milestones/{id}` - A milestone with its lesson
- `GET /api/problems` - List all exercises
- `GET /api/problems/{id}` - Statement, starter code, examples and test cases
- `GET /api/problems/{id}/hints?upto=N` - Hints 1 to N for an exercise
- `POST /api/hint` - Free-form hint for a described problem
- `GET /api/health` - Check server status
- `GET /api/problem-types` - Problem types the free-form hints recognise

## Project Structure

```
AntiVibe/
├── antivibe-backend/           # FastAPI server
│   ├── main.py                 # API
│   ├── problems.py             # Assembles the curriculum; describes the content format
│   ├── curriculum_python.py    # Track 1: lessons, exercises, tests, hints
│   ├── curriculum_oop.py       # Track 2
│   ├── curriculum_dsa.py       # Track 3
│   ├── classic_problems.py     # Classic algorithm problems used by the tracks
│   ├── curriculum_cpp*.py      # The C++ tracks
│   ├── curriculum_java*.py     # The Java tracks
│   ├── languages.py            # Starter code and value formats per language
│   ├── tests/                  # pytest suite
│   └── requirements.txt        # Python dependencies
└── antivibe-ai/                # VS Code extension
    ├── src/
    │   ├── extension.ts        # Commands
    │   ├── api/                # Backend client
    │   ├── curriculum.ts       # Milestone progress and locking rules
    │   ├── tree.ts             # Learning Path sidebar
    │   ├── problemFile.ts      # Starter files
    │   ├── runner.ts           # Runs solutions against tests
    │   ├── views.ts            # Lesson, hint and results panels
    │   └── test/               # Unit and end-to-end tests
    ├── runner/                 # Test harness: run_tests.py, plus cpp_runner.py and java_runner.py
    └── package.json            # Extension config
```

Your solution runs on your own machine, in a separate process started by the extension (Python solutions are stopped after 10 seconds; C++ and Java are compiled first and each test gets 3 seconds). The backend never executes code. Progress is stored by VS Code on your machine.

## Development

**Backend:**
```bash
cd antivibe-backend
pip install -r requirements-dev.txt
pytest
```

**Extension:**
```bash
cd antivibe-ai
npm run watch              # Auto-compile on changes, press F5 to debug
npm test                   # Unit tests
npm run test:integration   # End-to-end test in a real VS Code window (backend must be running)
```

## Troubleshooting

**"Antivibe can't reach its backend"?**
- Check if backend is running on port 8000
- Verify `curl http://localhost:8000/api/health` works
- If it runs elsewhere, set `antivibe.apiUrl`
- Press the refresh button at the top of the Learning Path once it is running

**C++ exercises say the compiler can't be found?**
- Make sure `g++ --version` works in a terminal (on Windows, for example via MSYS2)
- Or set `antivibe.cppCompiler` to `clang++` or a full path

**Java exercises say the JDK can't be found?**
- Make sure `javac -version` works in a terminal (JDK 17 or newer)
- Or set JAVA_HOME, or `antivibe.javaHome`, to the JDK folder

**"Could not start Python"?**
- Make sure `python --version` works in a terminal
- Otherwise set `antivibe.pythonPath` to your interpreter (e.g. `python3` or a full path)

**A lesson, hint or results panel is blank?**
- Run `Developer: Reload Window`, or close every VS Code window and start again

**Extension not working?**
- Check Developer Tools (Help → Toggle Developer Tools)
- Verify `npm run compile` succeeds

## What's Next

- More milestones (graphs, sorting, file handling)
- Hints that react to your code and your failing tests
- A code review for C++ and Java solutions

## Contributing

This is an early prototype! Feel free to suggest features or report issues.

---

**Remember**: The goal is understanding, not just solving! 🧠

*Backend server must be running for lessons, exercises and hints to work!*
