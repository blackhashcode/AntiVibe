"""Reference solutions for the Java exercises - used only to prove every exercise is solvable.

Each solution is the code below JAVA_HEADER (the test adds the header).
"""

NODE = '''
class Node {
    int value;
    Node next;

    Node(int value) {
        this.value = value;
    }
}
'''

TREE_NODE = '''
class TreeNode {
    int value;
    TreeNode left;
    TreeNode right;

    TreeNode(int value) {
        this.value = value;
    }

    TreeNode(int value, TreeNode left, TreeNode right) {
        this.value = value;
        this.left = left;
        this.right = right;
    }
}
'''

APPEND_AND_TO_LIST = '''
    public void append(int value) {
        Node node = new Node(value);
        if (head == null) {
            head = node;
            return;
        }
        Node current = head;
        while (current.next != null) {
            current = current.next;
        }
        current.next = node;
    }

    public List<Integer> toList() {
        List<Integer> values = new ArrayList<>();
        for (Node current = head; current != null; current = current.next) {
            values.add(current.value);
        }
        return values;
    }
'''

INSERT = '''
    public void insert(int value) {
        if (root == null) {
            root = new TreeNode(value);
            return;
        }
        TreeNode node = root;
        while (true) {
            if (value == node.value) return;
            if (value < node.value) {
                if (node.left == null) { node.left = new TreeNode(value); return; }
                node = node.left;
            } else {
                if (node.right == null) { node.right = new TreeNode(value); return; }
                node = node.right;
            }
        }
    }
'''

IN_ORDER = '''
    public List<Integer> inOrder() {
        List<Integer> result = new ArrayList<>();
        visit(root, result);
        return result;
    }

    private static void visit(TreeNode node, List<Integer> result) {
        if (node == null) return;
        visit(node.left, result);
        result.add(node.value);
        visit(node.right, result);
    }
'''

