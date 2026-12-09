"""Run a Java solution against an exercise's tests.

The learner's file is compiled together with a generated test class. Both are
put in the package `antivibe` (the package line is added at the start of the
learner's first line, so line numbers do not move); that lets the tests call
the exercise's static methods by their plain names through a static import.

All tests run in one JVM, each in its own thread. A test that does not finish
in time is reported as a timeout and the JVM is stopped; the runner then starts
a new JVM at the next test. A test that kills the JVM (System.exit) is reported
the same way.

Tests are the usual Antivibe tests. `args` tests call the method described by
spec["signature"] (Java name: camelCase); snippet tests hold Java code: `setup`
statements and a `check` expression. `raises` names an exception class, e.g.
"IllegalArgumentException" (Python names like ValueError are translated).
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import time

import typespec
from judge import MAX_PRINTED, display, emit, judge

COMPILE_TIMEOUT = 60
CASE_TIMEOUT_MS = 3000
TOTAL_BUDGET = 40

PYTHON_EXCEPTIONS = {
    "ValueError": "IllegalArgumentException",
    "IndexError": "IndexOutOfBoundsException",
    "KeyError": "NoSuchElementException",
}

PRIMITIVES = {"int": "int", "long": "long", "float": "double", "bool": "boolean", "str": "String", "char": "char"}
BOXED = {"int": "Integer", "long": "Long", "float": "Double", "bool": "Boolean", "str": "String", "char": "Character"}

SUPPORT = r'''
final class AntivibeJson {
    private AntivibeJson() {}

    static String quote(String s) {
        StringBuilder out = new StringBuilder("\"");
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            switch (c) {
                case '"': out.append("\\\""); break;
                case '\\': out.append("\\\\"); break;
                case '\n': out.append("\\n"); break;
                case '\r': out.append("\\r"); break;
                case '\t': out.append("\\t"); break;
                default:
                    if (c < 0x20) out.append(String.format("\\u%04x", (int) c));
                    else out.append(c);
            }
        }
        return out.append('"').toString();
    }

    @SuppressWarnings({"unchecked", "rawtypes"})
    static String write(Object value) {
        if (value == null) return "null";
        if (value instanceof String) return quote((String) value);
        if (value instanceof Character) return quote(String.valueOf(value));
        if (value instanceof Boolean) return value.toString();
        if (value instanceof Double || value instanceof Float) {
            double d = ((Number) value).doubleValue();
            if (Double.isNaN(d) || Double.isInfinite(d)) return "null";
            return Double.toString(d);
        }
        if (value instanceof Number) return value.toString();
        if (value.getClass().isArray()) {
            StringBuilder out = new StringBuilder("[");
            int n = java.lang.reflect.Array.getLength(value);
            for (int i = 0; i < n; i++) {
                if (i > 0) out.append(',');
                out.append(write(java.lang.reflect.Array.get(value, i)));
            }
            return out.append(']').toString();
        }
        if (value instanceof java.util.Set) {
            java.util.List items = new java.util.ArrayList((java.util.Set) value);
            try { java.util.Collections.sort(items); } catch (RuntimeException notComparable) { }
            return write(items);
        }
        if (value instanceof Iterable) {
            StringBuilder out = new StringBuilder("[");
            boolean first = true;
            for (Object item : (Iterable) value) {
                if (!first) out.append(',');
                out.append(write(item));
                first = false;
            }
            return out.append(']').toString();
        }
        if (value instanceof java.util.Map) {
            StringBuilder out = new StringBuilder("{");
            boolean first = true;
            for (Object entry : ((java.util.Map) value).entrySet()) {
                java.util.Map.Entry e = (java.util.Map.Entry) entry;
                if (!first) out.append(',');
                out.append(quote(String.valueOf(e.getKey()))).append(':').append(write(e.getValue()));
                first = false;
            }
            return out.append('}').toString();
        }
        return quote(String.valueOf(value));
    }
}
'''

DRIVER = r'''package antivibe;
%(imports)s
import java.util.*;

public final class AntivibeTests {
    static final Object RETURNED = new Object();

    static final class Raised extends RuntimeException {
        Raised(String name) { super(name); }
    }

    static boolean isA(Throwable t, String name) {
        for (Class<?> c = t.getClass(); c != null; c = c.getSuperclass()) {
            if (c.getSimpleName().equals(name)) return true;
        }
        return false;
    }

    static Object run(int index) throws Throwable {
        switch (index) {
%(cases)s
            default: throw new IllegalStateException("no test " + index);
        }
    }

    static int learnerLine(Throwable t) {
        for (StackTraceElement frame : t.getStackTrace()) {
            if (SOLUTION_FILE.equals(frame.getFileName())) return frame.getLineNumber();
        }
        return -1;
    }

    static final String SOLUTION_FILE = %(solution_file)s;

    public static void main(String[] args) throws Exception {
        int first = Integer.parseInt(args[0]);
        java.io.PrintStream results = new java.io.PrintStream(
            new java.io.FileOutputStream(args[1], true), true, "UTF-8");
        long deadline = System.currentTimeMillis() + Long.parseLong(args[2]);
        java.io.PrintStream realOut = System.out;
        java.io.PrintStream realErr = System.err;
        System.setIn(new java.io.ByteArrayInputStream(new byte[0]));

        for (int i = first; i < %(count)d; i++) {
            if (System.currentTimeMillis() > deadline) break;
            final int index = i;
            final java.io.ByteArrayOutputStream printed = new java.io.ByteArrayOutputStream();
            java.io.PrintStream capture = new java.io.PrintStream(printed, true, "UTF-8");
            System.setOut(capture);
            System.setErr(capture);
            final String[] outcome = new String[1];
            Thread worker = new Thread(null, () -> {
                try {
                    Object got = run(index);
                    outcome[0] = got == RETURNED ? "\"returned\":true" : "\"got\":" + AntivibeJson.write(got);
                } catch (Raised r) {
                    outcome[0] = "\"raised\":" + AntivibeJson.quote(r.getMessage());
                } catch (StackOverflowError e) {
                    outcome[0] = "\"crash\":\"stack overflow\"";
                } catch (Throwable e) {
                    String what = e.getMessage() == null ? "" : e.getMessage();
                    outcome[0] = "\"exception\":" + AntivibeJson.quote(e.getClass().getSimpleName())
                        + ",\"what\":" + AntivibeJson.quote(what) + ",\"line\":" + learnerLine(e);
                }
            }, "antivibe-test", 16L * 1024 * 1024);
            worker.setDaemon(true);
            worker.start();
            worker.join(%(case_timeout)d);
            System.setOut(realOut);
            System.setErr(realErr);
            String output = new String(printed.toByteArray(), "UTF-8");
            if (output.length() > 4000) output = output.substring(0, 4000);
            String body = worker.isAlive() || outcome[0] == null ? "\"timeout\":true" : outcome[0];
            results.println("{\"index\":" + index + "," + body + ",\"printed\":" + AntivibeJson.quote(output) + "}");
            if (worker.isAlive()) {
                results.flush();
                Runtime.getRuntime().halt(0);
            }
        }
        results.flush();
        Runtime.getRuntime().halt(0);
    }
}
'''


# ---------------------------------------------------------------------------
# Turning test data into Java
# ---------------------------------------------------------------------------

def java_type(t, boxed=False):
    name, args = t
    if name in PRIMITIVES:
        return BOXED[name] if boxed else PRIMITIVES[name]
    if name == "array":
        return f"{java_type(args[0])}[]"
    if name == "list":
        return f"List<{java_type(args[0], True)}>"
    if name == "set":
        return f"Set<{java_type(args[0], True)}>"
    if name == "dict":
        return f"Map<{java_type(args[0], True)}, {java_type(args[1], True)}>"
    raise ValueError(f"unknown type {name}")


def char_literal(ch):
    escapes = {"'": "\\'", "\\": "\\\\", "\n": "\\n", "\t": "\\t"}
    return "'" + escapes.get(ch, ch) + "'"


def literal(value, t):
    """A Java expression for value, of the type t."""
    name, args = t
    if name == "int":
        return str(int(value))
    if name == "long":
        return f"{int(value)}L"
    if name == "float":
        return repr(float(value))
    if name == "bool":
        return "true" if value else "false"
    if name == "str":
        return json.dumps(value)
    if name == "char":
        return char_literal(value)
    if name == "array":
        return f"new {java_type(t)}{{" + ", ".join(literal(item, args[0]) for item in value) + "}"
    if name in ("list", "set"):
        element = java_type(args[0], True)
        kind = "ArrayList" if name == "list" else "LinkedHashSet"
        if not value:
            return f"new {kind}<{element}>()"
        items = ", ".join(literal(item, args[0]) for item in value)
        return f"new {kind}<{element}>(Arrays.<{element}>asList({items}))"
    if name == "dict":
        key_type, value_type = args
        # Map.put does not chain, so the map is filled inside a small lambda
        puts = "".join(f" m.put({literal(int(k) if key_type[0] in ('int', 'long') else k, key_type)}, "
                       f"{literal(v, value_type)});" for k, v in value.items())
        map_type = java_type(t)
        return (f"((java.util.function.Supplier<{map_type}>) () -> {{ {map_type} m = "
                f"new LinkedHashMap<>();{puts} return m; }}).get()")
    raise ValueError(f"unknown type {name}")


def display_arg(value, t):
    return f"'{value}'" if t[0] == "char" else display(value, "java")


def exception_name(raises):
    return PYTHON_EXCEPTIONS.get(raises, raises)


def is_statement(code):
    """Can `code;` stand alone? Method calls and `new` can; `a[5]` or `x + 1` cannot."""
    code = code.strip()
    return code.endswith(")") or code.startswith("new ")


def case_code(index, test, signature):
    """The body of `case index:` in AntivibeTests.run."""
    if "args" in test:
        params = [typespec.parse(p[1]) for p in signature["params"]]
        lines = [f"{java_type(params[i])} arg{i} = {literal(value, params[i])};" for i, value in enumerate(test["args"])]
        call = f"{typespec.camel_case(signature['name'])}({', '.join(f'arg{i}' for i in range(len(test['args'])))})"
    else:
        lines = [test["setup"]] if test.get("setup") else []
        call = test["check"]

    if test.get("raises"):
        name = exception_name(test["raises"])
        statement = f"{call};" if is_statement(call) else f"Object unused = {call};"
        lines += [
            "try {",
            f"    {statement}",
            "} catch (Throwable e) {",
            f'    if (isA(e, "{name}")) throw new Raised(e.getClass().getSimpleName());',
            "    throw e;",
            "}",
            "return RETURNED;",
        ]
    else:
        lines += [f"return {call};"]
    body = "\n".join("                " + line for part in lines for line in part.split("\n"))
    return f"            case {index}: {{\n{body}\n            }}"


def display_call(test, signature):
    if "args" in test:
        params = [typespec.parse(p[1]) for p in signature["params"]]
        args = ", ".join(display_arg(v, params[i]) for i, v in enumerate(test["args"]))
        return f"{typespec.camel_case(signature['name'])}({args})"
    return "\n".join(filter(None, [test.get("setup"), test["check"]]))


TOP_LEVEL_CLASS = re.compile(r"^(?:public\s+|final\s+|abstract\s+)*(?:class|interface|enum|record)\s+(\w+)", re.M)
PUBLIC_CLASS = re.compile(r"^public\s+(?:final\s+|abstract\s+)*(?:class|interface|enum|record)\s+(\w+)", re.M)


def driver_source(spec, source, solution_file):
    # Static methods of every top-level class can be called by their plain names
    classes = TOP_LEVEL_CLASS.findall(source)
    imports = "\n".join(f"import static antivibe.{name}.*;" for name in dict.fromkeys(classes))
    cases = "\n".join(case_code(i, test, spec.get("signature")) for i, test in enumerate(spec["tests"]))
    return DRIVER % {
        "imports": imports, "cases": cases, "count": len(spec["tests"]),
        "case_timeout": CASE_TIMEOUT_MS, "solution_file": json.dumps(solution_file),
    } + SUPPORT


# ---------------------------------------------------------------------------
# Compiling and running
# ---------------------------------------------------------------------------

ERROR_LINE = re.compile(r"^(.*?\.java):(\d+): error: (.*)$")


def compile_error(output, solution_file):
    """(message, line in the learner's file or None) for the first compiler error.

    An error in the learner's own file wins over one in the generated tests.
    """
    errors = []
    lines = output.splitlines()
    for i, raw in enumerate(lines):
        match = ERROR_LINE.match(raw.strip())
        if match:
            path, line, message = match.groups()
            # "cannot find symbol" says which symbol two lines further down
            detail = next((lines[j].strip() for j in range(i + 1, min(i + 4, len(lines)))
                           if lines[j].strip().startswith("symbol:")), "")
            if detail:
                message += " - " + detail.replace("symbol:", "").strip()
            errors.append((os.path.basename(path) == solution_file, int(line), message))
    for in_solution, line, message in errors:
        if in_solution:
            return f"Your code does not compile: {message}", line
    if errors:
        return (
            "The tests could not call your code - check that the class and method names, parameter types "
            f"and return types match the starter code. The compiler said: {errors[0][2]}"
        ), None
    tail = output.strip().splitlines()[-5:]
    return "Your code does not compile:\n" + "\n".join(tail), None


def tool(name, java_home):
    """javac or java, from java_home (or JAVA_HOME) when given, else from the PATH."""
    exe = name + (".exe" if os.name == "nt" else "")
    for home in (java_home, os.environ.get("JAVA_HOME")):
        if home and os.path.isfile(os.path.join(home, "bin", exe)):
            return os.path.join(home, "bin", exe)
    return shutil.which(name) or name


def outcome_of(data):
    """The judge's view of one line from the test class."""
    if data.get("timeout"):
        return {"timeout": True}
    if "got" in data:
        return {"got": data["got"]}
    if "raised" in data:
        return {"raised": data["raised"]}
    if data.get("returned"):
        return {"got": None, "returned": True}
    if data.get("crash") == "stack overflow":
        return {"error": "crashed: stack overflow - is a recursion missing its base case?"}
    what = f": {data['what']}" if data.get("what") else ""
    line = data.get("line") if data.get("line", -1) > 0 else None
    return {"error": f"threw {data['exception']}{what}", "line": line}


def run(spec, solution_path):
    started = time.monotonic()
    signature = spec.get("signature")
    compare = spec.get("compare", "exact")
    tests = spec["tests"]
    javac, java = tool("javac", spec.get("javaHome")), tool("java", spec.get("javaHome"))

    with open(solution_path, encoding="utf-8") as f:
        source = f.read()
    public = PUBLIC_CLASS.search(source)
    solution_file = f"{public.group(1)}.java" if public else "Solution.java"

    with tempfile.TemporaryDirectory(prefix="antivibe-java-") as workdir:
        source_dir = os.path.join(workdir, "antivibe")
        os.makedirs(source_dir)
        with open(os.path.join(source_dir, solution_file), "w", encoding="utf-8") as copy:
            copy.write("package antivibe; " + source)
        with open(os.path.join(source_dir, "AntivibeTests.java"), "w", encoding="utf-8") as driver:
            driver.write(driver_source(spec, source, solution_file))

        classes = os.path.join(workdir, "classes")
        try:
            completed = subprocess.run(
                [javac, "-encoding", "UTF-8", "-nowarn", "-Xmaxerrs", "5", "-d", classes,
                 os.path.join("antivibe", solution_file), os.path.join("antivibe", "AntivibeTests.java")],
                cwd=workdir, capture_output=True, timeout=COMPILE_TIMEOUT,
            )
        except FileNotFoundError:
            emit({"type": "load_error", "line": None, "message":
                  'Could not start the Java compiler "javac". Install a JDK (17 or newer) '
                  '(or set "antivibe.javaHome" to the folder it is installed in).'})
            return
        except subprocess.TimeoutExpired:
            emit({"type": "load_error", "line": None, "message": "Compiling took too long."})
            return
        if completed.returncode != 0:
            output = (completed.stderr + completed.stdout).decode("utf-8", "replace")
            message, line = compile_error(output, solution_file)
            emit({"type": "load_error", "message": message, "line": line})
            return

        results_path = os.path.join(workdir, "results.jsonl")
        reported = {}
        next_index = 0
        while next_index < len(tests):
            remaining = TOTAL_BUDGET - (time.monotonic() - started)
            if remaining <= 0:
                break
            try:
                subprocess.run(
                    [java, "-Xshare:auto", "-XX:TieredStopAtLevel=1", "-XX:+UseSerialGC",
                     "-Dfile.encoding=UTF-8", "-cp", classes, "antivibe.AntivibeTests",
                     str(next_index), results_path, str(int(remaining * 1000))],
                    cwd=workdir, stdin=subprocess.DEVNULL, capture_output=True, timeout=remaining + 10,
                )
            except subprocess.TimeoutExpired:
                pass
            if os.path.exists(results_path):
                with open(results_path, encoding="utf-8") as f:
                    for line in f:
                        if line.strip():
                            data = json.loads(line)
                            reported[data["index"]] = data
            if next_index in reported:
                next_index = max(i for i in reported) + 1
            else:
                # The JVM ended without reporting this test: System.exit, or it could not start
                reported[next_index] = {"index": next_index, "exited": True, "printed": ""}
                next_index += 1

        for index, test in enumerate(tests):
            if index not in reported:
                break  # the rest show as "not run"
            data = reported[index]
            raises = test.get("raises") and exception_name(test["raises"])
            emit({
                "type": "start", "index": index,
                "call": display_call(test, signature),
                "expected": f"raises {raises}" if raises else display(test["expected"], "java"),
            })
            if data.get("exited"):
                outcome = {"error": "the program stopped during this test (did your code call System.exit?)"}
            else:
                outcome = outcome_of(data)
            result = judge({**test, "raises": raises}, outcome, compare, "java")
            if outcome.get("returned"):
                result["got"] = "returned normally"
            if result["status"] == "timeout":
                result["note"] = "This test did not finish within 3 seconds. Look for a loop that never ends."
            emit({"type": "case", "index": index, **result, "printed": data.get("printed", "")[:MAX_PRINTED]})

    emit({"type": "review", "notes": []})
    emit({"type": "done"})
