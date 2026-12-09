"""Java track 2: Object-Oriented Programming in Java."""
from languages import JAVA_HEADER
from porting import port_java as port


def starter(body):
    return JAVA_HEADER + "\n" + body.strip("\n") + "\n"


TRACK = {
    "id": "java-oop",
    "title": "Object-Oriented Java",
    "description": "Classes, encapsulation, equals and toString, inheritance and polymorphism, and your own data structures.",
    "milestones": [
        # ------------------------------------------------------------------
        {
            "id": "java-classes",
            "title": "Classes & Objects",
            "summary": "Define a class with private fields and public methods, and create objects from it with new.",
            "lesson": [
                {
                    "heading": "A class in Java",
                    "text": "A class bundles data (fields) with the methods that work on it. Members marked `public` can be used by anyone; members marked `private` only by the class's own methods. The usual design keeps the fields private and offers public methods - so the class decides what is allowed to happen to its data. These methods have no `static`: they belong to one object and work on that object's fields.",
                    "code": "class Counter {\n    private int count = 0;     // every Counter starts at 0\n\n    public void increment() {\n        count++;\n    }\n\n    public int count() {\n        return count;\n    }\n}",
                },
                {
                    "heading": "Creating and using objects",
                    "text": "`new Counter()` creates an object; `c.increment()` calls a method on it. Each object has its own copy of the fields. Inside a method the fields are simply in scope, and `this` refers to the current object when you need it.",
                    "code": "Counter a = new Counter();\nCounter b = new Counter();\na.increment();\na.count();     // 1\nb.count();     // 0",
                },
                {
                    "heading": "Constructors",
                    "text": "A constructor has the class's name and no return type, and runs when an object is created with `new`. When a parameter has the same name as a field, the parameter wins inside the constructor - write `this.width` to mean the field.",
                    "code": "class Rectangle {\n    private double width;\n    private double height;\n\n    public Rectangle(double width, double height) {\n        this.width = width;\n        this.height = height;\n    }\n\n    public double area() {\n        return width * height;\n    }\n}\n\nRectangle r = new Rectangle(3, 4);\nr.area();      // 12.0",
                },
                {
                    "heading": "Variables hold references",
                    "text": "A variable of a class type holds a reference to an object, not the object itself - like Python, unlike C++. `Counter b = a;` makes b another name for the same Counter. A variable that refers to no object holds `null`, and calling a method on null throws a `NullPointerException`.",
                    "code": "Counter a = new Counter();\nCounter b = a;          // the same object\nb.increment();\na.count();              // 1",
                },
                {
                    "heading": "Fields can be collections",
                    "text": "A field can be a list or a map. Create it where the field is declared (or in the constructor), so every object gets its own. This is how most data structures are built.",
                    "code": "class Shelf {\n    private List<String> books = new ArrayList<>();\n\n    public void add(String title) {\n        books.add(title);\n    }\n\n    public int count() {\n        return books.size();\n    }\n}",
                },
            ],
            "quiz": [
                {
                    "question": "What are `a.count()` and `b.count()`?",
                    "code": "Counter a = new Counter();\nCounter b = a;\na.increment();",
                    "answer": "`1` and `1`. `Counter b = a;` does not copy - a and b refer to the same object. `new Counter()` would make a second one.",
                },
                {
                    "question": "What does `t.get()` return?",
                    "code": "class Box {\n    private int value = 0;\n\n    public void set(int value) {\n        value = value;\n    }\n\n    public int get() {\n        return value;\n    }\n}\n\nBox t = new Box();\nt.set(5);",
                    "answer": "`0`. Inside set, `value` means the parameter, so `value = value;` copies the parameter onto itself. It should be `this.value = value;`.",
                },
                {
                    "question": "What happens on the last line?",
                    "code": "Counter c = null;\nc.increment();",
                    "answer": "A `NullPointerException`: c refers to no object, so there is nothing to call increment on.",
                },
            ],
            "problems": [
                port(
                    "counter-class",
                    description="Write a class Counter. A new counter's count() is 0. increment() raises the count by one and reset() sets it back to 0.",
                    starter=starter("""
class Counter {
    // add a field for the count

    public void increment() {
    }

    public void reset() {
    }

    public int count() {
        return 0;
    }
}
"""),
                    tests=[
                        {"setup": "Counter c = new Counter();\nc.increment();\nc.increment();", "check": "c.count()", "expected": 2},
                        {"setup": "Counter c = new Counter();\nfor (int i = 0; i < 5; i++) c.increment();", "check": "c.count()", "expected": 5},
                        {"edge": "brand-new object", "check": "new Counter().count()", "expected": 0},
                        {"setup": "Counter c = new Counter();\nc.increment();\nc.reset();", "check": "c.count()", "expected": 0},
                        {"edge": "two separate objects", "setup": "Counter a = new Counter();\nCounter b = new Counter();\na.increment();", "check": "new int[]{a.count(), b.count()}", "expected": [1, 0]},
                    ],
                    hints=[
                        "A counter remembers one number between calls. Where can an object keep a value that all its methods can reach?",
                        "Add a private field, give it a starting value, and change it in the methods.",
                        "private int count = 0; starts every Counter at 0. increment does count++, reset sets it to 0, count() returns it.",
                        "Structure: private int count = 0; increment: count++; reset: count = 0; count(): return count;",
                    ],
                    questions=[
                        "Why do two Counter objects not share their count?",
                        "Why is the field private, and what could go wrong if it were public?",
                    ],
                ),
                {
                    "id": "thermostat",
                    "title": "Debug: Thermostat",
                    "difficulty": "easy",
                    "description": "A Thermostat starts at a target of 20 degrees, setTarget(t) changes the target, and target() returns it. Neither part works. Both bugs are a name hiding the field.",
                    "starter": starter("""
class Thermostat {
    private int target;

    public Thermostat() {
        int target = 20;
    }

    public void setTarget(int target) {
        target = target;
    }

    public int target() {
        return target;
    }
}
"""),
                    "compare": "exact",
                    "tests": [
                        {"edge": "brand-new object", "check": "new Thermostat().target()", "expected": 20},
                        {"setup": "Thermostat t = new Thermostat();\nt.setTarget(25);", "check": "t.target()", "expected": 25},
                        {"setup": "Thermostat t = new Thermostat();\nt.setTarget(25);\nt.setTarget(18);", "check": "t.target()", "expected": 18},
                        {"edge": "two separate objects", "setup": "Thermostat a = new Thermostat();\nThermostat b = new Thermostat();\na.setTarget(30);", "check": "new int[]{a.target(), b.target()}", "expected": [30, 20]},
                        {"setup": "Thermostat t = new Thermostat();\nt.setTarget(5);", "check": "t.target()", "expected": 5},
                    ],
                    "hints": [
                        "A new thermostat reports 0, not 20, and setTarget changes nothing. Look for a name that is declared twice.",
                        "In the constructor, `int target = 20;` declares a brand-new local variable. In setTarget, the parameter is called target, the same as the field.",
                        "Inside setTarget, `target` means the parameter, so `target = target;` copies the parameter onto itself. `this.target` means the field. In the constructor, drop the int so it assigns the field.",
                        "Structure: constructor body: target = 20; (or this.target = 20;). setTarget: this.target = target;",
                    ],
                    "questions": [
                        "Why does the compiler accept `int target = 20;` inside the constructor?",
                        "Why does a new int field start at 0 without being set?",
                    ],
                },
                port(
                    "rectangle-class",
                    description="Write a class Rectangle created with a width and a height. width() and height() return them, area() returns width times height, perimeter() returns the distance around the edge, isSquare() returns true when width and height are equal, and setWidth(w) changes the width.",
                    starter=starter("""
class Rectangle {
    // the width and height

    public Rectangle(double width, double height) {
    }

    public double width() { return 0; }
    public double height() { return 0; }
    public double area() { return 0; }
    public double perimeter() { return 0; }
    public boolean isSquare() { return false; }

    public void setWidth(double width) {
    }
}
"""),
                    tests=[
                        {"check": "new Rectangle(3, 4).area()", "expected": 12},
                        {"check": "new Rectangle(3, 4).perimeter()", "expected": 14},
                        {"check": "new Rectangle(3, 4).isSquare()", "expected": False},
                        {"edge": "square", "check": "new Rectangle(5, 5).isSquare()", "expected": True},
                        {"setup": "Rectangle r = new Rectangle(3, 4);", "check": "new double[]{r.width(), r.height()}", "expected": [3, 4]},
                        {"edge": "changed after creation", "setup": "Rectangle r = new Rectangle(3, 4);\nr.setWidth(10);", "check": "r.area()", "expected": 40},
                        {"edge": "zero size", "check": "new Rectangle(0, 5).area()", "expected": 0},
                    ],
                    hints=[
                        "The object has to remember the two numbers it was created with.",
                        "Add two private fields and set them in the constructor.",
                        "Compute area and perimeter from the fields when they are called, so setWidth is reflected automatically. The parameters have the same names as the fields, so write this.width = width.",
                        "Structure: fields width and height; constructor: this.width = width; this.height = height; area returns width * height; perimeter 2 * (width + height); isSquare width == height; setWidth: this.width = width;",
                    ],
                    questions=[
                        "Why would storing the area in the constructor fail the setWidth test?",
                        "What does this.width mean, and when do you need the this?",
                    ],
                ),
                port(
                    "playlist",
                    description="Write a class Playlist. A new playlist is empty. add(song) adds a title to the end, songs() returns the titles in order, count() returns how many there are, has(song) returns true if the title is in it, and remove(song) removes the first copy of that title - throwing an IllegalArgumentException if it is not there.",
                    starter=starter("""
class Playlist {
    // store the songs here

    public void add(String song) {
    }

    public List<String> songs() {
        return new ArrayList<>();
    }

    public int count() {
        return 0;
    }

    public boolean has(String song) {
        return false;
    }

    public void remove(String song) {
        // throw an IllegalArgumentException if the song is not in the playlist
    }
}
"""),
                    tests=[
                        {"setup": "Playlist p = new Playlist();\np.add(\"Intro\");\np.add(\"Hello\");", "check": "p.songs()", "expected": ["Intro", "Hello"]},
                        {"setup": "Playlist p = new Playlist();\np.add(\"Intro\");\np.add(\"Hello\");", "check": "p.count()", "expected": 2},
                        {"edge": "brand-new object", "check": "new Playlist().count()", "expected": 0},
                        {"setup": "Playlist p = new Playlist();\np.add(\"A\");", "check": "new boolean[]{p.has(\"A\"), p.has(\"B\")}", "expected": [True, False]},
                        {"edge": "duplicate titles", "setup": "Playlist p = new Playlist();\np.add(\"A\");\np.add(\"B\");\np.add(\"A\");\np.remove(\"A\");", "check": "p.songs()", "expected": ["B", "A"]},
                        {"setup": "Playlist p = new Playlist();", "check": "p.remove(\"X\")", "raises": "IllegalArgumentException"},
                        {"edge": "two separate objects", "setup": "Playlist a = new Playlist();\nPlaylist b = new Playlist();\na.add(\"A\");", "check": "b.songs()", "expected": []},
                    ],
                    hints=[
                        "The playlist remembers a sequence of titles. Which collection keeps things in order?",
                        "Keep a private List<String> field, created with new ArrayList<>(). Every method is a short use of that list.",
                        "add appends; size() counts; contains(song) checks; remove(song) with a String removes the first equal item and returns false if there was none.",
                        "Structure: private List<String> songs = new ArrayList<>(); add: songs.add(song); songs(): return new ArrayList<>(songs); count: songs.size(); has: songs.contains(song); remove: if (!songs.remove(song)) throw new IllegalArgumentException(...);",
                    ],
                    questions=[
                        "If songs() returned the field itself, what could the caller do to your playlist?",
                        "Why does contains find titles even though Strings must be compared with equals?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-encapsulation",
            "title": "Encapsulation, equals & toString",
            "summary": "Keep objects valid, teach them to compare and describe themselves, and return new objects.",
            "lesson": [
                {
                    "heading": "Objects guard their own data",
                    "text": "Because the fields are private, the only way to change them is through the methods - so the methods can check every change. Validate first, change second: if a method throws halfway through, the object should be exactly as it was.",
                    "code": "class Thermostat {\n    private int target = 20;\n\n    public void setTarget(int degrees) {\n        if (degrees < 5 || degrees > 30) {\n            throw new IllegalArgumentException(\"target must be between 5 and 30\");\n        }\n        target = degrees;\n    }\n}",
                },
                {
                    "heading": "toString",
                    "text": "Every class inherits a `toString()` method, which Java calls whenever an object is printed or joined to a String. The inherited one prints something like `Point@1b6d3586`. Override it to describe your object. `@Override` asks the compiler to check that you really are replacing an inherited method.",
                    "code": "@Override\npublic String toString() {\n    return \"Money(\" + cents + \")\";\n}",
                },
                {
                    "heading": "equals and hashCode",
                    "text": "`==` between two objects asks whether they are the same object. To make two objects with the same contents count as equal, override `equals(Object other)`: check that other is the same kind of object, then compare the fields. Whenever you override equals, also override `hashCode()`, so that equal objects work as keys in a HashMap or HashSet - `Objects.hash(...)` of the same fields does it.",
                    "code": "@Override\npublic boolean equals(Object other) {\n    if (!(other instanceof Money)) return false;\n    Money m = (Money) other;\n    return cents == m.cents;\n}\n\n@Override\npublic int hashCode() {\n    return Objects.hash(cents);\n}",
                },
                {
                    "heading": "Returning new objects",
                    "text": "A method can build and return a new object of its own class, leaving the original untouched - the way String's methods do. An object that never changes after it is created is called immutable, and immutable objects are easy to reason about.",
                    "code": "public Money doubled() {\n    return new Money(cents * 2);\n}",
                },
                {
                    "heading": "Maps as fields",
                    "text": "A map field works like any other: `getOrDefault` answers for keys that were never added, and a loop over `values()` adds everything up.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `a.balance()` at the end?",
                    "code": "class Account {\n    private int balance = 10;\n\n    public void withdraw(int amount) {\n        balance -= amount;\n        if (balance < 0) throw new IllegalArgumentException(\"not enough money\");\n    }\n\n    public int balance() { return balance; }\n}\n\nAccount a = new Account();\ntry { a.withdraw(50); } catch (IllegalArgumentException e) { }",
                    "answer": "`-40`. The balance was changed before the check. Check first, then change.",
                },
                {
                    "question": "Without an equals override in Point, what do these give?",
                    "code": "Point p = new Point(1, 2);\nPoint q = new Point(1, 2);\np == q\np.equals(q)\np.equals(p)",
                    "answer": "`false`, `false` and `true`. The inherited equals is the same test as ==: is it the very same object?",
                },
                {
                    "question": "What does this print?",
                    "code": "class Coin {\n    @Override\n    public String toString() {\n        return \"a coin\";\n    }\n}\n\nSystem.out.println(\"I found \" + new Coin());",
                    "answer": "`I found a coin`. Joining an object to a String calls its toString().",
                },
            ],
            "problems": [
                port(
                    "bank-account",
                    description="Write a class BankAccount created with an owner and a starting balance - or with just an owner, which starts the balance at 0. owner() and balance() return them. deposit(amount) adds to the balance and withdraw(amount) subtracts from it. Both throw an IllegalArgumentException if amount is not positive, and withdraw also throws one if amount is more than the balance. A failed call must leave the balance unchanged.",
                    starter=starter("""
class BankAccount {

    public BankAccount(String owner, double balance) {
    }

    // An account created with only an owner starts with a balance of 0
    public BankAccount(String owner) {
        this(owner, 0);
    }

    public String owner() { return ""; }
    public double balance() { return 0; }

    public void deposit(double amount) {
    }

    public void withdraw(double amount) {
    }
}
"""),
                    tests=[
                        {"setup": "BankAccount a = new BankAccount(\"Ann\", 100);\na.deposit(50);", "check": "a.balance()", "expected": 150},
                        {"setup": "BankAccount a = new BankAccount(\"Ann\", 100);", "check": "a.withdraw(500)", "raises": "IllegalArgumentException"},
                        {"edge": "default balance", "check": "new BankAccount(\"Ann\").balance()", "expected": 0},
                        {"check": "new BankAccount(\"Ann\", 100).owner()", "expected": "Ann"},
                        {"setup": "BankAccount a = new BankAccount(\"Ann\", 100);\na.withdraw(30);", "check": "a.balance()", "expected": 70},
                        {"edge": "withdraw everything", "setup": "BankAccount a = new BankAccount(\"Ann\", 100);\na.withdraw(100);", "check": "a.balance()", "expected": 0},
                        {"setup": "BankAccount a = new BankAccount(\"Ann\", 100);", "check": "a.deposit(-5)", "raises": "IllegalArgumentException"},
                        {"setup": "BankAccount a = new BankAccount(\"Ann\", 100);", "check": "a.withdraw(0)", "raises": "IllegalArgumentException"},
                        {"edge": "failed call leaves state unchanged", "setup": "BankAccount a = new BankAccount(\"Ann\", 100);\ntry {\n    a.withdraw(500);\n} catch (IllegalArgumentException e) {\n}", "check": "a.balance()", "expected": 100},
                    ],
                    hints=[
                        "The account remembers two things and has two actions, each with rules about which amounts are allowed.",
                        "Store owner and balance as private fields, set by the two-parameter constructor. The one-parameter constructor already passes 0 to it with this(owner, 0).",
                        "Throw before touching balance, so a rejected call changes nothing: throw new IllegalArgumentException(\"...\");",
                        "Structure: constructor: this.owner = owner; this.balance = balance; deposit: if (amount <= 0) throw ...; balance += amount; withdraw: if (amount <= 0 || amount > balance) throw ...; balance -= amount;",
                    ],
                    questions=[
                        "How does making balance private stop other code from setting it to -50?",
                        "What does this(owner, 0) do, and why is it better than repeating the constructor's code?",
                    ],
                ),
                port(
                    "point-class",
                    description="Write a class Point with x() and y(). toString() returns text like \"(1, 2)\". Two points are equal with equals() when their x and y match, and equal points have the same hashCode(). translate(dx, dy) returns a new Point moved by that amount and leaves the original unchanged.",
                    starter=starter("""
class Point {

    public Point(int x, int y) {
    }

    public int x() { return 0; }
    public int y() { return 0; }

    @Override
    public String toString() {
        return "";
    }

    @Override
    public boolean equals(Object other) {
        return false;
    }

    @Override
    public int hashCode() {
        return 0;
    }

    public Point translate(int dx, int dy) {
        return new Point(0, 0);
    }
}
"""),
                    tests=[
                        {"check": "new Point(1, 2).toString()", "expected": "(1, 2)"},
                        {"check": "new Point(1, 2).equals(new Point(1, 2))", "expected": True},
                        {"check": "new Point(1, 2).equals(new Point(2, 1))", "expected": False},
                        {"edge": "negative numbers", "check": "new Point(-1, 0).toString()", "expected": "(-1, 0)"},
                        {"check": "new Point(1, 2).translate(3, -1).toString()", "expected": "(4, 1)"},
                        {"edge": "original must not change", "setup": "Point p = new Point(1, 2);\nPoint q = p.translate(1, 1);", "check": "new int[]{p.x(), p.y(), q.x(), q.y()}", "expected": [1, 2, 2, 3]},
                        {"edge": "compared with something else", "check": "new Point(1, 2).equals(\"(1, 2)\")", "expected": False},
                        {"edge": "used in a HashSet", "setup": "Set<Point> points = new HashSet<>();\npoints.add(new Point(1, 2));\npoints.add(new Point(1, 2));\npoints.add(new Point(2, 1));", "check": "points.size()", "expected": 2},
                    ],
                    hints=[
                        "Three behaviours: turning a point into text, comparing two points, and making a moved copy.",
                        "Store x and y in fields. toString joins them into text; equals compares both coordinates with the other point's; translate creates a new Point.",
                        "equals receives an Object: first check other instanceof Point (false for anything else), then cast it with (Point) other to read its fields. Private means private to the class, so you may read the other point's fields. hashCode: Objects.hash(x, y).",
                        "Structure: toString: return \"(\" + x + \", \" + y + \")\"; equals: if (!(other instanceof Point)) return false; Point p = (Point) other; return x == p.x && y == p.y; hashCode: return Objects.hash(x, y); translate: return new Point(x + dx, y + dy);",
                    ],
                    questions=[
                        "Why does equals take an Object rather than a Point?",
                        "What goes wrong in a HashSet if equal points have different hash codes?",
                    ],
                ),
                port(
                    "inventory",
                    description="Write a class Inventory that tracks how many of each item is in stock, using a map field. add(item, qty) adds qty units, remove(item, qty) takes qty away, quantity(item) returns the stock (0 for an item never added) and total() returns all units together. add and remove throw an IllegalArgumentException if qty is not positive, and remove also throws one if fewer than qty are in stock - leaving the stock unchanged.",
                    starter=starter("""
class Inventory {

    public void add(String item, int qty) {
    }

    public void remove(String item, int qty) {
    }

    public int quantity(String item) {
        return 0;
    }

    public int total() {
        return 0;
    }
}
"""),
                    tests=[
                        {"setup": "Inventory inv = new Inventory();\ninv.add(\"apple\", 5);\ninv.add(\"apple\", 3);", "check": "inv.quantity(\"apple\")", "expected": 8},
                        {"setup": "Inventory inv = new Inventory();\ninv.add(\"apple\", 2);", "check": "inv.remove(\"apple\", 5)", "raises": "IllegalArgumentException"},
                        {"edge": "unknown item", "check": "new Inventory().quantity(\"pear\")", "expected": 0},
                        {"setup": "Inventory inv = new Inventory();\ninv.add(\"a\", 2);\ninv.add(\"b\", 3);", "check": "inv.total()", "expected": 5},
                        {"setup": "Inventory inv = new Inventory();\ninv.add(\"a\", 4);\ninv.remove(\"a\", 1);", "check": "inv.quantity(\"a\")", "expected": 3},
                        {"setup": "Inventory inv = new Inventory();", "check": "inv.add(\"a\", 0)", "raises": "IllegalArgumentException"},
                        {"edge": "failed call leaves state unchanged", "setup": "Inventory inv = new Inventory();\ninv.add(\"a\", 2);\ntry {\n    inv.remove(\"a\", 3);\n} catch (IllegalArgumentException e) {\n}", "check": "inv.quantity(\"a\")", "expected": 2},
                        {"setup": "Inventory inv = new Inventory();", "check": "inv.remove(\"ghost\", 1)", "raises": "IllegalArgumentException"},
                        {"edge": "brand-new object", "check": "new Inventory().total()", "expected": 0},
                    ],
                    hints=[
                        "Bank Account with one balance per item. What maps a name to a number?",
                        "Keep a private Map<String, Integer> stock = new HashMap<>(). Adding is the counting pattern with getOrDefault.",
                        "quantity is stock.getOrDefault(item, 0). remove can call quantity(item) for its check. total loops over stock.values().",
                        "Structure: add: if (qty <= 0) throw ...; stock.put(item, quantity(item) + qty); remove: if (qty <= 0 || quantity(item) < qty) throw ...; stock.put(item, quantity(item) - qty); total: int sum = 0; for (int q : stock.values()) sum += q; return sum;",
                    ],
                    questions=[
                        "What would stock.get(item) return for an item never added, and why does that matter?",
                        "Should an item with quantity 0 stay in the map?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-inheritance",
            "title": "Inheritance & Polymorphism",
            "summary": "Build specialised classes on general ones, and let each object answer in its own way.",
            "lesson": [
                {
                    "heading": "Inheritance",
                    "text": "`class Dog extends Animal` makes Dog a kind of Animal: it gets Animal's methods and can add its own. A subclass's constructor must first hand the superclass what it needs, with `super(...)` as its first line.",
                    "code": "class Animal {\n    private String name;\n\n    public Animal(String name) {\n        this.name = name;\n    }\n\n    public String name() {\n        return name;\n    }\n}\n\nclass Dog extends Animal {\n    public Dog(String name) {\n        super(name);\n    }\n}",
                },
                {
                    "heading": "Overriding methods",
                    "text": "A subclass can replace an inherited method by writing one with the same name and parameters. In Java every method call goes to the object's own version - even a call made inside the superclass. Mark the replacement `@Override`, and the compiler checks that it really replaces something (a typo in the name would otherwise create a brand-new method).",
                    "code": "class Animal {\n    public String speak() { return \"Some sound\"; }\n    public String describe() { return \"It says \" + speak(); }\n}\n\nclass Dog extends Animal {\n    @Override\n    public String speak() { return \"Woof\"; }\n}\n\nnew Dog().describe();     // \"It says Woof\"",
                },
                {
                    "heading": "Methods are overridden, fields are not",
                    "text": "Declaring a field in a subclass with the same name as one in the superclass does not replace it - it creates a second, separate field that hides the first. The superclass's methods keep using their own field. To give a subclass a different value, set the inherited field (make it `protected` so subclasses can reach it) or override a method.",
                    "code": "class Base {\n    protected int size = 1;\n    public int size() { return size; }\n}\n\nclass Big extends Base {\n    protected int size = 10;      // a second field called size!\n}\n\nnew Big().size();     // 1 - Base's method reads Base's field",
                },
                {
                    "heading": "Polymorphism",
                    "text": "A variable or list of the superclass type can hold any subclass object, and each object still answers with its own methods. That is how one loop handles many kinds of objects without asking what each one is.",
                    "code": "List<Animal> pets = List.of(new Dog(\"Rex\"), new Cat(\"Tom\"));\nfor (Animal pet : pets) {\n    pet.speak();       // \"Woof\", then \"Meow\"\n}",
                },
                {
                    "heading": "abstract classes",
                    "text": "A class marked `abstract` cannot be created with `new` - it only exists to be extended. It may declare `abstract` methods with no body, which every concrete subclass must write. In this milestone the superclasses can be created themselves, so they give every method a body.",
                },
            ],
            "quiz": [
                {
                    "question": "What does `new B().greet()` return?",
                    "code": "class A {\n    public String hello() { return \"A\"; }\n    public String greet() { return \"I am \" + hello(); }\n}\n\nclass B extends A {\n    @Override\n    public String hello() { return \"B\"; }\n}",
                    "answer": "`\"I am B\"`. Even inside A's greet, hello() runs the object's own version. (In C++ this needs the word virtual; in Java it is automatic.)",
                },
                {
                    "question": "What is `a.sound()`?",
                    "code": "class Animal {\n    public String sound() { return \"...\"; }\n}\nclass Cow extends Animal {\n    @Override\n    public String sound() { return \"Moo\"; }\n}\n\nAnimal a = new Cow();",
                    "answer": "`\"Moo\"`. The variable's type is Animal, but the object is a Cow, and the object decides.",
                },
                {
                    "question": "Why does this not compile?",
                    "code": "class Cat extends Animal {\n    @Override\n    public String speek() { return \"Meow\"; }\n}",
                    "answer": "speek is misspelled, so it does not override anything in Animal - and @Override makes the compiler report that instead of silently adding a new method.",
                },
            ],
            "problems": [
                port(
                    "animal-sounds",
                    description="Animal is created with a name. name() returns it, speak() returns \"Some sound\", and describe() returns text like \"Rex says Woof\" built from the name and whatever speak() returns. Dog and Cat are Animals whose speak() returns \"Woof\" and \"Meow\". Dog and Cat must not need their own describe().",
                    starter=starter("""
class Animal {

    public Animal(String name) {
    }

    public String name() { return ""; }
    public String speak() { return ""; }
    public String describe() { return ""; }
}

class Dog extends Animal {
    public Dog(String name) {
        super(name);
    }
}

class Cat extends Animal {
    public Cat(String name) {
        super(name);
    }
}
"""),
                    tests=[
                        {"check": "new Dog(\"Rex\").speak()", "expected": "Woof"},
                        {"check": "new Cat(\"Tom\").describe()", "expected": "Tom says Meow"},
                        {"check": "new Dog(\"Rex\").describe()", "expected": "Rex says Woof"},
                        {"edge": "the superclass itself", "check": "new Animal(\"Generic\").describe()", "expected": "Generic says Some sound"},
                        {"check": "new Dog(\"Rex\").name()", "expected": "Rex"},
                        {"edge": "through a superclass variable", "setup": "List<Animal> all = List.of(new Dog(\"a\"), new Cat(\"b\"));", "check": "new String[]{all.get(0).speak(), all.get(1).speak()}", "expected": ["Woof", "Meow"]},
                    ],
                    hints=[
                        "Everything the three classes share belongs in Animal. Dog and Cat only say what is different: the sound.",
                        "Store the name in Animal. Dog and Cat each override speak(). describe() in Animal calls speak().",
                        "Because Java calls the object's own speak(), describe() written once in Animal already gives \"Woof\" for a Dog. Mark the overrides with @Override.",
                        "Structure: Animal: private String name set in the constructor; speak returns \"Some sound\"; describe returns name + \" says \" + speak(). Dog/Cat: @Override public String speak() { return \"Woof\"; } (\"Meow\").",
                    ],
                    questions=[
                        "Why does describe() need no changes in Dog and Cat?",
                        "What does @Override protect you from?",
                    ],
                ),
                {
                    "id": "vehicles",
                    "title": "Debug: Vehicles",
                    "difficulty": "easy",
                    "description": "summary() should give text like \"Car has 4 wheels\", and wheels() the number of wheels. A Bike has 2 wheels and a Truck has 6. But every vehicle claims to have 4. The subclasses try to change the number the wrong way - re-read 'Methods are overridden, fields are not'.",
                    "starter": starter("""
class Vehicle {
    protected String name;
    protected int wheels = 4;

    public Vehicle(String name) {
        this.name = name;
    }

    public int wheels() {
        return wheels;
    }

    public String summary() {
        return name + " has " + wheels + " wheels";
    }
}

class Bike extends Vehicle {
    protected int wheels = 2;

    public Bike(String name) {
        super(name);
    }
}

class Truck extends Vehicle {
    protected int wheels = 6;
    private int load;

    public Truck(String name, int load) {
        super(name);
        this.load = load;
    }

    public int load() {
        return load;
    }
}
"""),
                    "compare": "exact",
                    "tests": [
                        {"check": "new Bike(\"BMX\").summary()", "expected": "BMX has 2 wheels"},
                        {"check": "new Truck(\"Big\", 10).summary()", "expected": "Big has 6 wheels"},
                        {"check": "new Vehicle(\"Car\").summary()", "expected": "Car has 4 wheels"},
                        {"check": "new Bike(\"BMX\").wheels()", "expected": 2},
                        {"check": "new Truck(\"Big\", 10).load()", "expected": 10},
                        {"edge": "through a superclass variable", "setup": "Vehicle v = new Truck(\"Big\", 10);", "check": "v.wheels()", "expected": 6},
                    ],
                    "hints": [
                        "Bike declares wheels = 2 - so why does Bike's summary say 4?",
                        "summary() and wheels() are written in Vehicle. Which field called wheels do they read?",
                        "`protected int wheels = 2;` in Bike does not replace Vehicle's field: it adds a second field with the same name. Vehicle's methods still read Vehicle's field, which is 4.",
                        "Structure: delete the wheels declarations from Bike and Truck, and in their constructors set the inherited field instead: wheels = 2; (and wheels = 6;).",
                    ],
                    "questions": [
                        "Why did the Vehicle and load() tests pass even with the bug?",
                        "How else could Bike report 2 wheels, using @Override?",
                    ],
                },
                port(
                    "shapes",
                    description="Shape is created with a name; name() returns it and area() returns 0. Square is a Shape created with a side length: its name is \"square\" and its area side * side. Triangle is created with a base and a height: its name is \"triangle\" and its area base * height / 2. Shapes.totalArea(shapes) returns the sum of the areas of a list of shapes.",
                    starter=starter("""
class Shape {

    public Shape(String name) {
    }

    public String name() { return ""; }
    public double area() { return 0; }
}

class Square extends Shape {
    public Square(double side) {
        super("square");
    }
}

class Triangle extends Shape {
    public Triangle(double base, double height) {
        super("triangle");
    }
}

class Shapes {
    public static double totalArea(List<Shape> shapes) {
        return 0;
    }
}
"""),
                    tests=[
                        {"check": "new Square(3).area()", "expected": 9},
                        {"setup": "List<Shape> all = List.of(new Square(2), new Triangle(4, 5), new Square(1));", "check": "totalArea(all)", "expected": 15.0},
                        {"check": "new Triangle(4, 5).area()", "expected": 10.0},
                        {"check": "new String[]{new Square(2).name(), new Triangle(1, 1).name()}", "expected": ["square", "triangle"]},
                        {"edge": "the superclass itself", "check": "new Shape(\"blob\").area()", "expected": 0},
                        {"edge": "empty input", "check": "totalArea(new ArrayList<Shape>())", "expected": 0},
                    ],
                    hints=[
                        "Shape holds what every shape shares: a name. Each subclass knows its own measurements and its own area formula.",
                        "The subclass constructors already pass the name to Shape; store the measurements as fields of the subclass and override area().",
                        "totalArea only sees Shapes, but each object still runs its own area() - no if statements about shape types are needed.",
                        "Structure: Shape: private String name; area returns 0. Square: private double side; @Override area returns side * side. Triangle likewise. totalArea: double total = 0; for (Shape s : shapes) total += s.area(); return total;",
                    ],
                    questions=[
                        "Why does totalArea need no if statements about shape types?",
                        "Shape on its own is not a real shape. How would making it abstract change the design?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-data-structures",
            "title": "Building Data Structures",
            "summary": "Write your own stack and queue classes - the bridge into data structures and algorithms.",
            "lesson": [
                {
                    "heading": "A data structure is a class with rules",
                    "text": "The storage is a private field - here an ArrayList - and the public methods are the only allowed ways in and out. Users of the class see the interface; how it is stored is the class's own business.",
                },
                {
                    "heading": "Stack and queue",
                    "text": "A stack is last in, first out: push onto the top, pop from the top. A queue is first in, first out: join at the back, leave from the front. With an ArrayList, the end is the natural top of a stack (`add`, `get(size() - 1)`, `remove(size() - 1)`). Removing from the front with `remove(0)` works for a queue but shifts every other item along.",
                },
                {
                    "heading": "Empty structures must throw",
                    "text": "Taking an item from an empty structure is a mistake by the caller, so the class should say so clearly with an exception, instead of returning a made-up value. `NoSuchElementException` (from java.util) means 'there is no such element'.",
                    "code": "class History {\n    private List<String> pages = new ArrayList<>();\n\n    public void visit(String page) {\n        pages.add(page);\n    }\n\n    public String current() {\n        if (pages.isEmpty()) {\n            throw new NoSuchElementException(\"no pages visited yet\");\n        }\n        return pages.get(pages.size() - 1);\n    }\n}",
                },
                {
                    "heading": "The standard library has them too",
                    "text": "`ArrayDeque` works as a fast stack (`push`, `pop`, `peek`) and as a queue (`addLast`, `pollFirst`). You will use it in the DSA track. Writing your own once is how you learn what it does.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `list` at the end?",
                    "code": "List<Integer> list = new ArrayList<>();\nlist.add(1);\nlist.add(2);\nlist.remove(list.size() - 1);\nlist.add(3);\nlist.add(4);\nlist.remove(list.size() - 1);",
                    "answer": "`[1, 3]`: push 1, push 2, pop 2, push 3, push 4, pop 4.",
                },
                {
                    "question": "What happens here?",
                    "code": "List<Integer> list = new ArrayList<>();\nint top = list.get(list.size() - 1);",
                    "answer": "An `IndexOutOfBoundsException` for index -1. A stack class should check isEmpty() first and throw an exception that explains the problem.",
                },
            ],
            "problems": [
                port(
                    "stack-class",
                    description="Write a class Stack of ints. push(item) puts an item on top. pop() removes and returns the top item. peek() returns the top item without removing it. isEmpty() and size() tell you what is in it. pop() and peek() throw a NoSuchElementException on an empty stack.",
                    starter=starter("""
class Stack {

    public void push(int item) {
    }

    public int pop() {
        return 0;
    }

    public int peek() {
        return 0;
    }

    public boolean isEmpty() {
        return true;
    }

    public int size() {
        return 0;
    }
}
"""),
                    tests=[
                        {"setup": "Stack s = new Stack();\ns.push(1);\ns.push(2);\ns.push(3);", "check": "new int[]{s.pop(), s.pop()}", "expected": [3, 2]},
                        {"setup": "Stack s = new Stack();", "check": "s.pop()", "raises": "NoSuchElementException"},
                        {"edge": "brand-new object", "check": "new Stack().isEmpty()", "expected": True},
                        {"setup": "Stack s = new Stack();\ns.push(5);", "check": "s.isEmpty()", "expected": False},
                        {"setup": "Stack s = new Stack();\ns.push(1);\ns.push(2);", "check": "new int[]{s.peek(), s.size()}", "expected": [2, 2]},
                        {"setup": "Stack s = new Stack();\ns.push(1);\ns.push(2);\ns.pop();", "check": "s.size()", "expected": 1},
                        {"edge": "empty structure", "check": "new Stack().size()", "expected": 0},
                        {"setup": "Stack s = new Stack();", "check": "s.peek()", "raises": "NoSuchElementException"},
                        {"edge": "emptied again", "setup": "Stack s = new Stack();\ns.push(1);\ns.pop();", "check": "s.isEmpty()", "expected": True},
                    ],
                    hints=[
                        "The stack keeps its items in order and adds and removes at one end. Which end of a list is cheap to change?",
                        "Keep a private List<Integer> items = new ArrayList<>() and treat its end as the top.",
                        "add puts an item on top, items.get(items.size() - 1) reads the top, and items.remove(items.size() - 1) removes it and returns it. Check isEmpty() and throw before touching an empty list.",
                        "Structure: pop: if (items.isEmpty()) throw new NoSuchElementException(\"empty stack\"); return items.remove(items.size() - 1); peek: same check, return the last item; isEmpty: items.isEmpty(); size: items.size().",
                    ],
                    questions=[
                        "Why is the end of the list a better top than the front?",
                        "What would the caller see if pop did not check for an empty stack?",
                    ],
                ),
                port(
                    "queue-class",
                    description="Write a class Queue of ints. enqueue(item) adds an item at the back. dequeue() removes and returns the item at the front, and throws a NoSuchElementException if the queue is empty. isEmpty() and size() tell you what is in it.",
                    starter=starter("""
class Queue {

    public void enqueue(int item) {
    }

    public int dequeue() {
        return 0;
    }

    public boolean isEmpty() {
        return true;
    }

    public int size() {
        return 0;
    }
}
"""),
                    tests=[
                        {"setup": "Queue q = new Queue();\nq.enqueue(1);\nq.enqueue(2);\nq.enqueue(3);", "check": "new int[]{q.dequeue(), q.dequeue()}", "expected": [1, 2]},
                        {"setup": "Queue q = new Queue();", "check": "q.dequeue()", "raises": "NoSuchElementException"},
                        {"edge": "brand-new object", "check": "new Queue().isEmpty()", "expected": True},
                        {"setup": "Queue q = new Queue();\nq.enqueue(7);", "check": "new Object[]{q.isEmpty(), q.size()}", "expected": [False, 1]},
                        {"edge": "reused after emptying", "setup": "Queue q = new Queue();\nq.enqueue(1);\nq.dequeue();\nq.enqueue(2);", "check": "q.dequeue()", "expected": 2},
                        {"edge": "emptied again", "setup": "Queue q = new Queue();\nq.enqueue(1);\nq.dequeue();", "check": "q.isEmpty()", "expected": True},
                        {"edge": "empty structure", "check": "new Queue().size()", "expected": 0},
                    ],
                    hints=[
                        "A queue is almost a stack - only the end the items leave from is different.",
                        "Keep a private list. Items join at the back and leave from the front.",
                        "items.add(item) joins at the back; items.remove(0) removes the front item and returns it. (An ArrayDeque<Integer> with addLast and pollFirst would avoid shifting the other items.)",
                        "Structure: dequeue: if (items.isEmpty()) throw new NoSuchElementException(\"empty queue\"); return items.remove(0);",
                    ],
                    questions=[
                        "Why is remove(0) on a long ArrayList slow?",
                        "What does ArrayDeque do differently?",
                    ],
                ),
                port(
                    "text-editor",
                    description="Write a class TextEditor. text() returns the current text, which starts empty. write(s) adds s to the end. undo() reverts the most recent write() that has not been undone yet; with nothing left to undo it does nothing.",
                    starter=starter("""
class TextEditor {

    public String text() {
        return "";
    }

    public void write(String s) {
    }

    public void undo() {
    }
}
"""),
                    tests=[
                        {"setup": "TextEditor e = new TextEditor();\ne.write(\"Hello\");\ne.write(\" world\");\ne.undo();", "check": "e.text()", "expected": "Hello"},
                        {"setup": "TextEditor e = new TextEditor();\ne.write(\"a\");\ne.write(\"b\");\ne.write(\"c\");\ne.undo();\ne.undo();", "check": "e.text()", "expected": "a"},
                        {"edge": "brand-new object", "check": "new TextEditor().text()", "expected": ""},
                        {"edge": "nothing to undo", "setup": "TextEditor e = new TextEditor();\ne.undo();", "check": "e.text()", "expected": ""},
                        {"edge": "undo past the start", "setup": "TextEditor e = new TextEditor();\ne.write(\"x\");\ne.undo();\ne.undo();", "check": "e.text()", "expected": ""},
                        {"edge": "write after undo", "setup": "TextEditor e = new TextEditor();\ne.write(\"ab\");\ne.undo();\ne.write(\"cd\");", "check": "e.text()", "expected": "cd"},
                        {"setup": "TextEditor e = new TextEditor();\ne.write(\"1\");\ne.write(\"2\");\ne.undo();\ne.write(\"3\");", "check": "e.text()", "expected": "13"},
                    ],
                    hints=[
                        "To undo, the editor must remember what the text looked like before each write. The most recent change is undone first.",
                        "'Most recent first' is a stack. Keep a history of earlier versions next to the text.",
                        "In write, push the current text onto the history before changing it. In undo, if the history is not empty, make its last entry the text and remove it. Strings never change, so storing them is safe.",
                        "Structure: fields String text = \"\"; List<String> history = new ArrayList<>(); write: history.add(text); text = text + s; undo: if (!history.isEmpty()) text = history.remove(history.size() - 1);",
                    ],
                    questions=[
                        "Why is it safe to keep old Strings in the history without copying them?",
                        "How would you add redo?",
                    ],
                ),
            ],
        },
    ],
}
