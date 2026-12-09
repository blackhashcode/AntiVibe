"""What changes between programming languages: starter code and how values are written.

Exercises in compiled languages describe their function with a signature
instead of Python's {"name", "params"}:

    {"name": "two_sum",
     "params": [["nums", "array[int]"], ["target", "int"]],   # optional 3rd item: a default value
     "returns": "array[int]"}

Types:  int  long  float  bool  str  char  array[T]  list[T]  dict[K,V]  set[T]
(array is a fixed-size input, list a growable result - the same in C++, different in Java)
"""
import json

LANGUAGES = {
    "python": {"name": "Python", "extension": ".py", "comment": "#"},
    "cpp": {"name": "C++", "extension": ".cpp", "comment": "//"},
    "java": {"name": "Java", "extension": ".java", "comment": "//"},
}

CPP_HEADER = """#include <algorithm>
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
"""

# Names Python tests use for errors, as the other languages spell them
EXCEPTIONS = {
    "cpp": {"ValueError": "invalid_argument", "IndexError": "out_of_range", "KeyError": "out_of_range"},
    "java": {"ValueError": "IllegalArgumentException", "IndexError": "IndexOutOfBoundsException",
             "KeyError": "NoSuchElementException"},
}


def parse_type(text):
    """'dict[char,list[str]]' -> ('dict', [('char', []), ('list', [('str', [])])])"""
    text = text.replace(" ", "")
    if "[" not in text:
        return (text, [])
    name, inner = text[:text.index("[")], text[text.index("[") + 1:-1]
    parts, depth, current = [], 0, ""
    for ch in inner:
        if ch == "," and depth == 0:
            parts.append(current)
            current = ""
            continue
        depth += ch == "["
        depth -= ch == "]"
        current += ch
    parts.append(current)
    return (name, [parse_type(part) for part in parts])


# ---------------------------------------------------------------------------
# C++
# ---------------------------------------------------------------------------

CPP_SCALARS = {"int": "int", "long": "long long", "float": "double", "bool": "bool", "str": "string", "char": "char"}


def cpp_type(t):
    name, args = t
    if name in CPP_SCALARS:
        return CPP_SCALARS[name]
    if name in ("array", "list"):
        return f"vector<{cpp_type(args[0])}>"
    if name == "set":
        return f"set<{cpp_type(args[0])}>"
    if name == "dict":
        return f"map<{cpp_type(args[0])}, {cpp_type(args[1])}>"
    raise ValueError(f"unknown type {name}")


def cpp_value(value, t):
    name, args = t
    if name == "bool":
        return "true" if value else "false"
    if name == "str":
        return json.dumps(value)
    if name == "char":
        return "'" + value + "'"
    if name == "float":
        return repr(float(value))
    return str(value)


def cpp_param(param):
    name, type_text, *default = param
    t = parse_type(type_text)
    written = cpp_type(t)
    # Text and containers are passed by const reference: no copy, and no changing the caller's value
    text = f"const {written}& {name}" if t[0] not in CPP_SCALARS or t[0] == "str" else f"{written} {name}"
    return text + (f" = {cpp_value(default[0], t)}" if default else "")


def cpp_default_return(t):
    name = t[0]
    return {"int": "0", "long": "0", "float": "0.0", "bool": "false", "str": '""', "char": "' '"}.get(name, "{}")


def cpp_starter(signature):
    returns = parse_type(signature["returns"])
    params = ", ".join(cpp_param(p) for p in signature["params"])
    return (
        f"{CPP_HEADER}\n"
        f"{cpp_type(returns)} {signature['name']}({params}) {{\n"
        f"    // your code here\n"
        f"    return {cpp_default_return(returns)};\n"
        f"}}\n"
    )


# ---------------------------------------------------------------------------
# Java
# ---------------------------------------------------------------------------

JAVA_HEADER = "import java.util.*;\n"

JAVA_PRIMITIVES = {"int": "int", "long": "long", "float": "double", "bool": "boolean", "str": "String", "char": "char"}
JAVA_BOXED = {"int": "Integer", "long": "Long", "float": "Double", "bool": "Boolean", "str": "String", "char": "Character"}


def java_type(t, boxed=False):
    name, args = t
    if name in JAVA_PRIMITIVES:
        return JAVA_BOXED[name] if boxed else JAVA_PRIMITIVES[name]
    if name == "array":
        return f"{java_type(args[0])}[]"
    if name == "list":
        return f"List<{java_type(args[0], True)}>"
    if name == "set":
        return f"Set<{java_type(args[0], True)}>"
    if name == "dict":
        return f"Map<{java_type(args[0], True)}, {java_type(args[1], True)}>"
    raise ValueError(f"unknown type {name}")


def java_class(problem_id):
    """The class a Java exercise lives in: rectangle-area -> RectangleArea."""
    return "".join(word[:1].upper() + word[1:] for word in problem_id.split("-"))


def java_default_return(t):
    name, args = t
    simple = {"int": "0", "long": "0", "float": "0.0", "bool": "false", "str": '""', "char": "' '"}
    if name in simple:
        return simple[name]
    if name == "array":
        inner = java_type(args[0])
        # new int[0], new int[0][] for an array of arrays
        return f"new {inner.split('[')[0]}[0]{inner[len(inner.split('[')[0]):]}"
    return {"list": "new ArrayList<>()", "set": "new HashSet<>()", "dict": "new HashMap<>()"}[name]


def java_method(signature, body="        // your code here\n"):
    returns = parse_type(signature["returns"])
    params = ", ".join(f"{java_type(parse_type(p[1]))} {p[0]}" for p in signature["params"])
    return (
        f"    public static {java_type(returns)} {function_name(signature['name'], 'java')}({params}) {{\n"
        f"{body}"
        f"        return {java_default_return(returns)};\n"
        f"    }}\n"
    )


def java_starter(signature, class_name):
    return f"{JAVA_HEADER}\nclass {class_name} {{\n{java_method(signature)}}}\n"


# ---------------------------------------------------------------------------
# Writing values and calls the way each language reads
# ---------------------------------------------------------------------------

def display_value(value, language, t=None):
    """repr in Python; JSON-like elsewhere ("text", true, [1, 2]), with 'c' for single characters."""
    if language == "python":
        return repr(value)
    if t is not None and t[0] == "char":
        return f"'{value}'"
    if language == "java" and t is not None and t[0] == "long":
        return f"{value}L"
    return json.dumps(value, ensure_ascii=False)


def function_name(name, language):
    if language == "java":
        first, *rest = name.split("_")
        return first + "".join(word[:1].upper() + word[1:] for word in rest)
    return name


def exception_name(raises, language):
    return EXCEPTIONS.get(language, {}).get(raises, raises)