SOLUTIONS = {
    # ------------------------------------------------------------ fundamentals
    "rectangle-area": '''
class RectangleArea {
    public static double rectangleArea(double width, double height) {
        return width * height;
    }
}
''',
    "full-name": '''
class FullName {
    public static String fullName(String first, String last) {
        return first + " " + last;
    }
}
''',
    "average-of-two": '''
class AverageOfTwo {
    public static double averageOfTwo(int a, int b) {
        return (a + b) / 2.0;
    }
}
''',
    "hours-and-minutes": '''
class HoursAndMinutes {
    public static int[] hoursAndMinutes(int totalMinutes) {
        return new int[]{totalMinutes / 60, totalMinutes % 60};
    }
}
''',
    "is-even": '''
class IsEven {
    public static boolean isEven(int n) {
        return n % 2 == 0;
    }
}
''',
    "sign-of": '''
class SignOf {
    public static String signOf(double n) {
        if (n > 0) {
            return "positive";
        } else if (n < 0) {
            return "negative";
        }
        return "zero";
    }
}
''',
    "day-type": '''
class DayType {
    public static String dayType(int day) {
        String type;
        switch (day) {
            case 6:
            case 7:
                type = "weekend";
                break;
            default:
                type = "weekday";
        }
        return type;
    }
}
''',
    "letter-grade": '''
class LetterGrade {
    public static String letterGrade(int score) {
        if (score >= 90) return "A";
        if (score >= 80) return "B";
        if (score >= 70) return "C";
        if (score >= 60) return "D";
        return "F";
    }
}
''',
    "leap-year": '''
class LeapYear {
    public static boolean isLeapYear(int year) {
        if (year % 400 == 0) return true;
        if (year % 100 == 0) return false;
        return year % 4 == 0;
    }
}
''',
    "sum-to": '''
class SumTo {
    public static int sumTo(int n) {
        int total = 0;
        for (int i = 1; i <= n; i++) {
            total += i;
        }
        return total;
    }
}
''',
    "sum-of-evens": '''
class SumOfEvens {
    public static int sumOfEvens(int n) {
        int total = 0;
        for (int i = 2; i <= n; i += 2) {
            total += i;
        }
        return total;
    }
}
''',
    "count-char": '''
class CountChar {
    public static int countChar(String s, char ch) {
        int count = 0;
        for (char c : s.toCharArray()) {
            if (c == ch) count++;
        }
        return count;
    }
}
''',
    "count-vowels": '''
class CountVowels {
    public static int countVowels(String s) {
        int count = 0;
        for (char c : s.toCharArray()) {
            if ("aeiou".indexOf(Character.toLowerCase(c)) >= 0) count++;
        }
        return count;
    }
}
''',
    "has-digit": '''
class HasDigit {
    public static boolean hasDigit(String s) {
        for (char ch : s.toCharArray()) {
            if (Character.isDigit(ch)) {
                return true;
            }
        }
        return false;
    }
}
''',
    "sum-of-digits": '''
class SumOfDigits {
    public static int sumOfDigits(int n) {
        int total = 0;
        while (n > 0) {
            total += n % 10;
            n /= 10;
        }
        return total;
    }
}
''',
    "reverse-string": '''
class ReverseString {
    public static String reverseString(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = s.length() - 1; i >= 0; i--) {
            sb.append(s.charAt(i));
        }
        return sb.toString();
    }
}
''',
    "largest-number": '''
class LargestNumber {
    public static int largest(int[] nums) {
        int best = nums[0];
        for (int x : nums) {
            if (x > best) best = x;
        }
        return best;
    }
}
''',
    "index-of": '''
class IndexOf {
    public static int indexOf(int[] nums, int target) {
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == target) return i;
        }
        return -1;
    }
}
''',
    "only-evens": '''
class OnlyEvens {
    public static List<Integer> onlyEvens(int[] nums) {
        List<Integer> result = new ArrayList<>();
        for (int n : nums) {
            if (n % 2 == 0) result.add(n);
        }
        return result;
    }
}
''',
    "average": '''
class Average {
    public static double average(int[] nums) {
        if (nums.length == 0) return 0;
        int total = 0;
        for (int n : nums) total += n;
        return (double) total / nums.length;
    }
}
''',
    "fizz-buzz": '''
class FizzBuzz {
    public static List<String> fizzBuzz(int n) {
        List<String> result = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            if (i % 15 == 0) result.add("FizzBuzz");
            else if (i % 3 == 0) result.add("Fizz");
            else if (i % 5 == 0) result.add("Buzz");
            else result.add(String.valueOf(i));
        }
        return result;
    }
}
''',
    "running-total": '''
class RunningTotal {
    public static List<Integer> runningTotal(int[] nums) {
        List<Integer> result = new ArrayList<>();
        int total = 0;
        for (int n : nums) {
            total += n;
            result.add(total);
        }
        return result;
    }
}
''',
    "without-negatives": '''
class WithoutNegatives {
    public static List<Integer> withoutNegatives(List<Integer> nums) {
        List<Integer> result = new ArrayList<>();
        for (int n : nums) {
            if (n >= 0) result.add(n);
        }
        return result;
    }
}
''',
    "count-words": '''
class CountWords {
    public static int countWords(String s) {
        String t = s.trim();
        if (t.isEmpty()) return 0;
        return t.split("\\\\s+").length;
    }
}
''',
    "capitalize-words": '''
class CapitalizeWords {
    public static String capitalizeWords(String s) {
        StringBuilder sb = new StringBuilder(s);
        for (int i = 0; i < s.length(); i++) {
            if (i == 0 || s.charAt(i - 1) == ' ') {
                sb.setCharAt(i, Character.toUpperCase(s.charAt(i)));
            }
        }
        return sb.toString();
    }
}
''',
    "initials": '''
class Initials {
    public static String initials(String name) {
        StringBuilder sb = new StringBuilder();
        for (String word : name.trim().split("\\\\s+")) {
            if (!word.isEmpty()) sb.append(Character.toUpperCase(word.charAt(0)));
        }
        return sb.toString();
    }
}
''',
    "is-palindrome-word": '''
class IsPalindromeWord {
    public static boolean isPalindromeWord(String word) {
        int left = 0, right = word.length() - 1;
        while (left < right) {
            if (Character.toLowerCase(word.charAt(left)) != Character.toLowerCase(word.charAt(right))) return false;
            left++;
            right--;
        }
        return true;
    }
}
''',
    "longest-word": '''
class LongestWord {
    public static String longestWord(String s) {
        String best = "";
        for (String word : s.trim().split("\\\\s+")) {
            if (word.length() > best.length()) best = word;
        }
        return best;
    }
}
''',
    "shout": '''
class Shout {
    public static String shout(String s) {
        return s.toUpperCase();
    }
}
''',
    "valid-palindrome": '''
class ValidPalindrome {
    public static boolean isPalindrome(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) sb.append(Character.toLowerCase(c));
        }
        int left = 0, right = sb.length() - 1;
        while (left < right) {
            if (sb.charAt(left) != sb.charAt(right)) return false;
            left++;
            right--;
        }
        return true;
    }
}
''',
    "char-count": '''
class CharCount {
    public static Map<Character, Integer> charCount(String s) {
        Map<Character, Integer> counts = new HashMap<>();
        for (char c : s.toCharArray()) counts.put(c, counts.getOrDefault(c, 0) + 1);
        return counts;
    }
}
''',
    "unique-count": '''
class UniqueCount {
    public static int uniqueCount(int[] nums) {
        Set<Integer> values = new HashSet<>();
        for (int n : nums) values.add(n);
        return values.size();
    }
}
''',
    "contains-duplicate": '''
class ContainsDuplicate {
    public static boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int x : nums) {
            if (!seen.add(x)) return true;
        }
        return false;
    }
}
''',
    "first-unique-char": '''
class FirstUniqueChar {
    public static String firstUniqueChar(String s) {
        Map<Character, Integer> counts = new HashMap<>();
        for (char c : s.toCharArray()) counts.put(c, counts.getOrDefault(c, 0) + 1);
        for (char c : s.toCharArray()) {
            if (counts.get(c) == 1) return String.valueOf(c);
        }
        return "";
    }
}
''',
    "most-common-char": '''
class MostCommonChar {
    public static String mostCommonChar(String s) {
        Map<Character, Integer> counts = new HashMap<>();
        for (char c : s.toCharArray()) counts.put(c, counts.getOrDefault(c, 0) + 1);
        String best = "";
        int bestCount = 0;
        for (char c : s.toCharArray()) {
            if (counts.get(c) > bestCount) {
                best = String.valueOf(c);
                bestCount = counts.get(c);
            }
        }
        return best;
    }
}
''',
    "valid-anagram": '''
class ValidAnagram {
    static Map<Character, Integer> counts(String s) {
        Map<Character, Integer> counts = new HashMap<>();
        for (char c : s.toCharArray()) counts.put(c, counts.getOrDefault(c, 0) + 1);
        return counts;
    }

    public static boolean isAnagram(String s, String t) {
        return counts(s).equals(counts(t));
    }
}
''',
    "group-by-first-letter": '''
class GroupByFirstLetter {
    public static Map<Character, List<String>> groupByFirstLetter(String[] words) {
        Map<Character, List<String>> groups = new HashMap<>();
        for (String w : words) {
            groups.computeIfAbsent(w.charAt(0), k -> new ArrayList<>()).add(w);
        }
        return groups;
    }
}
''',
    "safe-divide": '''
class SafeDivide {
    public static double safeDivide(double a, double b) {
        if (b == 0) throw new IllegalArgumentException("b must not be zero");
        return a / b;
    }
}
''',
    "to-int": '''
class ToInt {
    public static int toInt(String text, int fallback) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            return fallback;
        }
    }

    public static int toInt(String text) {
        return toInt(text, 0);
    }
}
''',
    "parse-scores": '''
class ParseScores {
    public static List<Integer> parseScores(String text) {
        List<Integer> scores = new ArrayList<>();
        for (String piece : text.split(",")) {
            try {
                scores.add(Integer.parseInt(piece));
            } catch (NumberFormatException e) {
                // not a number - skip it
            }
        }
        return scores;
    }
}
''',
    "primes": '''
class Primes {
    public static boolean isPrime(int n) {
        if (n < 2) return false;
        for (int d = 2; d * d <= n; d++) {
            if (n % d == 0) return false;
        }
        return true;
    }

    public static List<Integer> primesUpTo(int n) {
        List<Integer> result = new ArrayList<>();
        for (int k = 2; k <= n; k++) {
            if (isPrime(k)) result.add(k);
        }
        return result;
    }
}
''',
    "factorial": '''
class Factorial {
    public static long factorial(int n) {
        if (n == 0) return 1;
        return n * factorial(n - 1);
    }
}
''',
    "power": '''
class Power {
    public static long power(int base, int exp) {
        if (exp == 0) return 1;
        return base * power(base, exp - 1);
    }
}
''',
    "count-down": '''
class CountDown {
    public static List<Integer> countDown(int n) {
        List<Integer> result = new ArrayList<>();
        result.add(n);
        if (n > 0) result.addAll(countDown(n - 1));
        return result;
    }
}
''',
    "sum-list": '''
class SumList {
    static int sumFrom(int[] nums, int start) {
        if (start == nums.length) return 0;
        return nums[start] + sumFrom(nums, start + 1);
    }

    public static int sumList(int[] nums) {
        return sumFrom(nums, 0);
    }
}
''',
    "reverse-recursive": '''
class ReverseRecursive {
    public static String reverseRecursive(String s) {
        if (s.isEmpty()) return "";
        return reverseRecursive(s.substring(1)) + s.charAt(0);
    }
}
''',
    # ------------------------------------------------------------ OOP
    "counter-class": '''
class Counter {
    private int count = 0;

    public void increment() { count++; }
    public void reset() { count = 0; }
    public int count() { return count; }
}
''',
    "thermostat": '''
class Thermostat {
    private int target;

    public Thermostat() {
        target = 20;
    }

    public void setTarget(int target) {
        this.target = target;
    }

    public int target() {
        return target;
    }
}
''',
    "rectangle-class": '''
class Rectangle {
    private double width;
    private double height;

    public Rectangle(double width, double height) {
        this.width = width;
        this.height = height;
    }

    public double width() { return width; }
    public double height() { return height; }
    public double area() { return width * height; }
    public double perimeter() { return 2 * (width + height); }
    public boolean isSquare() { return width == height; }

    public void setWidth(double width) {
        this.width = width;
    }
}
''',
    "playlist": '''
class Playlist {
    private List<String> songs = new ArrayList<>();

    public void add(String song) { songs.add(song); }
    public List<String> songs() { return new ArrayList<>(songs); }
    public int count() { return songs.size(); }
    public boolean has(String song) { return songs.contains(song); }

    public void remove(String song) {
        if (!songs.remove(song)) throw new IllegalArgumentException("no such song");
    }
}
''',
    "bank-account": '''
class BankAccount {
    private String owner;
    private double balance;

    public BankAccount(String owner, double balance) {
        this.owner = owner;
        this.balance = balance;
    }

    public BankAccount(String owner) {
        this(owner, 0);
    }

    public String owner() { return owner; }
    public double balance() { return balance; }

    public void deposit(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("amount must be positive");
        balance += amount;
    }

    public void withdraw(double amount) {
        if (amount <= 0 || amount > balance) throw new IllegalArgumentException("invalid amount");
        balance -= amount;
    }
}
''',
    "point-class": '''
class Point {
    private final int x;
    private final int y;

    public Point(int x, int y) {
        this.x = x;
        this.y = y;
    }

    public int x() { return x; }
    public int y() { return y; }

    @Override
    public String toString() {
        return "(" + x + ", " + y + ")";
    }

    @Override
    public boolean equals(Object other) {
        if (!(other instanceof Point)) return false;
        Point p = (Point) other;
        return x == p.x && y == p.y;
    }

    @Override
    public int hashCode() {
        return Objects.hash(x, y);
    }

    public Point translate(int dx, int dy) {
        return new Point(x + dx, y + dy);
    }
}
''',
    "inventory": '''
class Inventory {
    private Map<String, Integer> stock = new HashMap<>();

    public void add(String item, int qty) {
        if (qty <= 0) throw new IllegalArgumentException("quantity must be positive");
        stock.put(item, quantity(item) + qty);
    }

    public void remove(String item, int qty) {
        if (qty <= 0 || quantity(item) < qty) throw new IllegalArgumentException("cannot remove that many");
        stock.put(item, quantity(item) - qty);
    }

    public int quantity(String item) {
        return stock.getOrDefault(item, 0);
    }

    public int total() {
        int units = 0;
        for (int q : stock.values()) units += q;
        return units;
    }
}
''',
    "animal-sounds": '''
class Animal {
    private String name;

    public Animal(String name) {
        this.name = name;
    }

    public String name() { return name; }
    public String speak() { return "Some sound"; }
    public String describe() { return name + " says " + speak(); }
}

class Dog extends Animal {
    public Dog(String name) {
        super(name);
    }

    @Override
    public String speak() { return "Woof"; }
}

class Cat extends Animal {
    public Cat(String name) {
        super(name);
    }

    @Override
    public String speak() { return "Meow"; }
}
''',
    "vehicles": '''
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
    public Bike(String name) {
        super(name);
        wheels = 2;
    }
}

class Truck extends Vehicle {
    private int load;

    public Truck(String name, int load) {
        super(name);
        wheels = 6;
        this.load = load;
    }

    public int load() {
        return load;
    }
}
''',
    "shapes": '''
class Shape {
    private String name;

    public Shape(String name) {
        this.name = name;
    }

    public String name() { return name; }
    public double area() { return 0; }
}

class Square extends Shape {
    private double side;

    public Square(double side) {
        super("square");
        this.side = side;
    }

    @Override
    public double area() { return side * side; }
}

class Triangle extends Shape {
    private double base;
    private double height;

    public Triangle(double base, double height) {
        super("triangle");
        this.base = base;
        this.height = height;
    }

    @Override
    public double area() { return base * height / 2; }
}

class Shapes {
    public static double totalArea(List<Shape> shapes) {
        double total = 0;
        for (Shape s : shapes) total += s.area();
        return total;
    }
}
''',
    "stack-class": '''
class Stack {
    private List<Integer> items = new ArrayList<>();

    public void push(int item) { items.add(item); }

    public int pop() {
        if (items.isEmpty()) throw new NoSuchElementException("empty stack");
        return items.remove(items.size() - 1);
    }

    public int peek() {
        if (items.isEmpty()) throw new NoSuchElementException("empty stack");
        return items.get(items.size() - 1);
    }

    public boolean isEmpty() { return items.isEmpty(); }
    public int size() { return items.size(); }
}
''',
    "queue-class": '''
class Queue {
    private ArrayDeque<Integer> items = new ArrayDeque<>();

    public void enqueue(int item) { items.addLast(item); }

    public int dequeue() {
        if (items.isEmpty()) throw new NoSuchElementException("empty queue");
        return items.pollFirst();
    }

    public boolean isEmpty() { return items.isEmpty(); }
    public int size() { return items.size(); }
}
''',
    "text-editor": '''
class TextEditor {
    private String text = "";
    private List<String> history = new ArrayList<>();

    public String text() { return text; }

    public void write(String s) {
        history.add(text);
        text = text + s;
    }

    public void undo() {
        if (!history.isEmpty()) text = history.remove(history.size() - 1);
    }
}
''',
    # ------------------------------------------------------------ DSA
    "has-pair-sum": '''
class HasPairSum {
    public static boolean hasPairSum(int[] nums, int target) {
        Set<Integer> seen = new HashSet<>();
        for (int n : nums) {
            if (seen.contains(target - n)) return true;
            seen.add(n);
        }
        return false;
    }
}
''',
    "two-sum": '''
class TwoSum {
    public static int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> indexOf = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];
            if (indexOf.containsKey(need)) return new int[]{indexOf.get(need), i};
            indexOf.put(nums[i], i);
        }
        return new int[0];
    }
}
''',
    "missing-number": '''
class MissingNumber {
    public static int missingNumber(int[] nums) {
        Set<Integer> present = new HashSet<>();
        for (int n : nums) present.add(n);
        for (int c = 0; c <= nums.length; c++) {
            if (!present.contains(c)) return c;
        }
        return -1;
    }
}
''',
    "pair-sum-sorted": '''
class PairSumSorted {
    public static boolean pairSumSorted(int[] nums, int target) {
        int left = 0, right = nums.length - 1;
        while (left < right) {
            int s = nums[left] + nums[right];
            if (s == target) return true;
            if (s < target) left++;
            else right--;
        }
        return false;
    }
}
''',
    "merge-sorted-lists": '''
class MergeSortedLists {
    public static List<Integer> mergeSorted(int[] a, int[] b) {
        List<Integer> result = new ArrayList<>();
        int i = 0, j = 0;
        while (i < a.length && j < b.length) {
            if (a[i] <= b[j]) result.add(a[i++]);
            else result.add(b[j++]);
        }
        while (i < a.length) result.add(a[i++]);
        while (j < b.length) result.add(b[j++]);
        return result;
    }
}
''',
    "is-subsequence": '''
class IsSubsequence {
    public static boolean isSubsequence(String s, String t) {
        int i = 0, j = 0;
        while (i < s.length() && j < t.length()) {
            if (s.charAt(i) == t.charAt(j)) i++;
            j++;
        }
        return i == s.length();
    }
}
''',
    "valid-parentheses": '''
class ValidParentheses {
    static char openerFor(char c) {
        if (c == ')') return '(';
        if (c == ']') return '[';
        return '{';
    }

    public static boolean isValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') {
                stack.push(c);
            } else {
                if (stack.isEmpty() || stack.pop() != openerFor(c)) return false;
            }
        }
        return stack.isEmpty();
    }
}
''',
    "remove-adjacent-duplicates": '''
class RemoveAdjacentDuplicates {
    public static String removeAdjacentDuplicates(String s) {
        StringBuilder st = new StringBuilder();
        for (char c : s.toCharArray()) {
            int n = st.length();
            if (n > 0 && st.charAt(n - 1) == c) st.deleteCharAt(n - 1);
            else st.append(c);
        }
        return st.toString();
    }
}
''',
    "evaluate-rpn": '''
class EvaluateRpn {
    public static int evaluateRpn(String[] tokens) {
        Deque<Integer> stack = new ArrayDeque<>();
        for (String token : tokens) {
            if (token.equals("+") || token.equals("-") || token.equals("*")) {
                int right = stack.pop();
                int left = stack.pop();
                if (token.equals("+")) stack.push(left + right);
                else if (token.equals("-")) stack.push(left - right);
                else stack.push(left * right);
            } else {
                stack.push(Integer.parseInt(token));
            }
        }
        return stack.pop();
    }
}
''',
    "binary-search": '''
class BinarySearch {
    public static int binarySearch(int[] nums, int target) {
        int left = 0, right = nums.length - 1;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (nums[mid] == target) return mid;
            if (nums[mid] < target) left = mid + 1;
            else right = mid - 1;
        }
        return -1;
    }
}
''',
    "sqrt-floor": '''
class SqrtFloor {
    public static long sqrtFloor(long n) {
        long left = 0, right = n, answer = 0;
        while (left <= right) {
            long mid = left + (right - left) / 2;
            if (mid <= n / Math.max(mid, 1)) {
                answer = mid;
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        return answer;
    }
}
''',
    "first-at-least": '''
class FirstAtLeast {
    public static int firstAtLeast(int[] nums, int target) {
        int left = 0, right = nums.length - 1, answer = nums.length;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (nums[mid] >= target) {
                answer = mid;
                right = mid - 1;
            } else {
                left = mid + 1;
            }
        }
        return answer;
    }
}
''',
    "linked-list-search": NODE + '''
class LinkedList {
    Node head;
''' + APPEND_AND_TO_LIST + '''
    public boolean contains(int value) {
        for (Node c = head; c != null; c = c.next) {
            if (c.value == value) return true;
        }
        return false;
    }

    public int last() {
        if (head == null) throw new NoSuchElementException("empty list");
        Node c = head;
        while (c.next != null) c = c.next;
        return c.value;
    }
}
''',
    "linked-list-basics": NODE + '''
class LinkedList {
    Node head;
''' + APPEND_AND_TO_LIST + '''
    public void prepend(int value) {
        Node node = new Node(value);
        node.next = head;
        head = node;
    }

    public int size() {
        int count = 0;
        for (Node c = head; c != null; c = c.next) count++;
        return count;
    }
}
''',
    "reverse-linked-list": NODE + '''
class LinkedList {
    Node head;
''' + APPEND_AND_TO_LIST + '''
    public void reverse() {
        Node previous = null;
        Node current = head;
        while (current != null) {
            Node following = current.next;
            current.next = previous;
            previous = current;
            current = following;
        }
        head = previous;
    }
}
''',
    "bst-insert": TREE_NODE + '''
class BST {
    TreeNode root;
''' + INSERT + '''
    public boolean contains(int value) {
        TreeNode node = root;
        while (node != null) {
            if (value == node.value) return true;
            node = value < node.value ? node.left : node.right;
        }
        return false;
    }
}
''',
    "bst-inorder": TREE_NODE + '''
class BST {
    TreeNode root;
''' + INSERT + IN_ORDER + '''
    public int size() {
        return count(root);
    }

    private static int count(TreeNode n) {
        return n == null ? 0 : count(n.left) + 1 + count(n.right);
    }
}
''',
    "bst-height": TREE_NODE + '''
class BST {
    TreeNode root;
''' + INSERT + '''
    public int height() {
        return h(root);
    }

    private static int h(TreeNode n) {
        return n == null ? 0 : 1 + Math.max(h(n.left), h(n.right));
    }

    public int minValue() {
        if (root == null) throw new NoSuchElementException("empty tree");
        TreeNode n = root;
        while (n.left != null) n = n.left;
        return n.value;
    }

    public int maxValue() {
        if (root == null) throw new NoSuchElementException("empty tree");
        TreeNode n = root;
        while (n.right != null) n = n.right;
        return n.value;
    }
}
''',
    "valid-bst": TREE_NODE + '''
class ValidBst {
    static boolean within(TreeNode n, Integer low, Integer high) {
        if (n == null) return true;
        if (low != null && n.value <= low) return false;
        if (high != null && n.value >= high) return false;
        return within(n.left, low, n.value) && within(n.right, n.value, high);
    }

    public static boolean isValidBst(TreeNode node) {
        return within(node, null, null);
    }
}
''',
    "bst-remove": TREE_NODE + '''
class BST {
    TreeNode root;
''' + INSERT + IN_ORDER + '''
    public void remove(int value) {
        root = removeFrom(root, value);
    }

    private static TreeNode removeFrom(TreeNode n, int value) {
        if (n == null) return null;
        if (value < n.value) {
            n.left = removeFrom(n.left, value);
        } else if (value > n.value) {
            n.right = removeFrom(n.right, value);
        } else {
            if (n.left == null) return n.right;
            if (n.right == null) return n.left;
            TreeNode m = n.right;
            while (m.left != null) m = m.left;
            n.value = m.value;
            n.right = removeFrom(n.right, m.value);
        }
        return n;
    }
}
''',
    "fibonacci": '''
class Fibonacci {
    public static long fib(int n) {
        if (n < 2) return n;
        long previous = 0, current = 1;
        for (int i = 2; i <= n; i++) {
            long next = previous + current;
            previous = current;
            current = next;
        }
        return current;
    }
}
''',
    "climbing-stairs": '''
class ClimbingStairs {
    public static long climbStairs(int n) {
        if (n <= 2) return n;
        long prev = 1, cur = 2;
        for (int i = 3; i <= n; i++) {
            long next = prev + cur;
            prev = cur;
            cur = next;
        }
        return cur;
    }
}
''',
    "max-subarray": '''
class MaxSubarray {
    public static int maxSubarray(int[] nums) {
        int here = nums[0], best = nums[0];
        for (int i = 1; i < nums.length; i++) {
            here = Math.max(nums[i], here + nums[i]);
            best = Math.max(best, here);
        }
        return best;
    }
}
''',
}
