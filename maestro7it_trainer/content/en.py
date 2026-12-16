"""English translations of the course content (lessons, tasks, hints).

The entry format is described in ``content.localized``. Filled in parts:
missing lessons/tasks are shown with the Russian original.

Author: Dupley Maxim Igorevich, Maestro7IT Programming School.
"""

from __future__ import annotations

from typing import Any, Dict

TRANSLATIONS: Dict[str, Any] = {
    # ---------------------------------------------------------------- lesson 1
    "lesson.l01": {
        "title": "First steps: print()",
        "intro": (
            "A program is a set of instructions for the computer. The very first\n"
            "instruction in Python is the `print()` command: it outputs text to\n"
            "the screen. Text that a program outputs is called a **string** and\n"
            "is always written in quotes.\n\n"
            "```python\n"
            'print("Hello, world!")\n'
            "```\n\n"
            "Run your code with the **Run** button and check it with the\n"
            "**Check** button - tests will tell whether the task is solved\n"
            "correctly."
        ),
    },
    "task.l01t1": {
        "title": "Hello, Maestro!",
        "statement": (
            "Print the line:\n\n"
            "```\n"
            "Hello, Maestro!\n"
            "```\n\n"
            "Do not forget the quotes inside the `print` command."
        ),
        "tests": [{"stdout": "Hello, Maestro!\n"}],
        "solution": 'print("Hello, Maestro!")',
    },
    "hint.l01t1": 'One print command with text in quotes: print("Hello, Maestro!").',
    "task.l01t2": {
        "title": "Three lines",
        "statement": (
            "Print three lines, each with its own `print` command:\n\n"
            "```\n"
            "Programming\n"
            "is\n"
            "an art\n"
            "```"
        ),
        "tests": [{"stdout": "Programming\nis\nan art\n"}],
        "solution": 'print("Programming")\nprint("is")\nprint("an art")',
    },
    "hint.l01t2": "Three separate print calls - each one prints its own line.",
    "task.l01t3": {
        "title": "A rectangle of stars",
        "statement": (
            "Print a rectangle of stars - three lines of five stars each:\n\n"
            "```\n"
            "*****\n"
            "*****\n"
            "*****\n"
            "```"
        ),
        "tests": [{"stdout": "*****\n*****\n*****\n"}],
        "solution": 'print("*****\\n*****\\n*****")',
    },
    "hint.l01t3": 'A string can be multiplied: print("*" * 5). Repeat three times.',
    # ---------------------------------------------------------------- lesson 2
    "lesson.l02": {
        "title": "Variables",
        "intro": (
            "A variable is a name bound to a value. The `=` sign assigns a\n"
            "value: the name goes on the left, the value on the right.\n\n"
            "```python\n"
            'name = "Dasha"\n'
            "age = 17\n"
            "print(name)\n"
            "```\n\n"
            "Inside `print` you can list several values separated by commas -\n"
            "a space is inserted between them automatically."
        ),
    },
    "task.l02t1": {
        "title": "Swapping values",
        "statement": (
            "Two variables are already created in the code. Swap their values:\n"
            "`a` must become 7 and `b` must become 5. Then print the values of\n"
            "the variables (the output is already written).\n\n"
            "Hint: unpacking swaps values in one line - `a, b = b, a`.\n\n"
            "Expected output:\n\n"
            "```\n"
            "7\n"
            "5\n"
            "```"
        ),
        "tests": [{"stdout": "7\n5\n"}],
        "solution": "a = 5\nb = 7\na, b = b, a\nprint(a)\nprint(b)\n",
    },
    "hint.l02t1": "Swap values in one line: a, b = b, a.",
    "task.l02t2": {
        "title": "A line from variables",
        "statement": (
            "The variables `name` and `age` are already created. Print a line\n"
            "of the form:\n\n"
            "```\n"
            "My name is Boris, I am 17 years old\n"
            "```\n\n"
            "Use the variables in the output instead of typing the name and age."
        ),
        "tests": [{"stdout": "My name is Boris, I am 17 years old\n"}],
        "solution": (
            'name = "Boris"\nage = 17\nprint("My name is", name + ", I am", age, "years old")\n'
        ),
    },
    "hint.l02t2": 'Build an f-string: f"My name is {name}, I am {age} years old".',
    "task.l02t3": {
        "title": "Perimeter and area",
        "statement": (
            "The dimensions of a rectangle are given: `width = 8`, `height = 3`.\n"
            "Compute the perimeter and the area and print two lines:\n\n"
            "```\n"
            "Perimeter: 22\n"
            "Area: 24\n"
            "```\n\n"
            "Perimeter: `2 * (width + height)`, area: `width * height`."
        ),
        "tests": [{"stdout": "Perimeter: 22\nArea: 24\n"}],
        "solution": (
            "width = 8\n"
            "height = 3\n"
            "perimeter = 2 * (width + height)\n"
            "area = width * height\n"
            'print("Perimeter:", perimeter)\n'
            'print("Area:", area)\n'
        ),
    },
    "hint.l02t3": "The perimeter is 2 * (width + height), the area is width * height.",
    # ---------------------------------------------------------------- lesson 3
    "lesson.l03": {
        "title": "Numbers and arithmetic",
        "intro": (
            "Python can calculate: `+`, `-`, `*`, `/` - ordinary arithmetic.\n"
            "Special operators:\n\n"
            "- `//` - integer division (the fractional part is dropped);\n"
            "- `%` - remainder of division;\n"
            "- `**` - exponentiation.\n\n"
            "```python\n"
            "print(17 // 5)  # 3\n"
            "print(17 % 5)   # 2\n"
            "print(2 ** 10)  # 1024\n"
            "```\n\n"
            "To turn text from `input()` into an integer, use `int(...)`.\n"
            "Division `/` always produces a float, so in these tasks we use\n"
            "`//` and `%`."
        ),
    },
    "task.l03t1": {
        "title": "Minutes and seconds",
        "statement": (
            "A number of seconds (one integer) is entered. Print how many\n"
            "minutes and seconds that is, in the format:\n\n"
            "```\n"
            "2 min 10 s\n"
            "```\n\n"
            "Example: input `130` - output `2 min 10 s`."
        ),
        "tests": [
            {"stdin": "130\n", "stdout": "2 min 10 s\n"},
            {"stdin": "59\n", "stdout": "0 min 59 s\n"},
            {"stdin": "3600\n", "stdout": "60 min 0 s\n"},
        ],
        "solution": 'n = int(input())\nprint(n // 60, "min", n % 60, "s")\n',
    },
    "hint.l03t1": "Integer division: seconds // 60 - minutes, seconds % 60 - seconds.",
    "task.l03t2": {
        "title": "Candies for children",
        "statement": (
            "Two numbers are entered on separate lines: `n` - the total number\n"
            "of candies, `k` - the number of children. Divide the candies\n"
            "equally. Print two lines - how many candies each child gets and\n"
            "how many are left:\n\n"
            "```\n"
            "Each: 4\n"
            "Left: 2\n"
            "```\n\n"
            "Example: `14` candies and `3` children."
        ),
        "tests": [
            {"stdin": "14\n3\n", "stdout": "Each: 4\nLeft: 2\n"},
            {"stdin": "10\n5\n", "stdout": "Each: 2\nLeft: 0\n"},
            {"stdin": "7\n12\n", "stdout": "Each: 0\nLeft: 7\n"},
        ],
        "solution": (
            'n = int(input())\nk = int(input())\nprint("Each:", n // k)\nprint("Left:", n % k)\n'
        ),
    },
    "hint.l03t2": "Each child gets n // k candies, and the remainder is n % k.",
    "task.l03t3": {
        "title": "Powers of a number",
        "statement": (
            "An integer `n` is entered. Print its square and cube - each on\n"
            "a separate line.\n\n"
            "Example: input `3` - output:\n\n"
            "```\n"
            "9\n"
            "27\n"
            "```"
        ),
        "tests": [
            {"stdin": "3\n", "stdout": "9\n27\n"},
            {"stdin": "5\n", "stdout": "25\n125\n"},
            {"stdin": "12\n", "stdout": "144\n1728\n"},
        ],
        "solution": "n = int(input())\nprint(n ** 2)\nprint(n ** 3)\n",
    },
    "hint.l03t3": "Square - n ** 2, cube - n ** 3; each print outputs its own line.",
    # ---------------------------------------------------------------- lesson 4
    "lesson.l04": {
        "title": "Strings",
        "intro": (
            "A string is a sequence of characters. Useful operations:\n\n"
            "- `len(s)` - the length of the string (number of characters);\n"
            "- `s.upper()` - all letters uppercase, `s.lower()` - lowercase;\n"
            "- `s * 3` - repeat the string three times.\n\n"
            "```python\n"
            'word = "Python"\n'
            "print(len(word))     # 6\n"
            "print(word.upper())  # PYTHON\n"
            "```"
        ),
    },
    "task.l04t1": {
        "title": "Length of a phrase",
        "statement": (
            "A string is entered. Print its length in the format:\n\n"
            "```\n"
            "Length: 7\n"
            "```\n\n"
            "Example: input `Maestro` - output `Length: 7`.\n"
            "Spaces and punctuation also count."
        ),
        "tests": [
            {"stdin": "Maestro\n", "stdout": "Length: 7\n"},
            {"stdin": "Hello, world!\n", "stdout": "Length: 13\n"},
            {"stdin": "\n", "stdout": "Length: 0\n"},
        ],
        "solution": 's = input()\nprint("Length:", len(s))\n',
    },
    "hint.l04t1": "The length of a string is len(text).",
    "task.l04t2": {
        "title": "In capital letters",
        "statement": (
            "A string is entered. Print it in capital letters.\n\n"
            "Example: input `python` - output `PYTHON`."
        ),
        "tests": [
            {"stdin": "python\n", "stdout": "PYTHON\n"},
            {"stdin": "Hello\n", "stdout": "HELLO\n"},
        ],
        "solution": "s = input()\nprint(s.upper())\n",
    },
    "hint.l04t2": "The upper() method converts a string to uppercase.",
    "task.l04t3": {
        "title": "Repeating a word",
        "statement": (
            "A word is entered. Print it three times in a row without spaces.\n\n"
            "Example: input `ha` - output `hahaha`.\n\n"
            "Hint: multiplication also works with strings."
        ),
        "tests": [
            {"stdin": "ha\n", "stdout": "hahaha\n"},
            {"stdin": "boom\n", "stdout": "boomboomboom\n"},
        ],
        "solution": "s = input()\nprint(s * 3)\n",
    },
    "hint.l04t3": "Multiplication works with strings too: word * 3.",
    # ---------------------------------------------------------------- lesson 5
    "lesson.l05": {
        "title": "Input: input()",
        "intro": (
            "The `input()` command reads one line from the keyboard. If you need\n"
            "two numbers - call `input()` twice and wrap the result in `int()`:\n\n"
            "```python\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "print(a + b)\n"
            "```\n\n"
            'In the trainer\'s "Input for input()" field each line is the answer\n'
            "to the next `input()` call."
        ),
    },
    "task.l05t1": {
        "title": "Sum of two numbers",
        "statement": (
            "Two integers are entered (each on its own line).\n"
            "Print their sum.\n\n"
            "Example: input `3` and `4` - output `7`."
        ),
        "tests": [
            {"stdin": "3\n4\n", "stdout": "7\n"},
            {"stdin": "10\n25\n", "stdout": "35\n"},
            {"stdin": "-5\n5\n", "stdout": "0\n"},
        ],
        "solution": "a = int(input())\nb = int(input())\nprint(a + b)\n",
    },
    "hint.l05t1": "Wrap each input() in int() and add them up.",
    "task.l05t2": {
        "title": "Arithmetic mean",
        "statement": (
            "Two integers are entered. Print their arithmetic mean:\n"
            "`(a + b) / 2`.\n\n"
            "Example: input `4` and `7` - output `5.5`."
        ),
        "tests": [
            {"stdin": "4\n7\n", "stdout": "5.5\n"},
            {"stdin": "6\n9\n", "stdout": "7.5\n"},
            {"stdin": "8\n12\n", "stdout": "10.0\n"},
        ],
        "solution": "a = int(input())\nb = int(input())\nprint((a + b) / 2)\n",
    },
    "hint.l05t2": "The mean is (a + b) / 2 - regular division is needed here, not integer division.",
    "task.l05t3": {
        "title": "In a year",
        "statement": (
            "A name (a string) and an age (a number) are entered. Print the\n"
            "phrase:\n\n"
            "```\n"
            "Hi, Grisha! In a year you will be 18.\n"
            "```\n\n"
            "Pay attention to the exclamation mark and the period at the end."
        ),
        "tests": [
            {"stdin": "Grisha\n17\n", "stdout": "Hi, Grisha! In a year you will be 18.\n"},
            {"stdin": "Sonyaa\n14\n", "stdout": "Hi, Sonyaa! In a year you will be 15.\n"},
        ],
        "solution": (
            "name = input()\n"
            "age = int(input())\n"
            'print(f"Hi, {name}! In a year you will be {age + 1}.")\n'
        ),
    },
    "hint.l05t3": "Turn the age into a number with int(); the output is an f-string with the name and age + 1.",
    # ---------------------------------------------------------------- lesson 6
    "lesson.l06": {
        "title": "Conditions: if / else",
        "intro": (
            "A condition lets the program choose an action. After `if` you write\n"
            "a boolean expression, and the body of the block is indented by\n"
            "4 spaces:\n\n"
            "```python\n"
            "if age >= 18:\n"
            '    print("Adult")\n'
            "else:\n"
            '    print("Child")\n'
            "```\n\n"
            "Comparisons use `==` (equal), `!=` (not equal), `<`, `>`, `<=`,\n"
            "`>=`. The remainder `%` helps to check divisibility: `n % 2 == 0`\n"
            "means the number is even."
        ),
    },
    "task.l06t1": {
        "title": "Even or odd",
        "statement": (
            "An integer is entered. Print `Even` if it is divisible by 2\n"
            "without a remainder, otherwise print `Odd`.\n\n"
            "Example: input `4` - output `Even`, input `7` - output `Odd`."
        ),
        "tests": [
            {"stdin": "4\n", "stdout": "Even\n"},
            {"stdin": "7\n", "stdout": "Odd\n"},
            {"stdin": "0\n", "stdout": "Even\n"},
        ],
        "solution": (
            'n = int(input())\nif n % 2 == 0:\n    print("Even")\nelse:\n    print("Odd")\n'
        ),
    },
    "hint.l06t1": "Evenness is checked with the remainder: n % 2 == 0.",
    "task.l06t2": {
        "title": "Access code",
        "statement": (
            "A numeric code is entered. If it equals `777`, print `Welcome`,\n"
            "otherwise print `Denied`."
        ),
        "tests": [
            {"stdin": "777\n", "stdout": "Welcome\n"},
            {"stdin": "123\n", "stdout": "Denied\n"},
            {"stdin": "787\n", "stdout": "Denied\n"},
        ],
        "solution": (
            "code = int(input())\n"
            "if code == 777:\n"
            '    print("Welcome")\n'
            "else:\n"
            '    print("Denied")\n'
        ),
    },
    "hint.l06t2": "Equality comparison: if code == 777: ... else: ...",
    "task.l06t3": {
        "title": "Vladum of three",
        "statement": (
            "Three integers are entered (each on its own line).\n"
            "Print the largest of them.\n\n"
            "Example: `3`, `9`, `5` - output `9`."
        ),
        "tests": [
            {"stdin": "3\n9\n5\n", "stdout": "9\n"},
            {"stdin": "-1\n-7\n-3\n", "stdout": "-1\n"},
            {"stdin": "4\n4\n4\n", "stdout": "4\n"},
        ],
        "solution": (
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "if a >= b and a >= c:\n"
            "    print(a)\n"
            "elif b >= c:\n"
            "    print(b)\n"
            "else:\n"
            "    print(c)\n"
        ),
    },
    "hint.l06t3": "The simplest way is max(a, b, c); the classic one is a chain of if/elif comparisons.",
    # ---------------------------------------------------------------- lesson 7
    "lesson.l07": {
        "title": "elif and logical operators",
        "intro": (
            'When there are more than two options, use `elif` - "else if".\n'
            "Checks run from top to bottom, until the first match:\n\n"
            "```python\n"
            "if score >= 85:\n"
            '    print("excellent")\n'
            "elif score >= 70:\n"
            '    print("good")\n'
            "else:\n"
            '    print("keep learning")\n'
            "```\n\n"
            'Conditions can be combined: `and` - "and", `or` - "or", `not` - "not".'
        ),
    },
    "task.l07t1": {
        "title": "Test score",
        "statement": (
            "A score from 0 to 100 is entered. Print the grade as a word:\n\n"
            "- `85` and above - `excellent`;\n"
            "- from `70` to `84` - `good`;\n"
            "- from `50` to `69` - `satisfactory`;\n"
            "- below `50` - `unsatisfactory`."
        ),
        "tests": [
            {"stdin": "92\n", "stdout": "excellent\n"},
            {"stdin": "85\n", "stdout": "excellent\n"},
            {"stdin": "70\n", "stdout": "good\n"},
            {"stdin": "50\n", "stdout": "satisfactory\n"},
            {"stdin": "3\n", "stdout": "unsatisfactory\n"},
        ],
        "solution": (
            "score = int(input())\n"
            "if score >= 85:\n"
            '    print("excellent")\n'
            "elif score >= 70:\n"
            '    print("good")\n'
            "elif score >= 50:\n"
            '    print("satisfactory")\n'
            "else:\n"
            '    print("unsatisfactory")\n'
        ),
    },
    "hint.l07t1": "Go top to bottom: if score >= 85, then elif score >= 70 and so on.",
    "task.l07t2": {
        "title": "Leap year",
        "statement": (
            "A year is given. Print `Yes` if the year is a leap year,\n"
            "otherwise print `No`.\n\n"
            "A year is a leap year if it is divisible by 4 and not divisible\n"
            "by 100, or if it is divisible by 400.\n\n"
            "Examples: `2024` - `Yes`, `1900` - `No`, `2000` - `Yes`."
        ),
        "tests": [
            {"stdin": "2024\n", "stdout": "Yes\n"},
            {"stdin": "1900\n", "stdout": "No\n"},
            {"stdin": "2000\n", "stdout": "Yes\n"},
            {"stdin": "2023\n", "stdout": "No\n"},
        ],
        "solution": (
            "year = int(input())\n"
            "if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:\n"
            '    print("Yes")\n'
            "else:\n"
            '    print("No")\n'
        ),
    },
    "hint.l07t2": "Leap year condition: (y % 4 == 0 and y % 100 != 0) or y % 400 == 0.",
    "task.l07t3": {
        "title": "Park ticket",
        "statement": (
            "The age of a park visitor is given. Print the ticket price:\n"
            "`Free` if the age is less than `6` or greater than or equal to\n"
            "`70`, otherwise `Paid`.\n\n"
            "Examples: `5` - `Free`, `6` - `Paid`, `70` - `Free`."
        ),
        "tests": [
            {"stdin": "5\n", "stdout": "Free\n"},
            {"stdin": "6\n", "stdout": "Paid\n"},
            {"stdin": "70\n", "stdout": "Free\n"},
            {"stdin": "30\n", "stdout": "Paid\n"},
        ],
        "solution": (
            "age = int(input())\n"
            "if age < 6 or age >= 70:\n"
            '    print("Free")\n'
            "else:\n"
            '    print("Paid")\n'
        ),
    },
    "hint.l07t3": "Free entry: age < 6 or age >= 70 - do not forget the or.",
    # ---------------------------------------------------------------- lesson 8
    "lesson.l08": {
        "title": "The while loop",
        "intro": (
            "The `while` loop repeats a block of code while its condition is\n"
            "true. It is important to change the condition's variable inside\n"
            "the loop, otherwise the loop runs forever:\n\n"
            "```python\n"
            "n = 3\n"
            "while n > 0:\n"
            "    print(n)\n"
            "    n -= 1\n"
            "```\n\n"
            "The `+=` operator increases a value: `total += x` is the same as\n"
            "`total = total + x`."
        ),
    },
    "task.l08t1": {
        "title": "Countdown",
        "statement": (
            "An integer `n` is given. Print the numbers from `n` to `1`, each\n"
            "on its own line, and then the line `Go!`.\n\n"
            "Example: input `3` - output:\n\n"
            "```\n"
            "3\n"
            "2\n"
            "1\n"
            "Go!\n"
            "```"
        ),
        "tests": [
            {"stdin": "3\n", "stdout": "3\n2\n1\nGo!\n"},
            {"stdin": "1\n", "stdout": "1\nGo!\n"},
        ],
        "solution": ('n = int(input())\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("Go!")\n'),
    },
    "hint.l08t1": (
        'while n > 0: print n and decrement the counter (n -= 1); after the loop print "Go!".'
    ),
    "task.l08t2": {
        "title": "Sum of numbers until zero",
        "statement": (
            "Numbers are given one per line. Zero marks the end of input (it\n"
            "is not counted in the sum). Print the sum of all given numbers.\n\n"
            "Example: input `3`, `4`, `5`, `0` - output `12`."
        ),
        "tests": [
            {"stdin": "3\n4\n5\n0\n", "stdout": "12\n"},
            {"stdin": "0\n", "stdout": "0\n"},
            {"stdin": "-2\n2\n0\n", "stdout": "0\n"},
        ],
        "solution": (
            "total = 0\n"
            "n = int(input())\n"
            "while n != 0:\n"
            "    total += n\n"
            "    n = int(input())\n"
            "print(total)\n"
        ),
    },
    "hint.l08t2": ("Keep a sum variable; read numbers in a while loop until input gives 0."),
    "task.l08t3": {
        "title": "Powers of two",
        "statement": (
            "A number `n` is given. Print all powers of two (starting with 1)\n"
            "that do not exceed `n` - each number on its own line.\n\n"
            "Example: input `10` - output:\n\n"
            "```\n"
            "1\n"
            "2\n"
            "4\n"
            "8\n"
            "```"
        ),
        "tests": [
            {"stdin": "10\n", "stdout": "1\n2\n4\n8\n"},
            {"stdin": "1\n", "stdout": "1\n"},
            {"stdin": "64\n", "stdout": "1\n2\n4\n8\n16\n32\n64\n"},
        ],
        "solution": "n = int(input())\np = 1\nwhile p <= n:\n    print(p)\n    p *= 2\n",
    },
    "hint.l08t3": ("Multiplier: power = 1, in the loop print and multiply by 2 while power <= n."),
    # ---------------------------------------------------------------- lesson 9
    "lesson.l09": {
        "title": "The for loop and range()",
        "intro": (
            "The `for` loop iterates over the elements of a sequence. The\n"
            "`range(n)` function gives numbers from 0 to n-1, `range(1, n + 1)`\n"
            "- from 1 to n:\n\n"
            "```python\n"
            "for i in range(1, 4):\n"
            "    print(i)  # 1, 2, 3\n"
            "```\n\n"
            'You can iterate over strings too: `for ch in "abc":` yields\n'
            "`a`, `b`, `c`."
        ),
    },
    "task.l09t1": {
        "title": "Sum from 1 to N",
        "statement": (
            "A number `n` is given. Print the sum of all numbers from `1` to\n"
            "`n`.\n\n"
            "Example: input `5` - output `15` (1+2+3+4+5)."
        ),
        "tests": [
            {"stdin": "5\n", "stdout": "15\n"},
            {"stdin": "1\n", "stdout": "1\n"},
            {"stdin": "100\n", "stdout": "5050\n"},
        ],
        "solution": (
            "n = int(input())\ntotal = 0\nfor i in range(1, n + 1):\n    total += i\nprint(total)\n"
        ),
    },
    "hint.l09t1": ("The sum accumulates in a loop over range(1, n + 1) or via sum(range(...))."),
    "task.l09t2": {
        "title": "Multiplication table",
        "statement": (
            "A number `n` is given. Print ten lines of the multiplication\n"
            "table exactly in this format:\n\n"
            "```\n"
            "3 x 1 = 3\n"
            "3 x 2 = 6\n"
            "...\n"
            "3 x 10 = 30\n"
            "```\n\n"
            'Hint: use the f-string `f"{n} x {i} = {n * i}"`.'
        ),
        "tests": [
            {
                "stdin": "3\n",
                "stdout": (
                    "3 x 1 = 3\n3 x 2 = 6\n3 x 3 = 9\n3 x 4 = 12\n"
                    "3 x 5 = 15\n3 x 6 = 18\n3 x 7 = 21\n3 x 8 = 24\n"
                    "3 x 9 = 27\n3 x 10 = 30\n"
                ),
            },
            {
                "stdin": "7\n",
                "stdout": (
                    "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n"
                    "7 x 5 = 35\n7 x 6 = 42\n7 x 7 = 49\n7 x 8 = 56\n"
                    "7 x 9 = 63\n7 x 10 = 70\n"
                ),
            },
        ],
        "solution": (
            'n = int(input())\nfor i in range(1, 11):\n    print(f"{n} x {i} = {n * i}")\n'
        ),
    },
    "hint.l09t2": 'for i in range(1, 11) plus an f-string: f"{n} x {i} = {n * i}".',
    "task.l09t3": {
        "title": "Staircase",
        "statement": (
            "A number `n` is given. Print `n` lines: the first with one `#`\n"
            "character, the second with two, the third with three, and so on.\n\n"
            "Example: input `4` - output:\n\n"
            "```\n"
            "#\n"
            "##\n"
            "###\n"
            "####\n"
            "```"
        ),
        "tests": [
            {"stdin": "4\n", "stdout": "#\n##\n###\n####\n"},
            {"stdin": "1\n", "stdout": "#\n"},
        ],
        "solution": 'n = int(input())\nfor i in range(1, n + 1):\n    print("#" * i)\n',
    },
    "hint.l09t3": 'In line i the # character repeats i times: "#" * i.',
    # --------------------------------------------------------------- lesson 10
    "lesson.l10": {
        "title": "Lists",
        "intro": (
            "A list is an ordered collection of values. Elements are numbered\n"
            "from zero, and negative indices count from the end:\n\n"
            "```python\n"
            "numbers = [4, 8, 15]\n"
            "print(numbers[0])    # 4\n"
            "print(numbers[-1])   # 15\n"
            "print(len(numbers))  # 3\n"
            "```\n\n"
            "The `in` operator checks whether an element is in the list."
        ),
    },
    "task.l10t1": {
        "title": "First and last",
        "statement": (
            "The list `numbers` is already created. Print its first and last\n"
            "elements, each on its own line.\n\n"
            "Expected output:\n\n"
            "```\n"
            "4\n"
            "42\n"
            "```\n\n"
            "Hint: index `-1` is the last element."
        ),
        "tests": [{"stdout": "4\n42\n"}],
        "solution": ("numbers = [4, 8, 15, 16, 23, 42]\nprint(numbers[0])\nprint(numbers[-1])\n"),
    },
    "hint.l10t1": "The first element is numbers[0], the last is numbers[-1].",
    "task.l10t2": {
        "title": "Length and sum",
        "statement": (
            "The list `numbers` is already created. Print two lines - the\n"
            "number of elements and their sum:\n\n"
            "```\n"
            "Items: 6\n"
            "Sum: 108\n"
            "```"
        ),
        "tests": [{"stdout": "Items: 6\nSum: 108\n"}],
        "solution": (
            "numbers = [4, 8, 15, 16, 23, 42]\n"
            'print("Items:", len(numbers))\n'
            'print("Sum:", sum(numbers))\n'
        ),
    },
    "hint.l10t2": "The count is len(numbers), the sum is sum(numbers).",
    "task.l10t3": {
        "title": "Is it in the list",
        "statement": (
            "The list `names` is already created. A name is given on input.\n"
            "If it is in the list, print `School student`, otherwise print\n"
            "`New student`.\n\n"
            "Example: input `Annaa` - output `School student`."
        ),
        "tests": [
            {"stdin": "Annaa\n", "stdout": "School student\n"},
            {"stdin": "Dasha\n", "stdout": "New student\n"},
        ],
        "solution": (
            'names = ["Vlad", "Annaa", "Sonya"]\n'
            "name = input()\n"
            "if name in names:\n"
            '    print("School student")\n'
            "else:\n"
            '    print("New student")\n'
        ),
    },
    "hint.l10t3": "Membership check: if name in names:.",
    # --------------------------------------------------------------- lesson 11
    "lesson.l11": {
        "title": "List methods",
        "intro": (
            "Lists have methods that modify them:\n\n"
            "- `append(x)` - add an element to the end;\n"
            "- `insert(i, x)` - insert at a position;\n"
            "- `remove(x)` - remove the first occurrence of a value;\n"
            "- `sort()` - sort in place (`sorted(lst)` also has a\n"
            "  `reverse=True` mode without changing the list).\n\n"
            "```python\n"
            "items = [3, 1]\n"
            "items.append(2)   # [3, 1, 2]\n"
            "items.sort()      # [1, 2, 3]\n"
            "```"
        ),
    },
    "task.l11t1": {
        "title": "Collecting skills",
        "statement": (
            'The list `skills` is empty. Add the strings `"print"`,\n'
            '`"input"`, `"if"` one by one (with the `append` method) and\n'
            "print the list.\n\n"
            "Expected output:\n\n"
            "```\n"
            "['print', 'input', 'if']\n"
            "```"
        ),
        "tests": [{"stdout": "['print', 'input', 'if']\n"}],
        "solution": (
            "skills = []\n"
            'skills.append("print")\n'
            'skills.append("input")\n'
            'skills.append("if")\n'
            "print(skills)\n"
        ),
    },
    "hint.l11t1": 'Three calls of skills.append("...") one after another.',
    "task.l11t2": {
        "title": "Sorting a list",
        "statement": (
            "The list `nums` is already created. Print two sorted lists:\n"
            "first ascending, then descending - each on its own line.\n\n"
            "Expected output:\n\n"
            "```\n"
            "[3, 7, 19, 25, 42]\n"
            "[42, 25, 19, 7, 3]\n"
            "```\n\n"
            "Hint: `sorted(nums)` and `sorted(nums, reverse=True)`."
        ),
        "tests": [{"stdout": "[3, 7, 19, 25, 42]\n[42, 25, 19, 7, 3]\n"}],
        "solution": (
            "nums = [42, 7, 19, 3, 25]\nprint(sorted(nums))\nprint(sorted(nums, reverse=True))\n"
        ),
    },
    "hint.l11t2": ("sorted(nums) - ascending, sorted(nums, reverse=True) - descending."),
    "task.l11t3": {
        "title": "Editing a list",
        "statement": (
            "The list `nums = [1, 2, 3, 4, 5]` is already created. Remove the\n"
            "number `3` from it (the `remove` method), append the number `99`\n"
            "to the end (the `append` method) and print the list.\n\n"
            "Expected output:\n\n"
            "```\n"
            "[1, 2, 4, 5, 99]\n"
            "```"
        ),
        "tests": [{"stdout": "[1, 2, 4, 5, 99]\n"}],
        "solution": ("nums = [1, 2, 3, 4, 5]\nnums.remove(3)\nnums.append(99)\nprint(nums)\n"),
    },
    "hint.l11t3": ("nums.remove(3) removes the number, nums.append(99) adds it to the end."),
    # --------------------------------------------------------------- lesson 12
    "lesson.l12": {
        "title": "Slices",
        "intro": (
            "Slices take part of a sequence: `lst[start:stop:step]`. The\n"
            "`stop` bound is not included. Omitting part of a slice is common:\n\n"
            "```python\n"
            "lst = [1, 2, 3, 4, 5]\n"
            "print(lst[0:3])   # [1, 2, 3]\n"
            "print(lst[::2])   # [1, 3, 5]\n"
            "print(lst[::-1])  # [5, 4, 3, 2, 1]\n"
            "```\n\n"
            "Slices work with strings too."
        ),
    },
    "task.l12t1": {
        "title": "The first three elements",
        "statement": (
            "The list `numbers` is already created. Print the slice of the\n"
            "first three elements.\n\n"
            "Expected output:\n\n"
            "```\n"
            "[4, 8, 15]\n"
            "```"
        ),
        "tests": [{"stdout": "[4, 8, 15]\n"}],
        "solution": "numbers = [4, 8, 15, 16, 23, 42]\nprint(numbers[:3])\n",
    },
    "hint.l12t1": "A slice from the start: numbers[:3].",
    "task.l12t2": {
        "title": "Every second one",
        "statement": (
            "The list `numbers` is already created. Print every second\n"
            "element starting with the first (a slice with step 2).\n\n"
            "Expected output:\n\n"
            "```\n"
            "[4, 15, 23]\n"
            "```"
        ),
        "tests": [{"stdout": "[4, 15, 23]\n"}],
        "solution": "numbers = [4, 8, 15, 16, 23, 42]\nprint(numbers[::2])\n",
    },
    "hint.l12t2": "A slice with a step: numbers[::2].",
    "task.l12t3": {
        "title": "The reversed word",
        "statement": (
            "A word is given on input. Print its characters in reverse order.\n\n"
            "Example: input `Python` - output `nohtyP`."
        ),
        "tests": [
            {"stdin": "Python\n", "stdout": "nohtyP\n"},
            {"stdin": "Maestro\n", "stdout": "ortseaM\n"},
        ],
        "solution": "word = input()\nprint(word[::-1])\n",
    },
    "hint.l12t3": ("A string can be reversed with a negative-step slice: word[::-1]."),
    # --------------------------------------------------------------- lesson 13
    "lesson.l13": {
        "title": "Tuples and unpacking",
        "intro": (
            "A tuple is like a list, but it cannot be changed after creation.\n"
            "It is written in parentheses:\n\n"
            "```python\n"
            "point = (3, 5)\n"
            "x, y = point       # unpacking\n"
            "a, b = b, a        # swapping values\n"
            "```\n\n"
            "The functions `min()`, `max()`, `sum()` work with tuples too."
        ),
    },
    "task.l13t1": {
        "title": "Point coordinates",
        "statement": (
            "The tuple `point = (3, 5)` is already created. Unpack it into\n"
            "variables `x` and `y`, then print two lines:\n\n"
            "```\n"
            "x = 3\n"
            "y = 5\n"
            "```"
        ),
        "tests": [{"stdout": "x = 3\ny = 5\n"}],
        "solution": ('point = (3, 5)\nx, y = point\nprint("x =", x)\nprint("y =", y)\n'),
    },
    "hint.l13t1": "Tuple unpacking: x, y = point.",
    "task.l13t2": {
        "title": "Swap without a third variable",
        "statement": (
            "The variables `a = 1` and `b = 2` are already created. Swap their\n"
            "values via unpacking (`a, b = b, a`) and print `a`, then `b`.\n\n"
            "Expected output:\n\n"
            "```\n"
            "2\n"
            "1\n"
            "```"
        ),
        "tests": [{"stdout": "2\n1\n"}],
        "solution": "a = 1\nb = 2\na, b = b, a\nprint(a)\nprint(b)\n",
    },
    "hint.l13t2": "Swap via unpacking: a, b = b, a.",
    "task.l13t3": {
        "title": "Minimum and maximum",
        "statement": (
            "A tuple of temperatures is already created. Print two lines -\n"
            "the minimum and the maximum value:\n\n"
            "```\n"
            "Min: 5\n"
            "Olya: 28\n"
            "```"
        ),
        "tests": [{"stdout": "Min: 5\nOlya: 28\n"}],
        "solution": (
            'temps = (12, 21, 5, 28, 17)\nprint("Min:", min(temps))\nprint("Olya:", max(temps))\n'
        ),
    },
    "hint.l13t3": "min(temps) and max(temps) return the minimum and the maximum.",
    # --------------------------------------------------------------- lesson 14
    "lesson.l14": {
        "title": "Dictionaries",
        "intro": (
            'A dict stores "key - value" pairs. A value is retrieved by key,\n'
            "and the `in` operator checks whether a key exists:\n\n"
            "```python\n"
            'student = {"name": "Annaa", "age": 15}\n'
            'print(student["name"])       # Annaa\n'
            'student["city"] = "Moscow"   # added a pair\n'
            "```"
        ),
    },
    "task.l14t1": {
        "title": "Phone book",
        "statement": (
            "The dict `phones` is already created. A name is given on input.\n"
            "If the name is in the dict, print its number, otherwise print\n"
            "`No contact`.\n\n"
            "Example: input `Vlad` - output `101`, input `Anna` - output\n"
            "`No contact`."
        ),
        "tests": [
            {"stdin": "Vlad\n", "stdout": "101\n"},
            {"stdin": "Annaa\n", "stdout": "202\n"},
            {"stdin": "Boris\n", "stdout": "No contact\n"},
        ],
        "solution": (
            'phones = {"Vlad": "101", "Annaa": "202"}\n'
            "name = input()\n"
            "if name in phones:\n"
            "    print(phones[name])\n"
            "else:\n"
            '    print("No contact")\n'
        ),
    },
    "hint.l14t1": ('Check if name in phones: and get phones[name]; otherwise - "No contact".'),
    "task.l14t2": {
        "title": "A new contact",
        "statement": (
            'The dict `phones` is already created. Add the contact `"Anna"`\n'
            'with the number `"303"` and print the whole dict.\n\n'
            "Expected output:\n\n"
            "```\n"
            "{'Boris': '101', 'Grishaa': '202', 'Anna': '303'}\n"
            "```"
        ),
        "tests": [{"stdout": "{'Boris': '101', 'Grishaa': '202', 'Anna': '303'}\n"}],
        "solution": (
            'phones = {"Boris": "101", "Grishaa": "202"}\nphones["Anna"] = "303"\nprint(phones)\n'
        ),
    },
    "hint.l14t2": 'A new contact is an assignment: phones["Anna"] = "303".',
    "task.l14t3": {
        "title": "Student grades",
        "statement": (
            "The dict `grades` is already created. Print two lines - the\n"
            "number of subjects and the best score:\n\n"
            "```\n"
            "Subjects: 3\n"
            "Best score: 5\n"
            "```\n\n"
            "Hint: a dict has the `values()` method."
        ),
        "tests": [{"stdout": "Subjects: 3\nBest score: 5\n"}],
        "solution": (
            'grades = {"math": 5, "python": 5, "history": 4}\n'
            'print("Subjects:", len(grades))\n'
            'print("Best score:", max(grades.values()))\n'
        ),
    },
    "hint.l14t3": "The count is len(grades), the best score is max(grades.values()).",
    # --------------------------------------------------------------- lesson 15
    "lesson.l15": {
        "title": "Sets",
        "intro": (
            "A set stores only unique elements. Sets have operations:\n"
            "`&` - intersection (common elements), `-` - difference:\n\n"
            "```python\n"
            "a = {1, 2, 3}\n"
            "b = {2, 3, 4}\n"
            "print(a & b)  # {2, 3}\n"
            "print(a - b)  # {1}\n"
            "```\n\n"
            "To get a sorted list from a set, use `sorted(...)`."
        ),
    },
    "task.l15t1": {
        "title": "Unique languages",
        "statement": (
            "A list `langs` with duplicates is already created. Build a set\n"
            "from it and print the number of unique elements:\n\n"
            "```\n"
            "Unique: 3\n"
            "```"
        ),
        "tests": [{"stdout": "Unique: 3\n"}],
        "solution": (
            'langs = ["python", "js", "python", "c++", "js", "python"]\n'
            'print("Unique:", len(set(langs)))\n'
        ),
    },
    "hint.l15t1": "set(langs) removes duplicates, and len() counts the unique ones.",
    "task.l15t2": {
        "title": "Common students",
        "statement": (
            "Two sets are already created. Print two pieces of information:\n"
            "first the sorted list of common students (the intersection), then\n"
            "their count:\n\n"
            "```\n"
            "['Kolya', 'Vlad']\n"
            "Common: 2\n"
            "```"
        ),
        "tests": [{"stdout": "['Kolya', 'Vlad']\nCommon: 2\n"}],
        "solution": (
            'group_a = {"Kolya", "Vlad", "Sonya"}\n'
            'group_b = {"Vlad", "Kolya", "Boris"}\n'
            "common = group_a & group_b\n"
            "print(sorted(common))\n"
            'print("Common:", len(common))\n'
        ),
    },
    "hint.l15t2": ("The intersection of sets is first & second; sort it with sorted(...)."),
    "task.l15t3": {
        "title": "Only the first course",
        "statement": (
            "Two sets of topics are already created. Print the sorted list of\n"
            "topics that are only in `first` and missing from `second` (the\n"
            "set difference).\n\n"
            "Expected output:\n\n"
            "```\n"
            "['git']\n"
            "```"
        ),
        "tests": [{"stdout": "['git']\n"}],
        "solution": (
            'first = {"python", "git", "sql"}\n'
            'second = {"python", "sql", "docker"}\n'
            "print(sorted(first - second))\n"
        ),
    },
    "hint.l15t3": "The set difference is first - second; sort the result.",
    # --------------------------------------------------------------- lesson 16
    "lesson.l16": {
        "title": "Functions",
        "intro": (
            "A function is a named block of code that can be called many\n"
            "times. The `return` statement gives back a result:\n\n"
            "```python\n"
            "def double(x):\n"
            "    return x * 2\n"
            "\n"
            "print(double(5))  # 10\n"
            "```\n\n"
            "In this lesson's tasks the tests call your function themselves -\n"
            "no `print` command is needed inside."
        ),
    },
    "task.l16t1": {
        "title": "Greeting function",
        "statement": (
            "Implement a function `greet(name)` that returns a greeting\n"
            "string:\n\n"
            "```python\n"
            'greet("Grisha")  # "Hi, Grisha!"\n'
            'greet("Kolya")  # "Hi, Kolya!"\n'
            "```"
        ),
        "tests": [
            {"args": ["Grisha"], "expected": "Hi, Grisha!"},
            {"args": ["Kolya"], "expected": "Hi, Kolya!"},
        ],
        "solution": 'def greet(name):\n    return f"Hi, {name}!"\n',
    },
    "hint.l16t1": ('Inside the function return f"Hi, {name}!" - exactly return, not print.'),
    "task.l16t2": {
        "title": "Rectangle area",
        "statement": (
            "Implement a function `area(width, height)` that returns the area\n"
            "of a rectangle.\n\n"
            "```python\n"
            "area(3, 4)   # 12\n"
            "area(5, 5)   # 25\n"
            "```"
        ),
        "tests": [
            {"args": [3, 4], "expected": 12},
            {"args": [5, 5], "expected": 25},
            {"args": [2, 10], "expected": 20},
        ],
        "solution": "def area(width, height):\n    return width * height\n",
    },
    "hint.l16t2": "One line: return width * height.",
    "task.l16t3": {
        "title": "Even number?",
        "statement": (
            "Implement a function `is_even(n)` that returns `True` if the\n"
            "number is even and `False` otherwise.\n\n"
            "```python\n"
            "is_even(4)  # True\n"
            "is_even(7)  # False\n"
            "```"
        ),
        "tests": [
            {"args": [4], "expected": True},
            {"args": [7], "expected": False},
            {"args": [0], "expected": True},
        ],
        "solution": "def is_even(n):\n    return n % 2 == 0\n",
    },
    "hint.l16t3": ("The expression n % 2 == 0 is already True or False - just return it."),
    # --------------------------------------------------------------- lesson 17
    "lesson.l17": {
        "title": "Arguments and return",
        "intro": (
            "An argument can have a default value - then it can be omitted\n"
            "when calling:\n\n"
            "```python\n"
            "def power(n, p=2):\n"
            "    return n ** p\n"
            "\n"
            "power(3)      # 9\n"
            "power(3, 3)   # 27\n"
            "```\n\n"
            "A function without `return` gives back `None`. A good function\n"
            "solves one problem and returns the result via `return`."
        ),
    },
    "task.l17t1": {
        "title": "Default power",
        "statement": (
            "Implement a function `power(n, p=2)` that returns `n` raised to\n"
            "the power `p`. If the power is not passed - we square it.\n\n"
            "```python\n"
            "power(3)      # 9\n"
            "power(3, 3)   # 27\n"
            "```"
        ),
        "tests": [
            {"args": [3], "expected": 9},
            {"args": [3, 3], "expected": 27},
            {"args": [5], "expected": 25},
        ],
        "solution": "def power(n, p=2):\n    return n ** p\n",
    },
    "hint.l17t1": (
        "The default value is written right in the parameter: def power(n, p=2), then n ** p."
    ),
    "task.l17t2": {
        "title": "Average grade",
        "statement": (
            "Implement a function `average(grades)` that returns the\n"
            "arithmetic mean of the list's numbers. For an empty list return\n"
            "`0`.\n\n"
            "```python\n"
            "average([5, 4, 5])  # 4.666...\n"
            "average([])         # 0\n"
            "```"
        ),
        "tests": [
            {"args": [[5, 4, 5]], "expected": 4.666666666666667},
            {"args": [[4]], "expected": 4.0},
            {"args": [[]], "expected": 0},
        ],
        "solution": (
            "def average(grades):\n"
            "    if not grades:\n"
            "        return 0\n"
            "    return sum(grades) / len(grades)\n"
        ),
    },
    "hint.l17t2": ("First check the empty list (return 0), then return sum(grades) / len(grades)."),
    "task.l17t3": {
        "title": "Biggest without max",
        "statement": (
            "Implement a function `biggest(nums)` that returns the largest\n"
            "number of the list **without using** the built-in `max` function.\n"
            "For an empty list return `None`.\n\n"
            "```python\n"
            "biggest([3, 9, 5])  # 9\n"
            "biggest([])         # None\n"
            "```"
        ),
        "tests": [
            {"args": [[3, 9, 5]], "expected": 9},
            {"args": [[-1, -7]], "expected": -1},
            {"args": [[]], "expected": None},
        ],
        "solution": (
            "def biggest(nums):\n"
            "    if not nums:\n"
            "        return None\n"
            "    best = nums[0]\n"
            "    for x in nums:\n"
            "        if x > best:\n"
            "            best = x\n"
            "    return best\n"
        ),
    },
    "hint.l17t3": (
        "Keep the current maximum in a variable and compare each element; an empty list gives None."
    ),
    # --------------------------------------------------------------- lesson 18
    "lesson.l18": {
        "title": "Lambdas and list comprehensions",
        "intro": (
            "A lambda is a short one-line function. It is often passed to\n"
            "`sorted` as the `key` parameter:\n\n"
            "```python\n"
            'words = ["bb", "a", "ccc"]\n'
            "print(sorted(words, key=len))  # ['a', 'bb', 'ccc']\n"
            "```\n\n"
            "A list comprehension builds a new list from another one's\n"
            "elements:\n\n"
            "```python\n"
            "squares = [x ** 2 for x in range(3)]  # [0, 1, 4]\n"
            "```"
        ),
    },
    "task.l18t1": {
        "title": "Sort by length",
        "statement": (
            "Implement a function `sort_by_len(words)` that returns a new list\n"
            "of words from shortest to longest. Words of equal length keep\n"
            "their original order.\n\n"
            "```python\n"
            'sort_by_len(["js", "python", "c", "go"])\n'
            "# ['c', 'js', 'go', 'python']\n"
            "```"
        ),
        "tests": [
            {
                "args": [["js", "python", "c", "go"]],
                "expected": ["c", "js", "go", "python"],
            },
            {"args": [["abc", "de"]], "expected": ["de", "abc"]},
        ],
        "solution": "def sort_by_len(words):\n    return sorted(words, key=len)\n",
    },
    "hint.l18t1": ("sorted(words, key=len) sorts by length and keeps the order of equal ones."),
    "task.l18t2": {
        "title": "Squares of numbers",
        "statement": (
            "Implement a function `squares(nums)` that returns the list of\n"
            "squares of the original list's numbers.\n\n"
            "```python\n"
            "squares([1, 2, 3])  # [1, 4, 9]\n"
            "squares([])         # []\n"
            "```"
        ),
        "tests": [
            {"args": [[1, 2, 3]], "expected": [1, 4, 9]},
            {"args": [[]], "expected": []},
            {"args": [[-2, 5]], "expected": [4, 25]},
        ],
        "solution": "def squares(nums):\n    return [x ** 2 for x in nums]\n",
    },
    "hint.l18t2": "A list comprehension: [x ** 2 for x in nums].",
    "task.l18t3": {
        "title": "Long words",
        "statement": (
            "Implement a function `long_words(words, n)` that returns the list\n"
            "of words whose length is **strictly greater** than `n`. The order\n"
            "is preserved.\n\n"
            "```python\n"
            'long_words(["py", "code", "maestro"], 3)\n'
            "# ['code', 'maestro']\n"
            "```"
        ),
        "tests": [
            {
                "args": [["py", "code", "maestro"], 3],
                "expected": ["code", "maestro"],
            },
            {"args": [["a"], 0], "expected": ["a"]},
            {"args": [[], 1], "expected": []},
        ],
        "solution": ("def long_words(words, n):\n    return [w for w in words if len(w) > n]\n"),
    },
    "hint.l18t3": "A comprehension with a condition: [w for w in words if len(w) > n].",
    # --------------------------------------------------------------- lesson 19
    "lesson.l19": {
        "title": "Modules and import",
        "intro": (
            "A module is a library of ready-made functions. It is connected\n"
            "with the `import` command:\n\n"
            "```python\n"
            "import math\n"
            "print(math.sqrt(9))  # 3.0\n"
            "print(math.pi)       # 3.14159...\n"
            "```\n\n"
            "The `random` module can generate random numbers. The function\n"
            '`random.seed(n)` turns on "predictable randomness": after it,\n'
            "`random.randint(a, b)` always gives the same number for the same\n"
            "`n` - handy for tests."
        ),
    },
    "task.l19t1": {
        "title": "Hypotenuse",
        "statement": (
            "Implement a function `hypotenuse(a, b)` that returns the length\n"
            "of the hypotenuse by the Pythagorean theorem. Use `math.sqrt`.\n\n"
            "```python\n"
            "hypotenuse(3, 4)  # 5.0\n"
            "```"
        ),
        "tests": [
            {"args": [3, 4], "expected": 5.0},
            {"args": [6, 8], "expected": 10.0},
            {"args": [1, 1], "expected": 1.4142135623730951},
        ],
        "solution": (
            "import math\n\n\ndef hypotenuse(a, b):\n    return math.sqrt(a ** 2 + b ** 2)\n"
        ),
    },
    "hint.l19t1": "Import math and return math.sqrt(a ** 2 + b ** 2).",
    "task.l19t2": {
        "title": "Circle area",
        "statement": (
            "Implement a function `circle_area(r)` that returns the area of a\n"
            "circle of radius `r` by the formula `pi * r ** 2`. Use `math.pi`.\n\n"
            "```python\n"
            "circle_area(1)  # 3.14159...\n"
            "```"
        ),
        "tests": [
            {"args": [1], "expected": 3.141592653589793},
            {"args": [2], "expected": 12.566370614359172},
            {"args": [0], "expected": 0.0},
        ],
        "solution": ("import math\n\n\ndef circle_area(r):\n    return math.pi * r ** 2\n"),
    },
    "hint.l19t2": "The formula is math.pi * r ** 2.",
    "task.l19t3": {
        "title": "A predictable die",
        "statement": (
            'Implement a function `roll(seed)` that "rolls a die": first it\n'
            "sets the seed via `random.seed(seed)`, then returns\n"
            "`random.randint(1, 6)`.\n\n"
            "```python\n"
            "roll(1)  # 2 - always the same\n"
            "```"
        ),
        "tests": [
            {"args": [1], "expected": 2},
            {"args": [42], "expected": 6},
            {"args": [7], "expected": 3},
        ],
        "solution": (
            "import random\n"
            "\n"
            "\n"
            "def roll(seed):\n"
            "    random.seed(seed)\n"
            "    return random.randint(1, 6)\n"
        ),
    },
    "hint.l19t3": ("First random.seed(seed), then random.randint(1, 6) - the order matters."),
    # --------------------------------------------------------------- lesson 20
    "lesson.l20": {
        "title": "Error handling: try / except",
        "intro": (
            "Runtime errors can be caught so the program does not crash:\n\n"
            "```python\n"
            "try:\n"
            "    x = 10 / 0\n"
            "except ZeroDivisionError:\n"
            '    print("You cannot divide by zero")\n'
            "```\n\n"
            "Typical errors: `ZeroDivisionError` - division by zero,\n"
            "`ValueError` - a bad value, `IndexError` - index outside the\n"
            "list, `FileNotFoundError` - file not found."
        ),
    },
    "task.l20t1": {
        "title": "Safe division",
        "statement": (
            "Implement a function `safe_divide(a, b)` that returns `a / b`,\n"
            "and on division by zero returns `None` (without crashing).\n\n"
            "```python\n"
            "safe_divide(10, 2)  # 5.0\n"
            "safe_divide(1, 0)   # None\n"
            "```"
        ),
        "tests": [
            {"args": [10, 2], "expected": 5.0},
            {"args": [1, 0], "expected": None},
            {"args": [-9, 3], "expected": -3.0},
        ],
        "solution": (
            "def safe_divide(a, b):\n"
            "    try:\n"
            "        return a / b\n"
            "    except ZeroDivisionError:\n"
            "        return None\n"
        ),
    },
    "hint.l20t1": ("Wrap the division in try, and in except ZeroDivisionError return None."),
    "task.l20t2": {
        "title": "String to number",
        "statement": (
            "Implement a function `to_int(text)` that returns the number from\n"
            "a string, and for text that cannot become an integer returns\n"
            "`None`.\n\n"
            "```python\n"
            'to_int("42")    # 42\n'
            'to_int("abc")   # None\n'
            'to_int("3.14")  # None\n'
            "```"
        ),
        "tests": [
            {"args": ["42"], "expected": 42},
            {"args": ["abc"], "expected": None},
            {"args": ["3.14"], "expected": None},
        ],
        "solution": (
            "def to_int(text):\n"
            "    try:\n"
            "        return int(text)\n"
            "    except ValueError:\n"
            "        return None\n"
        ),
    },
    "hint.l20t2": "try: return int(text) - except ValueError: return None.",
    "task.l20t3": {
        "title": "Getting an item by index",
        "statement": (
            "Implement a function `get_item(items, index)` that returns the\n"
            "list element at the index, and for a bad index returns `None`.\n\n"
            "```python\n"
            "get_item([1, 2, 3], 1)   # 2\n"
            "get_item([1, 2, 3], 10)  # None\n"
            "```"
        ),
        "tests": [
            {"args": [[1, 2, 3], 1], "expected": 2},
            {"args": [[1, 2, 3], 10], "expected": None},
            {"args": [[], 0], "expected": None},
        ],
        "solution": (
            "def get_item(items, index):\n"
            "    try:\n"
            "        return items[index]\n"
            "    except IndexError:\n"
            "        return None\n"
        ),
    },
    "hint.l20t3": "Catch IndexError when accessing items[index].",
    # --------------------------------------------------------------- lesson 21
    "lesson.l21": {
        "title": "Files",
        "intro": (
            "Working with a file is built around the `open` command. The\n"
            "`with` construct closes the file automatically:\n\n"
            "```python\n"
            'with open("notes.txt", "w", encoding="utf-8") as f:\n'
            '    f.write("first line\\n")\n'
            "\n"
            'with open("notes.txt", "r", encoding="utf-8") as f:\n'
            "    content = f.read()\n"
            "```\n\n"
            'Modes: `"w"` - write (from scratch), `"r"` - read, `"a"` -\n'
            'append to the end. Always specify `encoding="utf-8"` - then the\n'
            "text will be correct on any computer."
        ),
    },
    "task.l21t1": {
        "title": "A notebook",
        "statement": (
            "Implement a function `save_notes(path, lines)` that writes a list\n"
            "of lines to a file (each on its own line, that is with a `\\n` at\n"
            "the end), then returns the file content as a string.\n\n"
            "```python\n"
            'save_notes("notes.txt", ["first", "second"])\n'
            "# 'first\\nsecond\\n'\n"
            'save_notes("empty.txt", [])\n'
            "# ''\n"
            "```"
        ),
        "tests": [
            {
                "args": ["notes.txt", ["first", "second"]],
                "expected": "first\nsecond\n",
            },
            {"args": ["empty.txt", []], "expected": ""},
        ],
        "solution": (
            "def save_notes(path, lines):\n"
            '    with open(path, "w", encoding="utf-8") as f:\n'
            "        for line in lines:\n"
            '            f.write(line + "\\n")\n'
            '    with open(path, "r", encoding="utf-8") as f:\n'
            "        return f.read()\n"
        ),
    },
    "hint.l21t1": (
        'Open the file in "w" mode, write each line with "\\n", then read the '
        "file again and return its content."
    ),
    "task.l21t2": {
        "title": "Reading a file",
        "statement": (
            "Implement a function `read_all(path)` that returns the file\n"
            "content as a string, and if the file does not exist - `None`\n"
            "(catch `FileNotFoundError`).\n\n"
            "```python\n"
            "read_all(\"note.txt\")     # 'Hi\\n'\n"
            'read_all("no-such.txt")  # None\n'
            "```\n\n"
            "The tests themselves create the file `note.txt` before checking."
        ),
        "tests": [
            {
                "setup_write": ["note.txt", "Hi\n"],
                "args": ["note.txt"],
                "expected": "Hi\n",
            },
            {"args": ["no-such.txt"], "expected": None},
        ],
        "solution": (
            "def read_all(path):\n"
            "    try:\n"
            '        with open(path, "r", encoding="utf-8") as f:\n'
            "            return f.read()\n"
            "    except FileNotFoundError:\n"
            "        return None\n"
        ),
    },
    "hint.l21t2": "try: open and read - except FileNotFoundError: return None.",
    "task.l21t3": {
        "title": "Line counter",
        "statement": (
            "Implement a function `count_lines(path)` that returns the number\n"
            "of **non-empty** lines in a file (a line is non-empty if it has\n"
            "characters other than spaces). If the file is missing - return\n"
            "`0`.\n\n"
            "```python\n"
            'count_lines("data.txt")    # 3\n'
            'count_lines("empty.txt")   # 0\n'
            'count_lines("no-such.txt") # 0\n'
            "```"
        ),
        "tests": [
            {
                "setup_write": ["data.txt", "a\nb\nc\n"],
                "args": ["data.txt"],
                "expected": 3,
            },
            {
                "setup_write": ["empty.txt", "\n \n\n"],
                "args": ["empty.txt"],
                "expected": 0,
            },
            {"args": ["no-such.txt"], "expected": 0},
        ],
        "solution": (
            "def count_lines(path):\n"
            "    try:\n"
            '        with open(path, "r", encoding="utf-8") as f:\n'
            "            return len(\n"
            "                [l for l in f.read().splitlines() if l.strip()]\n"
            "            )\n"
            "    except FileNotFoundError:\n"
            "        return 0\n"
        ),
    },
    "hint.l21t3": (
        "Split the content into lines and count those where line.strip() is non-empty; no file - 0."
    ),
    # --------------------------------------------------------------- lesson 22
    "lesson.l22": {
        "title": "Classes and objects",
        "intro": (
            "A class is a template from which objects are created. Inside a\n"
            "class you describe the `__init__` method (what happens when an\n"
            "object is created) and ordinary methods. The first parameter of\n"
            "every method is `self` - the object itself:\n\n"
            "```python\n"
            "class Counter:\n"
            "    def __init__(self, start):\n"
            "        self.value = start\n"
            "\n"
            "    def increment(self):\n"
            "        self.value += 1\n"
            "        return self.value\n"
            "\n"
            "c = Counter(5)\n"
            "print(c.increment())  # 6\n"
            "```\n\n"
            "The tests create objects and call methods themselves."
        ),
    },
    "task.l22t1": {
        "title": "The Dog class",
        "statement": (
            "Create a class `Dog`:\n\n"
            "- `__init__` takes a name and stores it in the attribute `name`;\n"
            "- the method `bark()` returns a string like\n"
            "  `Woof! My name is Rex`.\n\n"
            "```python\n"
            'dog = Dog("Rex")\n'
            "dog.bark()  # 'Woof! My name is Rex'\n"
            "```"
        ),
        "tests": [
            {
                "construct": ["Rex"],
                "method": "bark",
                "args": [],
                "expected": "Woof! My name is Rex",
            },
            {
                "construct": ["Jack"],
                "method": "bark",
                "args": [],
                "expected": "Woof! My name is Jack",
            },
        ],
        "solution": (
            "class Dog:\n"
            "    def __init__(self, name):\n"
            "        self.name = name\n"
            "\n"
            "    def bark(self):\n"
            '        return f"Woof! My name is {self.name}"\n'
        ),
    },
    "hint.l22t1": (
        'In __init__ store self.name = name; in bark return f"Woof! My name is {self.name}".'
    ),
    "task.l22t2": {
        "title": "A counter",
        "statement": (
            "Create a class `Counter`:\n\n"
            "- `__init__` takes a start value and stores it in the attribute\n"
            "  `value`;\n"
            "- the method `increment()` increases `value` by 1 and returns the\n"
            "  new value.\n\n"
            "```python\n"
            "c = Counter(5)\n"
            "c.increment()  # 6\n"
            "```"
        ),
        "tests": [
            {"construct": [5], "method": "increment", "args": [], "expected": 6},
            {"construct": [0], "method": "increment", "args": [], "expected": 1},
        ],
        "solution": (
            "class Counter:\n"
            "    def __init__(self, start):\n"
            "        self.value = start\n"
            "\n"
            "    def increment(self):\n"
            "        self.value += 1\n"
            "        return self.value\n"
        ),
    },
    "hint.l22t2": "In increment increase self.value by 1 and return it.",
    "task.l22t3": {
        "title": "A rectangle",
        "statement": (
            "Create a class `Rect` (rectangle):\n\n"
            "- `__init__` takes the sides `width` and `height`;\n"
            "- the method `area()` returns the area;\n"
            "- the method `perimeter()` returns the perimeter.\n\n"
            "```python\n"
            "r = Rect(3, 4)\n"
            "r.area()       # 12\n"
            "r.perimeter()  # 14\n"
            "```"
        ),
        "tests": [
            {"construct": [3, 4], "method": "area", "args": [], "expected": 12},
            {
                "construct": [3, 4],
                "method": "perimeter",
                "args": [],
                "expected": 14,
            },
            {"construct": [5, 5], "method": "area", "args": [], "expected": 25},
        ],
        "solution": (
            "class Rect:\n"
            "    def __init__(self, width, height):\n"
            "        self.width = width\n"
            "        self.height = height\n"
            "\n"
            "    def area(self):\n"
            "        return self.width * self.height\n"
            "\n"
            "    def perimeter(self):\n"
            "        return 2 * (self.width + self.height)\n"
        ),
    },
    "hint.l22t3": "area is width * height, perimeter is 2 * (width + height).",
    # --------------------------------------------------------------- lesson 23
    "lesson.l23": {
        "title": "Inheritance and __str__",
        "intro": (
            "Inheritance lets you create a class from another one: the child\n"
            "class gets all the parent's methods and can override them:\n\n"
            "```python\n"
            "class Animal:\n"
            "    def speak(self):\n"
            '        return "..."\n'
            "\n"
            "class Dog(Animal):\n"
            "    def speak(self):  # overriding the method\n"
            '        return "Woof"\n'
            "```\n\n"
            "The `__str__` method defines how an object turns into a string:\n"
            "`print(obj)` calls exactly it."
        ),
    },
    "task.l23t1": {
        "title": "Animals",
        "statement": (
            "Create two classes:\n\n"
            '- `Animal` with a method `speak()` returning the string `"..."`\n'
            "  and a method `info()` returning the string `I am an animal`;\n"
            "- `Dog`, inheriting from `Animal`, whose `speak()` returns `Woof`\n"
            "  (and `info()` comes by inheritance).\n\n"
            "```python\n"
            "Dog().speak()  # 'Woof'\n"
            "Dog().info()   # 'I am an animal'\n"
            "```"
        ),
        "tests": [
            {"construct": [], "method": "speak", "args": [], "expected": "Woof"},
            {
                "construct": [],
                "method": "info",
                "args": [],
                "expected": "I am an animal",
            },
        ],
        "solution": (
            "class Animal:\n"
            "    def speak(self):\n"
            '        return "..."\n'
            "\n"
            "    def info(self):\n"
            '        return "I am an animal"\n'
            "\n"
            "\n"
            "class Dog(Animal):\n"
            "    def speak(self):\n"
            '        return "Woof"\n'
        ),
    },
    "hint.l23t1": "class Dog(Animal) inherits info(); override only speak.",
    "task.l23t2": {
        "title": "A bank account",
        "statement": (
            "Create a class `Account`:\n\n"
            "- `__init__` takes a starting `balance`;\n"
            "- the method `deposit(amount)` adds to the balance and returns\n"
            "  the new balance;\n"
            "- the method `withdraw(amount)` withdraws money if there is\n"
            "  enough (returns `True`), otherwise changes nothing and returns\n"
            "  `False`.\n\n"
            "```python\n"
            "acc = Account(100)\n"
            "acc.deposit(50)    # 150\n"
            "acc.withdraw(150)  # False\n"
            "```"
        ),
        "tests": [
            {
                "construct": [100],
                "method": "deposit",
                "args": [50],
                "expected": 150,
            },
            {
                "construct": [100],
                "method": "withdraw",
                "args": [150],
                "expected": False,
            },
            {
                "construct": [100],
                "method": "withdraw",
                "args": [80],
                "expected": True,
            },
            {
                "construct": [0],
                "method": "withdraw",
                "args": [10],
                "expected": False,
            },
        ],
        "solution": (
            "class Account:\n"
            "    def __init__(self, balance):\n"
            "        self.balance = balance\n"
            "\n"
            "    def deposit(self, amount):\n"
            "        self.balance += amount\n"
            "        return self.balance\n"
            "\n"
            "    def withdraw(self, amount):\n"
            "        if amount <= self.balance:\n"
            "            self.balance -= amount\n"
            "            return True\n"
            "        return False\n"
        ),
    },
    "hint.l23t2": (
        "In withdraw compare amount <= self.balance: withdraw the money and "
        "return True, otherwise False."
    ),
    "task.l23t3": {
        "title": "A point with __str__",
        "statement": (
            "Create a class `Point`:\n\n"
            "- `__init__` takes the coordinates `x` and `y`;\n"
            "- the method `__str__` returns a string like `(3, 5)`.\n\n"
            "```python\n"
            "p = Point(3, 5)\n"
            "str(p)  # '(3, 5)'\n"
            "```"
        ),
        "tests": [
            {"construct": [3, 5], "stringify": True, "expected": "(3, 5)"},
            {"construct": [0, 0], "stringify": True, "expected": "(0, 0)"},
        ],
        "solution": (
            "class Point:\n"
            "    def __init__(self, x, y):\n"
            "        self.x = x\n"
            "        self.y = y\n"
            "\n"
            "    def __str__(self):\n"
            '        return f"({self.x}, {self.y})"\n'
        ),
    },
    "hint.l23t3": 'The method __str__ returns f"({self.x}, {self.y})".',
    # --------------------------------------------------------------- lesson 24
    "lesson.l24": {
        "title": "Combining what we know",
        "intro": (
            "Let's take three classic tasks where everything we have learned\n"
            "works together: dicts, loops, conditions and lists. In real\n"
            "programs such techniques appear constantly - from counting\n"
            "statistics to data processing. Do not rush to read the\n"
            "statements - try them yourself first."
        ),
    },
    "task.l24t1": {
        "title": "Word frequency dict",
        "statement": (
            "Implement a function `word_counts(text)` that returns a dict:\n"
            "word - number of occurrences. The separator is spaces, case does\n"
            "not matter (bring the words to lowercase).\n\n"
            "```python\n"
            "word_counts(\"cat dog cat\")  # {'cat': 2, 'dog': 1}\n"
            'word_counts("")             # {}\n'
            "```"
        ),
        "tests": [
            {"args": ["cat dog cat"], "expected": {"cat": 2, "dog": 1}},
            {"args": [""], "expected": {}},
            {"args": ["Py Python py"], "expected": {"py": 2, "python": 1}},
        ],
        "solution": (
            "def word_counts(text):\n"
            "    counts = {}\n"
            "    for word in text.lower().split():\n"
            "        counts[word] = counts.get(word, 0) + 1\n"
            "    return counts\n"
        ),
    },
    "hint.l24t1": ("text.lower().split(), then counts.get(word, 0) + 1 for every word."),
    "task.l24t2": {
        "title": "Unique in order",
        "statement": (
            "Implement a function `unique_in_order(items)` that returns the\n"
            "list of unique elements in the order of their first appearance.\n\n"
            "```python\n"
            "unique_in_order([1, 2, 2, 3, 1])   # [1, 2, 3]\n"
            'unique_in_order(["a", "a", "b"])  # [\'a\', \'b\']\n'
            "unique_in_order([])                # []\n"
            "```"
        ),
        "tests": [
            {"args": [[1, 2, 2, 3, 1]], "expected": [1, 2, 3]},
            {"args": [["a", "a", "b"]], "expected": ["a", "b"]},
            {"args": [[]], "expected": []},
        ],
        "solution": (
            "def unique_in_order(items):\n"
            "    seen = []\n"
            "    for item in items:\n"
            "        if item not in seen:\n"
            "            seen.append(item)\n"
            "    return seen\n"
        ),
    },
    "hint.l24t2": ("Collect into a new list and add only if item not in seen."),
    "task.l24t3": {
        "title": "FizzBuzz",
        "statement": (
            "Implement a function `fizzbuzz(n)` that returns a list of strings\n"
            'for numbers from `1` to `n`: multiples of three are `"Fizz"`,\n'
            'multiples of five are `"Buzz"`, multiples of both three and five\n'
            'are `"FizzBuzz"`, the rest - the number as a string.\n\n'
            "```python\n"
            "fizzbuzz(5)  # ['1', '2', 'Fizz', '4', 'Buzz']\n"
            "```"
        ),
        "tests": [
            {"args": [5], "expected": ["1", "2", "Fizz", "4", "Buzz"]},
            {
                "args": [15],
                "expected": [
                    "1",
                    "2",
                    "Fizz",
                    "4",
                    "Buzz",
                    "Fizz",
                    "7",
                    "8",
                    "Fizz",
                    "Buzz",
                    "11",
                    "Fizz",
                    "13",
                    "14",
                    "FizzBuzz",
                ],
            },
        ],
        "solution": (
            "def fizzbuzz(n):\n"
            "    result = []\n"
            "    for i in range(1, n + 1):\n"
            "        if i % 15 == 0:\n"
            '            result.append("FizzBuzz")\n'
            "        elif i % 3 == 0:\n"
            '            result.append("Fizz")\n'
            "        elif i % 5 == 0:\n"
            '            result.append("Buzz")\n'
            "        else:\n"
            "            result.append(str(i))\n"
            "    return result\n"
        ),
    },
    "hint.l24t3": ("First check divisibility by 15, then by 3, then by 5 - the order matters."),
    # --------------------------------------------------------------- lesson 25
    "lesson.l25": {
        "title": "Final project: a class gradebook",
        "intro": (
            'The final lesson is the mini-project "a class gradebook". It has\n'
            "everything in it: dicts, lists, functions, averages and sorting.\n\n"
            "A gradebook is a dict like:\n\n"
            "```python\n"
            "journal = {\n"
            '    "Boris": [5, 4, 5],\n'
            '    "Vera": [3, 4, 3],\n'
            "}\n"
            "```\n\n"
            "The key is the student's name, the value is the list of their\n"
            "grades."
        ),
    },
    "task.l25t1": {
        "title": "Average grade",
        "statement": (
            "Implement a function `average_grade(grades)` that returns the\n"
            "arithmetic mean of a list of grades, **rounded to one decimal\n"
            "place** (`round(x, 1)`).\n\n"
            "```python\n"
            "average_grade([5, 4, 5])  # 4.7\n"
            "average_grade([3, 4])     # 3.5\n"
            "```"
        ),
        "tests": [
            {"args": [[5, 4, 5]], "expected": 4.7},
            {"args": [[3, 4]], "expected": 3.5},
            {"args": [[5]], "expected": 5.0},
        ],
        "solution": (
            "def average_grade(grades):\n    return round(sum(grades) / len(grades), 1)\n"
        ),
    },
    "hint.l25t1": "round(sum(grades) / len(grades), 1).",
    "task.l25t2": {
        "title": "The best student",
        "statement": (
            "Implement a function `best_student(journal)` that returns the\n"
            "name of the student with the highest average grade. With equal\n"
            "averages return the student who appears in the gradebook earlier.\n\n"
            "```python\n"
            'best_student({"Grisha": [5, 5, 4], "Kolya": [3, 3, 4]})  # \'Grisha\'\n'
            "```"
        ),
        "tests": [
            {
                "args": [{"Grisha": [5, 5, 4], "Kolya": [3, 3, 4]}],
                "expected": "Grisha",
            },
            {
                "args": [{"Grisha": [4], "Kolya": [4], "Boris": [3]}],
                "expected": "Grisha",
            },
            {"args": [{"Olya": [5], "Nick": [4]}], "expected": "Olya"},
        ],
        "solution": (
            "def best_student(journal):\n"
            "    best_name = None\n"
            "    best_avg = -1\n"
            "    for name, grades in journal.items():\n"
            "        avg = sum(grades) / len(grades)\n"
            "        if avg > best_avg:\n"
            "            best_avg = avg\n"
            "            best_name = name\n"
            "    return best_name\n"
        ),
    },
    "hint.l25t2": ("Iterate over journal.items() and keep the best name and average in variables."),
    "task.l25t3": {
        "title": "A report for the teacher",
        "statement": (
            "Implement a function `report(journal)` that returns a list of\n"
            "strings like `Boris: 4.5` - one line per student, sorted by name\n"
            "(alphabetical order). Round the average grade to one decimal\n"
            "place.\n\n"
            "```python\n"
            'report({"Boris": [5, 4], "Grisha": [3, 4]})\n'
            "# ['Boris: 4.5', 'Grisha: 3.5']\n"
            "```"
        ),
        "tests": [
            {
                "args": [{"Boris": [5, 4], "Grisha": [3, 4]}],
                "expected": ["Boris: 4.5", "Grisha: 3.5"],
            },
            {"args": [{"Vlad": [5, 5]}], "expected": ["Vlad: 5.0"]},
        ],
        "solution": (
            "def report(journal):\n"
            "    result = []\n"
            "    for name in sorted(journal):\n"
            "        avg = round(sum(journal[name]) / len(journal[name]), 1)\n"
            '        result.append(f"{name}: {avg}")\n'
            "    return result\n"
        ),
    },
    "hint.l25t3": ('Go over sorted(journal) and add f"{name}: {avg}" rounded to 1 decimal place.'),
    # ---------------------------------------------------------------- lesson 26
    "lesson.l26": {
        "title": "Database: first tables",
        "intro": (
            "SQL is the language of talking to databases. A database stores\n"
            "records in tables, similar to Excel sheets: a row is a record,\n"
            "a column is a field (for example, a name or a grade).\n\n"
            "Python has the `sqlite3` module - a whole database inside the\n"
            "program, with no servers to install:\n\n"
            "```python\n"
            "import sqlite3\n"
            "\n"
            'conn = sqlite3.connect(":memory:")  # a database right in memory\n'
            'cur = conn.cursor()                 # the "hands" for SQL commands\n'
            'cur.execute("CREATE TABLE students (name TEXT, grade INTEGER)")\n'
            'cur.execute("INSERT INTO students VALUES (?, ?)", ("Boris", 5))\n'
            "conn.commit()                       # save the changes\n"
            "```\n\n"
            "The `?` signs are value placeholders: the database substitutes\n"
            "the data itself, safely, without gluing strings together. The\n"
            "`:memory:` database lives until the end of the function's work,\n"
            "so every call starts with a clean table."
        ),
    },
    "task.l26t1": {
        "title": "Creating a table",
        "statement": (
            "Implement a function `create_table(rows)` that:\n\n"
            "- creates an in-memory database and a table\n"
            "  `students (name TEXT, grade INTEGER)`;\n"
            "- inserts all records from the list `rows` (pairs of\n"
            '  "name, grade");\n'
            "- returns the number of records in the table.\n\n"
            "```python\n"
            'create_table([["Grisha", 5], ["Boris", 4]])  # 2\n'
            "create_table([])                           # 0\n"
            "```\n\n"
            "The number of records is easy to get with the query\n"
            "`SELECT COUNT(*) FROM students`."
        ),
        "tests": [
            {"args": [[["Grisha", 5], ["Boris", 4]]], "expected": 2},
            {"args": [[]], "expected": 0},
            {"args": [[["Sonya", 5], ["Vlad", 3], ["Ilya", 4]]], "expected": 3},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def create_table(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT COUNT(*) FROM students")\n'
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l26t1": (
        'sqlite3.connect(":memory:"), CREATE TABLE, INSERT via executemany with ?, '
        "commit, then SELECT COUNT(*)."
    ),
    "task.l26t2": {
        "title": "Finding a grade with WHERE",
        "statement": (
            "Implement a function `find_grade(rows, name)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records from\n"
            "`rows` and return the grade of the student named `name`. If that\n"
            "name is not in the table - return `None`.\n\n"
            "```python\n"
            'find_grade([["Kolya", 5], ["Sonya", 4]], "Sonya")  # 4\n'
            'find_grade([["Kolya", 5]], "Vera")                  # None\n'
            "```\n\n"
            "You will need `WHERE name = ?` and the `fetchone()` method, which\n"
            "returns the first found row or `None`."
        ),
        "tests": [
            {"args": [[["Kolya", 5], ["Sonya", 4]], "Sonya"], "expected": 4},
            {"args": [[["Kolya", 5]], "Vera"], "expected": None},
            {"args": [[["Ilya", 3]], "Ilya"], "expected": 3},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def find_grade(rows, name):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT grade FROM students WHERE name = ?", (name,)\n'
            "    )\n"
            "    row = cur.fetchone()\n"
            "    return row[0] if row else None\n"
        ),
    },
    "hint.l26t2": ("SELECT grade ... WHERE name = ?; fetchone() returns a tuple or None."),
    "task.l26t3": {
        "title": "Names starting with a letter",
        "statement": (
            "Implement a function `names_starting(rows, letter)`: create a\n"
            "table `students (name TEXT, grade INTEGER)`, insert the records\n"
            "and return the list of names starting with the letter `letter`,\n"
            "sorted alphabetically.\n\n"
            "```python\n"
            'names_starting([["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V")\n'
            "# ['Vera', 'Vlad']\n"
            "```\n\n"
            "Build the pattern for `LIKE` from the letter and a percent sign:\n"
            '`letter + "%"` means "starts with this letter". The order is set\n'
            "by `ORDER BY name`."
        ),
        "tests": [
            {
                "args": [[["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"],
                "expected": ["Vera", "Vlad"],
            },
            {"args": [[["Vera", 5], ["Boris", 4]], "B"], "expected": ["Boris"]},
            {"args": [[["Vera", 5]], "K"], "expected": []},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def names_starting(rows, letter):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT name FROM students WHERE name LIKE ? ORDER BY name",\n'
            '        (letter + "%",),\n'
            "    )\n"
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l26t3": (
        'WHERE name LIKE ? with the pattern letter + "%" and ORDER BY name; the '
        "names are the first column of each row."
    ),
    "task.l26t4": {
        "title": "The most frequent grade",
        "statement": (
            "Implement a function `most_common_grade(rows)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records and\n"
            "return the grade that occurs most often. If frequencies are\n"
            "equal, return the smaller grade.\n\n"
            "```python\n"
            'most_common_grade([["Boris", 5], ["Ilya", 4], ["Sonya", 5]])  # 5\n'
            'most_common_grade([["Boris", 3], ["Ilya", 4]])                # 3\n'
            "```\n\n"
            "Group the rows by grade: `GROUP BY grade`, count each group with\n"
            "`COUNT(*)`, sort by frequency descending and by the grade itself\n"
            "ascending, then take the first row (`LIMIT 1`)."
        ),
        "tests": [
            {
                "args": [[["Boris", 5], ["Ilya", 4], ["Sonya", 5]]],
                "expected": 5,
            },
            {"args": [[["Boris", 3], ["Ilya", 4]]], "expected": 3},
            {
                "args": [[["Boris", 4], ["Ilya", 3], ["Sonya", 4], ["Kolya", 3]]],
                "expected": 3,
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def most_common_grade(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT grade FROM students "\n'
            '        "GROUP BY grade ORDER BY COUNT(*) DESC, grade ASC LIMIT 1"\n'
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l26t4": (
        "SELECT grade FROM students GROUP BY grade ORDER BY COUNT(*) DESC, grade ASC "
        "LIMIT 1 - the frequency goes in ORDER BY, and ASC gives the smaller grade "
        "on ties."
    ),
    "task.l26t5": {
        "title": "Sum of grades with SUM",
        "statement": (
            "Implement a function `sum_grades(rows)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records and\n"
            "return the sum of all grades.\n\n"
            "```python\n"
            'sum_grades([["Ilya", 5], ["Dasha", 4]])  # 9\n'
            "sum_grades([])                           # 0\n"
            "```\n\n"
            "The aggregate `SUM(grade)` adds up all the values of the column.\n"
            "Over an empty table it returns `NULL` (`None` in Python) -\n"
            "return that case as `0`."
        ),
        "tests": [
            {"args": [[["Ilya", 5], ["Dasha", 4]]], "expected": 9},
            {"args": [[["Ilya", 5], ["Dasha", 4], ["Sonya", 3]]], "expected": 12},
            {"args": [[]], "expected": 0},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def sum_grades(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT SUM(grade) FROM students")\n'
            "    value = cur.fetchone()[0]\n"
            "    if value is None:\n"
            "        return 0\n"
            "    return value\n"
        ),
    },
    "hint.l26t5": (
        "SUM(grade) over an empty table gives NULL (None in Python) - return that case as 0."
    ),
    "task.l26t6": {
        "title": "How many names start with a letter",
        "statement": (
            "Implement a function `count_names(rows, letter)`: create a\n"
            "table `students (name TEXT, grade INTEGER)`, insert the\n"
            "records and return the number of names starting with the\n"
            "letter `letter`.\n\n"
            "```python\n"
            'count_names([["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V")\n'
            "# 2\n"
            'count_names([["Anna", 5]], "B")  # 0\n'
            "```\n\n"
            'The pattern `letter + "%"` is substituted into `LIKE ?`, and\n'
            "`COUNT(*)` helps count the matching rows."
        ),
        "tests": [
            {
                "args": [[["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"],
                "expected": 2,
            },
            {"args": [[["Anna", 5]], "B"], "expected": 0},
            {"args": [[["Boris", 3], ["Vera", 4]], "B"], "expected": 1},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def count_names(rows, letter):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT COUNT(*) FROM students WHERE name LIKE ?",\n'
            '        (letter + "%",),\n'
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l26t6": (
        'SELECT COUNT(*) FROM students WHERE name LIKE ? with the pattern letter + "%".'
    ),
    # ---------------------------------------------------------------- lesson 27
    "lesson.l27": {
        "title": "Queries: sorting and aggregates",
        "intro": (
            'Data from a table can be fetched not only "as it lies" but also\n'
            "processed right in the query:\n\n"
            "- `ORDER BY grade DESC` - sort descending (`ASC` - ascending);\n"
            "- `LIMIT 5` - take only the first 5 rows of the result;\n"
            "- `COUNT(*)` - count rows;\n"
            "- `AVG(grade)` - the average of a column.\n\n"
            "```python\n"
            "cur.execute(\n"
            '    "SELECT name FROM students ORDER BY grade DESC LIMIT 3"\n'
            ")\n"
            "top3 = cur.fetchall()  # the three best students\n"
            "```\n\n"
            "Such calculations are done by the database itself - it is faster\n"
            "and shorter than computing in Python."
        ),
    },
    "task.l27t1": {
        "title": "The best students",
        "statement": (
            "Implement a function `top_names(rows, n)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records and\n"
            "return the list of names of the `n` best students - from the\n"
            "highest score to the lowest. If there are fewer than `n`\n"
            "students, return them all.\n\n"
            "```python\n"
            'top_names([["Vlad", 4], ["Sonya", 5], ["Vlad", 3]], 2)\n'
            "# ['Sonya', 'Vlad']\n"
            "```\n\n"
            "You need `ORDER BY grade DESC` and `LIMIT ?`."
        ),
        "tests": [
            {
                "args": [[["Vlad", 4], ["Sonya", 5], ["Vlad", 3]], 2],
                "expected": ["Sonya", "Vlad"],
            },
            {"args": [[["Vlad", 5]], 3], "expected": ["Vlad"]},
            {"args": [[["Vlad", 4], ["Sonya", 5]], 0], "expected": []},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def top_names(rows, n):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT name FROM students ORDER BY grade DESC LIMIT ?",\n'
            "        (n,),\n"
            "    )\n"
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l27t1": (
        "SELECT name FROM students ORDER BY grade DESC LIMIT ? - and collect the "
        "first columns of the rows."
    ),
    "task.l27t2": {
        "title": "Average score with AVG",
        "statement": (
            "Implement a function `average_grade(rows)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records and\n"
            "return the class average score, rounded to one decimal place\n"
            "(`round(x, 1)`). If the table is empty - return `0`.\n\n"
            "```python\n"
            'average_grade([["Anna", 5], ["Olya", 4]])  # 4.5\n'
            "average_grade([])                           # 0\n"
            "```\n\n"
            "Note: `AVG` over an empty table returns `NULL`, which becomes\n"
            "`None` in Python - this case must be handled."
        ),
        "tests": [
            {"args": [[["Anna", 5], ["Olya", 4]]], "expected": 4.5},
            {"args": [[["Anna", 5], ["Olya", 4], ["Ilya", 5]]], "expected": 4.7},
            {"args": [[]], "expected": 0},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def average_grade(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT AVG(grade) FROM students")\n'
            "    value = cur.fetchone()[0]\n"
            "    if value is None:\n"
            "        return 0\n"
            "    return round(value, 1)\n"
        ),
    },
    "hint.l27t2": (
        "AVG(grade) over an empty table gives NULL (None in Python) - return that case as 0."
    ),
    "task.l27t3": {
        "title": "Counting top students",
        "statement": (
            "Implement a function `count_above(rows, min_grade)`: create a\n"
            "table `students (name TEXT, grade INTEGER)`, insert the records\n"
            "and return the number of students whose score is not less than\n"
            "`min_grade`.\n\n"
            "```python\n"
            'count_above([["Vlad", 5], ["Dasha", 4], ["Kolya", 3]], 4)  # 2\n'
            'count_above([["Vlad", 2]], 5)                              # 0\n'
            "```\n\n"
            'The condition "not less" is written in SQL as `>=`, and `COUNT(*)`\n'
            "helps count the rows."
        ),
        "tests": [
            {
                "args": [[["Vlad", 5], ["Dasha", 4], ["Kolya", 3]], 4],
                "expected": 2,
            },
            {"args": [[["Vlad", 2]], 5], "expected": 0},
            {"args": [[["Vlad", 5], ["Dasha", 5]], 5], "expected": 2},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def count_above(rows, min_grade):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT COUNT(*) FROM students WHERE grade >= ?",\n'
            "        (min_grade,),\n"
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l27t3": "SELECT COUNT(*) FROM students WHERE grade >= ?.",
    "task.l27t4": {
        "title": "The best and worst result",
        "statement": (
            "Implement a function `grade_range(rows)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records and\n"
            "return the tuple `(minimum grade, maximum grade)`.\n\n"
            "```python\n"
            'grade_range([["Ilya", 4], ["Boris", 5], ["Vlad", 3]])  # (3, 5)\n'
            'grade_range([["Ilya", 4]])                              # (4, 4)\n'
            "```\n\n"
            "Both values can be fetched with one query:\n"
            "`SELECT MIN(grade), MAX(grade) FROM students` returns a row with\n"
            "two numbers at once."
        ),
        "tests": [
            {
                "args": [[["Ilya", 4], ["Boris", 5], ["Vlad", 3]]],
                "expected": (3, 5),
            },
            {"args": [[["Ilya", 4]]], "expected": (4, 4)},
            {
                "args": [[["Ilya", 2], ["Boris", 2]]],
                "expected": (2, 2),
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def grade_range(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT MIN(grade), MAX(grade) FROM students"\n'
            "    )\n"
            "    row = cur.fetchone()\n"
            "    return (row[0], row[1])\n"
        ),
    },
    "hint.l27t4": (
        "One query returns both values at once: SELECT MIN(grade), MAX(grade) FROM "
        "students - they come as a tuple."
    ),
    "task.l27t5": {
        "title": "Grades in descending order",
        "statement": (
            "Implement a function `unique_grades(rows)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records and\n"
            "return the list of distinct grades - from highest to lowest.\n\n"
            "```python\n"
            'unique_grades([["Dasha", 5], ["Dasha", 4], ["Grisha", 5]])\n'
            "# [5, 4]\n"
            'unique_grades([["Dasha", 3]])  # [3]\n'
            "```\n\n"
            "Duplicates are removed by `DISTINCT`: the query\n"
            "`SELECT DISTINCT grade FROM students ORDER BY grade DESC`\n"
            "returns each value once."
        ),
        "tests": [
            {
                "args": [[["Dasha", 5], ["Dasha", 4], ["Grisha", 5]]],
                "expected": [5, 4],
            },
            {"args": [[["Dasha", 3]]], "expected": [3]},
            {
                "args": [[["Dasha", 4], ["Dasha", 3], ["Grisha", 4], ["Olya", 5]]],
                "expected": [5, 4, 3],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def unique_grades(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT DISTINCT grade FROM students ORDER BY grade DESC"\n'
            "    )\n"
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l27t5": (
        "SELECT DISTINCT grade FROM students ORDER BY grade DESC - DISTINCT removes "
        "duplicates, ORDER BY sets the order."
    ),
    "task.l27t6": {
        "title": "Average score of the group",
        "statement": (
            "Implement a function `grades_above_avg(rows)`: create a table\n"
            "`students (name TEXT, grade INTEGER)`, insert the records and\n"
            "return the number of students whose grade is strictly greater\n"
            "than the class average.\n\n"
            "```python\n"
            'grades_above_avg([["Ilya", 5], ["Grisha", 4], ["Grisha", 3]])  # 1\n'
            'grades_above_avg([["Ilya", 4], ["Grisha", 4]])                # 0\n'
            "```\n\n"
            "The average can be used right in the condition: the subquery\n"
            "`WHERE grade > (SELECT AVG(grade) FROM students)` compares each\n"
            "row with the average value."
        ),
        "tests": [
            {
                "args": [[["Ilya", 5], ["Grisha", 4], ["Grisha", 3]]],
                "expected": 1,
            },
            {"args": [[["Ilya", 4], ["Grisha", 4]]], "expected": 0},
            {
                "args": [[["Ilya", 5], ["Grisha", 3], ["Grisha", 3], ["Olya", 5]]],
                "expected": 2,
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def grades_above_avg(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT COUNT(*) FROM students "\n'
            '        "WHERE grade > (SELECT AVG(grade) FROM students)"\n'
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l27t6": (
        "Count the rows with WHERE grade > (SELECT AVG(grade) FROM students) - the "
        "subquery compares each grade with the average."
    ),
    # ---------------------------------------------------------------- lesson 28
    "lesson.l28": {
        "title": "Changing data: UPDATE and DELETE",
        "intro": (
            "Data in a database is not only added but also changed:\n\n"
            '- `UPDATE students SET grade = 5 WHERE name = "Ilya"` -\n'
            "  change fields of the rows matching the condition;\n"
            "- `DELETE FROM students WHERE grade < 3` - remove rows.\n\n"
            "```python\n"
            "cur.execute(\n"
            '    "UPDATE students SET grade = grade + ? WHERE name = ?",\n'
            '    (1, "Ilya"),\n'
            ")\n"
            "conn.commit()  # changes are committed only after commit\n"
            "```\n\n"
            "In this lesson the table gets a third column -\n"
            "`id INTEGER PRIMARY KEY`. It is filled automatically and stores\n"
            "the record number, so `ORDER BY id` returns the rows in insertion\n"
            "order."
        ),
    },
    "task.l28t1": {
        "title": "Raising a grade",
        "statement": (
            "Implement a function `give_bonus(rows, name, bonus)`: create a\n"
            "table `students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`, insert the records, add `bonus` to the grade of\n"
            "the student named `name` (write it via `UPDATE`) and return the\n"
            "list of grades in insertion order (`ORDER BY id`).\n\n"
            "```python\n"
            'give_bonus([["Sonya", 4], ["Ilya", 5]], "Sonya", 1)\n'
            "# [5, 5]\n"
            "```\n\n"
            "If the name is not in the table, `UPDATE` changes no rows - this\n"
            "does not raise an error."
        ),
        "tests": [
            {
                "args": [[["Sonya", 4], ["Ilya", 5]], "Sonya", 1],
                "expected": [5, 5],
            },
            {
                "args": [[["Sonya", 4], ["Ilya", 4]], "Sonia", 2],
                "expected": [4, 4],
            },
            {"args": [[["Sonya", 3]], "Sonya", 2], "expected": [5]},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def give_bonus(rows, name, bonus):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET grade = grade + ? WHERE name = ?",\n'
            "        (bonus, name),\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT grade FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t1": (
        "UPDATE students SET grade = grade + ? WHERE name = ?, then SELECT grade ORDER BY id."
    ),
    "task.l28t2": {
        "title": "Expelling the failing students",
        "statement": (
            "Implement a function `remove_weak(rows, min_grade)`: create a\n"
            "table `students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`, insert the records, delete the students with a\n"
            "score lower than `min_grade` (write it via `DELETE`) and return\n"
            "the list of the remaining names in insertion order.\n\n"
            "```python\n"
            'remove_weak([["Anna", 5], ["Kolya", 3], ["Anna", 4]], 4)\n'
            "# ['Anna', 'Anna']\n"
            "```"
        ),
        "tests": [
            {
                "args": [[["Anna", 5], ["Kolya", 3], ["Anna", 4]], 4],
                "expected": ["Anna", "Anna"],
            },
            {"args": [[["Anna", 2], ["Kolya", 1]], 5], "expected": []},
            {"args": [[["Anna", 5]], 1], "expected": ["Anna"]},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def remove_weak(rows, min_grade):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "DELETE FROM students WHERE grade < ?", (min_grade,)\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT name FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t2": ("DELETE FROM students WHERE grade < ?, then SELECT name ORDER BY id."),
    "task.l28t3": {
        "title": "Fixing a grade",
        "statement": (
            "Implement a function `fix_grade(rows, name, new_grade)`:\n"
            "create a table `students (id INTEGER PRIMARY KEY,\n"
            "name TEXT, grade INTEGER)`, insert the records, set the grade\n"
            "`new_grade` for the student `name` and return the full list of\n"
            '"name, grade" pairs in insertion order.\n\n'
            "```python\n"
            'fix_grade([["Dasha", 4], ["Kolya", 5]], "Dasha", 5)\n'
            "# [('Dasha', 5), ('Kolya', 5)]\n"
            "```\n\n"
            "To get two columns at once, list them in\n"
            "`SELECT name, grade FROM ...`."
        ),
        "tests": [
            {
                "args": [[["Dasha", 4], ["Kolya", 5]], "Dasha", 5],
                "expected": [("Dasha", 5), ("Kolya", 5)],
            },
            {"args": [[["Dasha", 4]], "Anna", 3], "expected": [("Dasha", 4)]},
            {
                "args": [[["Dasha", 3], ["Kolya", 2]], "Kolya", 4],
                "expected": [("Dasha", 3), ("Kolya", 4)],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def fix_grade(rows, name, new_grade):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET grade = ? WHERE name = ?",\n'
            "        (new_grade, name),\n"
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT name, grade FROM students ORDER BY id"\n'
            "    )\n"
            "    return cur.fetchall()\n"
        ),
    },
    "hint.l28t3": (
        "UPDATE ... SET grade = ? WHERE name = ?, and the list of pairs comes from "
        "SELECT name, grade ORDER BY id."
    ),
    "task.l28t4": {
        "title": "Everyone to the retake",
        "statement": (
            "Implement a function `curve_grades(rows, add)`: create a table\n"
            "`students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`, insert the records and add `add` to all grades\n"
            "at once (one `UPDATE` without `WHERE`), but not above 5: a grade\n"
            "of 5 must stay 5. Return the list of grades in insertion order.\n\n"
            "```python\n"
            'curve_grades([["Vlad", 4], ["Vlad", 5]], 1)  # [5, 5]\n'
            'curve_grades([["Vlad", 3]], 2)                 # [5]\n'
            "```\n\n"
            "The upper limit is provided by the SQL function `MIN`: the entry\n"
            "`SET grade = MIN(grade + ?, 5)` returns the smaller of the two\n"
            "values. An `UPDATE` without `WHERE` changes all rows of the\n"
            "table."
        ),
        "tests": [
            {
                "args": [[["Vlad", 4], ["Vlad", 5]], 1],
                "expected": [5, 5],
            },
            {"args": [[["Vlad", 3]], 2], "expected": [5]},
            {
                "args": [[["Vlad", 2], ["Vlad", 3], ["Kolya", 4]], 1],
                "expected": [3, 4, 5],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def curve_grades(rows, add):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET grade = MIN(grade + ?, 5)",\n'
            "        (add,),\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT grade FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t4": (
        "UPDATE without WHERE changes all rows: SET grade = MIN(grade + ?, 5) - the "
        "SQL function MIN returns the smaller of the two values."
    ),
    "task.l28t5": {
        "title": "Renaming a student",
        "statement": (
            "Implement a function `rename_student(rows, old, new)`:\n"
            "create a table `students (id INTEGER PRIMARY KEY,\n"
            "name TEXT, grade INTEGER)`, insert the records, replace the\n"
            "name `old` with `new` and return the list of names in insertion\n"
            "order.\n\n"
            "```python\n"
            'rename_student([["Ilya", 4], ["Vera", 5]], "Ilya", "Ilyaa")\n'
            "# ['Ilyaa', 'Vera']\n"
            'rename_student([["Ilya", 4]], "Olya", "Grisha")  # [\'Ilya\']\n'
            "```\n\n"
            "If the name `old` is not in the table, `UPDATE` changes no\n"
            "rows - no error is raised."
        ),
        "tests": [
            {
                "args": [[["Ilya", 4], ["Vera", 5]], "Ilya", "Ilyaa"],
                "expected": ["Ilyaa", "Vera"],
            },
            {"args": [[["Ilya", 4]], "Olya", "Grisha"], "expected": ["Ilya"]},
            {
                "args": [[["Ilya", 3], ["Vera", 2]], "Vera", "Boris"],
                "expected": ["Ilya", "Boris"],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def rename_student(rows, old, new):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET name = ? WHERE name = ?",\n'
            "        (new, old),\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT name FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t5": (
        "UPDATE students SET name = ? WHERE name = ? - if the old name is missing, no row changes."
    ),
    "task.l28t6": {
        "title": "Deleting by names",
        "statement": (
            "Implement a function `remove_named(rows, names)`: create a\n"
            "table `students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`, insert the records and delete every student\n"
            "whose name is in the list `names`. Return the names of the\n"
            "remaining students in insertion order.\n\n"
            "```python\n"
            'remove_named([["Anna", 5], ["Boris", 3], ["Dasha", 4]],\n'
            "             [\"Boris\"])  # ['Anna', 'Dasha']\n"
            "```\n\n"
            'The condition "name in a list" in SQL is `IN`: the query\n'
            "`DELETE FROM students WHERE name IN (?, ?)` deletes both rows.\n"
            "Build the list of placeholders with\n"
            '`",".join("?" for _ in names)` - never glue the values into the\n'
            "string, only the `?` signs."
        ),
        "tests": [
            {
                "args": [[["Anna", 5], ["Boris", 3], ["Dasha", 4]], ["Boris"]],
                "expected": ["Anna", "Dasha"],
            },
            {
                "args": [[["Anna", 5], ["Boris", 3], ["Dasha", 4]], ["Anna", "Dasha"]],
                "expected": ["Boris"],
            },
            {"args": [[["Anna", 5]], ["Sonya"]], "expected": ["Anna"]},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def remove_named(rows, names):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            '    placeholders = ",".join("?" for _ in names)\n'
            "    cur.execute(\n"
            '        "DELETE FROM students WHERE name IN ("\n'
            '        + placeholders + ")",\n'
            "        names,\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT name FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t6": (
        'Build the placeholders: ",".join("?" for _ in names), then DELETE FROM '
        "students WHERE name IN (...) passing names as a parameter."
    ),
    # ---------------------------------------------------------------- lesson 29
    "lesson.l29": {
        "title": "Search: linear and binary",
        "intro": (
            "Search is one of a programmer's main jobs: find the needed value\n"
            "among thousands. The simplest way is linear search: go through\n"
            "everything one by one. It always works, but it is slow on large\n"
            "data.\n\n"
            "If the list is sorted, binary search works: look at the middle,\n"
            "compare and throw away half the list at once. A million elements\n"
            "are found in ~20 steps instead of a million:\n\n"
            "```python\n"
            "low, high = 0, len(items) - 1\n"
            "while low <= high:\n"
            "    mid = (low + high) // 2\n"
            "    ...  # compared items[mid] with the target and narrowed the range\n"
            "```\n\n"
            "Search speed is called complexity: linear - O(n), binary -\n"
            "O(log n)."
        ),
    },
    "task.l29t1": {
        "title": "Linear search",
        "statement": (
            "Implement a function `linear_search(items, target)` that returns\n"
            "the index of the first occurrence of `target` in the list\n"
            "`items`, or `-1` if the value is absent.\n\n"
            "```python\n"
            "linear_search([5, 3, 8, 1], 8)  # 2\n"
            "linear_search([5, 3, 8, 1], 9)  # -1\n"
            "```\n\n"
            "Go over the list with `enumerate` and compare the elements one\n"
            "by one."
        ),
        "tests": [
            {"args": [[5, 3, 8, 1], 8], "expected": 2},
            {"args": [[5, 3, 8, 1], 9], "expected": -1},
            {"args": [[7], 7], "expected": 0},
            {"args": [[4, 2, 4], 4], "expected": 0},
        ],
        "solution": (
            "def linear_search(items, target):\n"
            "    for index, item in enumerate(items):\n"
            "        if item == target:\n"
            "            return index\n"
            "    return -1\n"
        ),
    },
    "hint.l29t1": (
        "Go over enumerate(items) and return the index right away on a match; after the loop - -1."
    ),
    "task.l29t2": {
        "title": "Binary search",
        "statement": (
            "Implement a function `binary_search(items, target)`: the list\n"
            "`items` is sorted ascending. Return the index of `target` or\n"
            "`-1` if the value is absent.\n\n"
            "```python\n"
            "binary_search([1, 3, 5, 7, 9, 11], 7)  # 3\n"
            "binary_search([1, 3, 5, 7], 4)         # -1\n"
            "```\n\n"
            "Keep two bounds `low` and `high`, look at the middle\n"
            "`mid = (low + high) // 2` and move a bound: if the middle is\n"
            "less than the target - the target is to the right, otherwise to\n"
            "the left."
        ),
        "tests": [
            {"args": [[1, 3, 5, 7, 9, 11], 7], "expected": 3},
            {"args": [[1, 3, 5, 7], 4], "expected": -1},
            {"args": [[2], 2], "expected": 0},
            {"args": [[1, 2, 3, 4, 5, 6, 7, 8], 1], "expected": 0},
            {"args": [[1, 2, 3, 4, 5, 6, 7, 8], 8], "expected": 7},
        ],
        "solution": (
            "def binary_search(items, target):\n"
            "    low, high = 0, len(items) - 1\n"
            "    while low <= high:\n"
            "        mid = (low + high) // 2\n"
            "        if items[mid] == target:\n"
            "            return mid\n"
            "        elif items[mid] < target:\n"
            "            low = mid + 1\n"
            "        else:\n"
            "            high = mid - 1\n"
            "    return -1\n"
        ),
    },
    "hint.l29t2": (
        "Keep low and high, mid = (low + high) // 2: equality - return mid, middle "
        "less - low = mid + 1, otherwise high = mid - 1."
    ),
    "task.l29t3": {
        "title": "Insertion point",
        "statement": (
            "Implement a function `insert_point(items, target)`: the list\n"
            "`items` is sorted ascending. Return the index at which `target`\n"
            "can be inserted so the list stays sorted (if the value is already\n"
            "there - return the index of its first occurrence).\n\n"
            "```python\n"
            "insert_point([1, 3, 5], 4)  # 2\n"
            "insert_point([1, 3, 5], 0)  # 0\n"
            "insert_point([1, 3, 5], 3)  # 1\n"
            "insert_point([], 7)         # 0\n"
            "```\n\n"
            "This is binary search that does not stop on a match but narrows\n"
            "the range to the end. This is how the standard library's `bisect`\n"
            "module works."
        ),
        "tests": [
            {"args": [[1, 3, 5], 4], "expected": 2},
            {"args": [[1, 3, 5], 0], "expected": 0},
            {"args": [[1, 3, 5], 6], "expected": 3},
            {"args": [[1, 3, 5], 3], "expected": 1},
            {"args": [[], 7], "expected": 0},
        ],
        "solution": (
            "def insert_point(items, target):\n"
            "    low, high = 0, len(items)\n"
            "    while low < high:\n"
            "        mid = (low + high) // 2\n"
            "        if items[mid] < target:\n"
            "            low = mid + 1\n"
            "        else:\n"
            "            high = mid\n"
            "    return low\n"
        ),
    },
    "hint.l29t3": (
        "while low < high: if items[mid] < target, then low = mid + 1, otherwise "
        "high = mid; at the end return low."
    ),
    "task.l29t4": {
        "title": "The last occurrence",
        "statement": (
            "Implement a function `last_index(items, target)`: the list\n"
            "`items` is sorted ascending (values may repeat). Return the index\n"
            "of the **last** occurrence of `target` or `-1` if the value is\n"
            "absent.\n\n"
            "```python\n"
            "last_index([1, 2, 2, 2, 3], 2)  # 3\n"
            "last_index([1, 2, 3], 2)        # 1\n"
            "last_index([1, 2, 3], 5)        # -1\n"
            "```\n\n"
            "This is a variation of binary search: on a match, remember the\n"
            "index and keep searching to the right (`low = mid + 1`) -\n"
            "`bisect_right` works the same way."
        ),
        "tests": [
            {"args": [[1, 2, 2, 2, 3], 2], "expected": 3},
            {"args": [[1, 2, 3], 2], "expected": 1},
            {"args": [[1, 2, 3], 5], "expected": -1},
            {"args": [[2, 2], 2], "expected": 1},
            {"args": [[], 1], "expected": -1},
        ],
        "solution": (
            "def last_index(items, target):\n"
            "    low, high = 0, len(items) - 1\n"
            "    answer = -1\n"
            "    while low <= high:\n"
            "        mid = (low + high) // 2\n"
            "        if items[mid] == target:\n"
            "            answer = mid\n"
            "            low = mid + 1\n"
            "        elif items[mid] < target:\n"
            "            low = mid + 1\n"
            "        else:\n"
            "            high = mid - 1\n"
            "    return answer\n"
        ),
    },
    "hint.l29t4": (
        "When items[mid] == target, remember answer = mid and keep going right "
        "(low = mid + 1): there may be more copies to the right."
    ),
    # ---------------------------------------------------------------- lesson 30
    "lesson.l30": {
        "title": "Sorting algorithms",
        "intro": (
            "The ready-made `sorted()` function is somebody's implementation\n"
            "of an algorithm. Today we write two classics by hand and see how\n"
            "sorting works from inside.\n\n"
            "- Bubble sort: walk the list and swap neighboring elements if\n"
            '  they are mixed up; large values "bubble up" to the end.\n'
            "- Selection sort: at each step find the minimum in the remainder\n"
            "  and put it in the current place.\n\n"
            "```python\n"
            "if result[j] > result[j + 1]:\n"
            "    result[j], result[j + 1] = result[j + 1], result[j]\n"
            "```\n\n"
            "Both algorithms are simple but slow (O(n^2)) - on large data\n"
            "Python uses the fast Timsort. We will also cover merging two\n"
            'sorted lists - the core of the "fast" sorts.'
        ),
    },
    "task.l30t1": {
        "title": "Bubble sort",
        "statement": (
            "Implement a function `bubble_sort(nums)` that returns a **new\n"
            "list** of the numbers `nums` sorted ascending. The original list\n"
            "must not change.\n\n"
            "```python\n"
            "bubble_sort([3, 1, 2])      # [1, 2, 3]\n"
            "bubble_sort([5, 4, 3, 2, 1])  # [1, 2, 3, 4, 5]\n"
            "```\n\n"
            "Copy the list (`list(nums)`), then walk over neighboring pairs\n"
            "with two loops and swap the mixed-up ones. The second loop can be\n"
            "shorter by `i` - the end of the list is already ordered."
        ),
        "tests": [
            {"args": [[3, 1, 2]], "expected": [1, 2, 3]},
            {"args": [[5, 4, 3, 2, 1]], "expected": [1, 2, 3, 4, 5]},
            {"args": [[2, 2, 1]], "expected": [1, 2, 2]},
            {"args": [[]], "expected": []},
            {"args": [[1]], "expected": [1]},
        ],
        "solution": (
            "def bubble_sort(nums):\n"
            "    result = list(nums)\n"
            "    n = len(result)\n"
            "    for i in range(n - 1):\n"
            "        for j in range(n - 1 - i):\n"
            "            if result[j] > result[j + 1]:\n"
            "                result[j], result[j + 1] = (\n"
            "                    result[j + 1], result[j],\n"
            "                )\n"
            "    return result\n"
        ),
    },
    "hint.l30t1": (
        "result = list(nums); a double loop over neighbors: if the left one is bigger - swap them."
    ),
    "task.l30t2": {
        "title": "Selection sort",
        "statement": (
            "Implement a function `selection_sort(nums)` that returns a **new\n"
            "list** of the numbers `nums` sorted ascending.\n\n"
            "```python\n"
            "selection_sort([3, 1, 2])  # [1, 2, 3]\n"
            "selection_sort([9, 7, 8])  # [7, 8, 9]\n"
            "```\n\n"
            "At each step find the minimum element in the remainder of the\n"
            "list and swap it with the element at the current position `i`."
        ),
        "tests": [
            {"args": [[3, 1, 2]], "expected": [1, 2, 3]},
            {"args": [[9, 7, 8]], "expected": [7, 8, 9]},
            {"args": [[5, 5, 5]], "expected": [5, 5, 5]},
            {"args": [[]], "expected": []},
        ],
        "solution": (
            "def selection_sort(nums):\n"
            "    result = list(nums)\n"
            "    for i in range(len(result)):\n"
            "        smallest = i\n"
            "        for j in range(i + 1, len(result)):\n"
            "            if result[j] < result[smallest]:\n"
            "                smallest = j\n"
            "        result[i], result[smallest] = (\n"
            "            result[smallest], result[i],\n"
            "        )\n"
            "    return result\n"
        ),
    },
    "hint.l30t2": (
        "At each step find the index of the minimum element in the remainder and "
        "swap it with result[i]."
    ),
    "task.l30t3": {
        "title": "Merging sorted lists",
        "statement": (
            "Implement a function `merge_sorted(a, b)` that merges two\n"
            "**already sorted** lists `a` and `b` into one sorted list\n"
            "without using `sorted()`.\n\n"
            "```python\n"
            "merge_sorted([1, 3, 5], [2, 4])   # [1, 2, 3, 4, 5]\n"
            "merge_sorted([], [7, 8])          # [7, 8]\n"
            "merge_sorted([1, 1, 2], [1, 3])   # [1, 1, 1, 2, 3]\n"
            "```\n\n"
            "Keep two cursors `i` and `j`: compare the current elements\n"
            "`a[i]` and `b[j]`, add the smaller one to the result and advance\n"
            "its cursor. When one list runs out, append the tail of the other."
        ),
        "tests": [
            {"args": [[1, 3, 5], [2, 4]], "expected": [1, 2, 3, 4, 5]},
            {"args": [[], [7, 8]], "expected": [7, 8]},
            {"args": [[1, 2], [3]], "expected": [1, 2, 3]},
            {"args": [[1, 1, 2], [1, 3]], "expected": [1, 1, 1, 2, 3]},
        ],
        "solution": (
            "def merge_sorted(a, b):\n"
            "    result = []\n"
            "    i = j = 0\n"
            "    while i < len(a) and j < len(b):\n"
            "        if a[i] <= b[j]:\n"
            "            result.append(a[i])\n"
            "            i += 1\n"
            "        else:\n"
            "            result.append(b[j])\n"
            "            j += 1\n"
            "    result.extend(a[i:])\n"
            "    result.extend(b[j:])\n"
            "    return result\n"
        ),
    },
    "hint.l30t3": (
        "Two cursors i and j: add the smaller of a[i], b[j] and advance its cursor; "
        "append the tails with extend."
    ),
    "task.l30t4": {
        "title": "Insertion sort",
        "statement": (
            "Implement a function `insertion_sort(nums)` that returns a **new\n"
            "list** of the numbers `nums` sorted ascending, using the\n"
            "insertion sort algorithm.\n\n"
            "```python\n"
            "insertion_sort([3, 1, 2])       # [1, 2, 3]\n"
            "insertion_sort([5, 4, 3, 2, 1]) # [1, 2, 3, 4, 5]\n"
            "```\n\n"
            "The idea: take the elements one by one and insert each into its\n"
            "place in the already sorted part - like cards in your hand while\n"
            "dealing. It is convenient to start from the second element and\n"
            "shift bigger values right until a place for the current one is\n"
            "found (`while j > 0 and result[j - 1] > current`)."
        ),
        "tests": [
            {"args": [[3, 1, 2]], "expected": [1, 2, 3]},
            {"args": [[5, 4, 3, 2, 1]], "expected": [1, 2, 3, 4, 5]},
            {"args": [[]], "expected": []},
            {"args": [[1]], "expected": [1]},
            {"args": [[2, 2, 1, 1]], "expected": [1, 1, 2, 2]},
        ],
        "solution": (
            "def insertion_sort(nums):\n"
            "    result = list(nums)\n"
            "    for i in range(1, len(result)):\n"
            "        current = result[i]\n"
            "        j = i\n"
            "        while j > 0 and result[j - 1] > current:\n"
            "            result[j] = result[j - 1]\n"
            "            j -= 1\n"
            "        result[j] = current\n"
            "    return result\n"
        ),
    },
    "hint.l30t4": (
        "For each result[i] keep current, shift bigger elements right (while j > 0 "
        "and result[j - 1] > current) and insert current at place j."
    ),
    # ---------------------------------------------------------------- lesson 31
    "lesson.l31": {
        "title": "Recursion",
        "intro": (
            "Recursion is a function that calls itself. For everything to\n"
            "work, two things are needed:\n\n"
            "- a base case - the condition at which the recursion stops;\n"
            "- a step - reducing the task to the same smaller task.\n\n"
            "```python\n"
            "def factorial(n):\n"
            "    if n <= 1:               # the base case\n"
            "        return 1\n"
            "    return n * factorial(n - 1)  # the step: n! = n * (n-1)!\n"
            "```\n\n"
            "A recursive solution is often shorter and closer to the\n"
            "mathematical definition. The recursion depth in Python is limited\n"
            "(~1000 calls), so tasks must have a reasonable size."
        ),
    },
    "task.l31t1": {
        "title": "Factorial",
        "statement": (
            "Implement the function `factorial(n)` **recursively** (no loops\n"
            "and no `math.factorial`): the factorial of `n` is the product of\n"
            "all numbers from 1 to `n`, and `0! = 1! = 1`.\n\n"
            "```python\n"
            "factorial(0)  # 1\n"
            "factorial(5)  # 120\n"
            "```\n\n"
            "Base case: `n <= 1`. Step: `n * factorial(n - 1)`."
        ),
        "tests": [
            {"args": [0], "expected": 1},
            {"args": [1], "expected": 1},
            {"args": [5], "expected": 120},
            {"args": [7], "expected": 5040},
        ],
        "solution": (
            "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n"
        ),
    },
    "hint.l31t1": ("Base case: if n <= 1: return 1; step: return n * factorial(n - 1)."),
    "task.l31t2": {
        "title": "Fibonacci numbers",
        "statement": (
            "Implement `fibonacci(n)` recursively: it returns the `n`-th\n"
            "Fibonacci number, where `F(0) = 0`, `F(1) = 1`, and every next\n"
            "one is the sum of the two previous ones.\n\n"
            "```python\n"
            "fibonacci(0)   # 0\n"
            "fibonacci(6)   # 8\n"
            "fibonacci(10)  # 55\n"
            "```\n\n"
            "The sequence starts: 0, 1, 1, 2, 3, 5, 8, 13, 21... Recursion is\n"
            "tested here on small `n` (up to 20) - naive recursion recomputes\n"
            "the same numbers many times; how to speed it up you will learn in\n"
            'the topic "Dynamic programming".'
        ),
        "tests": [
            {"args": [0], "expected": 0},
            {"args": [1], "expected": 1},
            {"args": [6], "expected": 8},
            {"args": [10], "expected": 55},
            {"args": [20], "expected": 6765},
        ],
        "solution": (
            "def fibonacci(n):\n"
            "    if n < 2:\n"
            "        return n\n"
            "    return fibonacci(n - 1) + fibonacci(n - 2)\n"
        ),
    },
    "hint.l31t2": (
        "Base case: if n < 2: return n; step: the sum of fibonacci(n - 1) and fibonacci(n - 2)."
    ),
    "task.l31t3": {
        "title": "Fast exponentiation",
        "statement": (
            "Implement `quick_pow(base, exp)` recursively (without `**` and\n"
            "`pow`): it raises the number `base` to a non-negative integer\n"
            "power `exp`, using squaring.\n\n"
            "```python\n"
            "quick_pow(2, 10)  # 1024\n"
            "quick_pow(5, 0)   # 1\n"
            "quick_pow(3, 4)   # 81\n"
            "```\n\n"
            "The idea: `x^8 = (x^4)2`, and so on down the chain to\n"
            "`exp == 0`. Compute `half = quick_pow(base, exp // 2)` - then\n"
            "for an even power the answer is `half * half`, for an odd one -\n"
            "`half * half * base`. Only O(log exp) calls instead of `exp`\n"
            "multiplications."
        ),
        "tests": [
            {"args": [2, 10], "expected": 1024},
            {"args": [5, 0], "expected": 1},
            {"args": [3, 4], "expected": 81},
            {"args": [7, 1], "expected": 7},
            {"args": [2, 0], "expected": 1},
        ],
        "solution": (
            "def quick_pow(base, exp):\n"
            "    if exp == 0:\n"
            "        return 1\n"
            "    half = quick_pow(base, exp // 2)\n"
            "    if exp % 2 == 0:\n"
            "        return half * half\n"
            "    return half * half * base\n"
        ),
    },
    "hint.l31t3": (
        "if exp == 0: return 1; half = quick_pow(base, exp // 2); an even power - "
        "half * half, an odd one - half * half * base."
    ),
    "task.l31t4": {
        "title": "Digit sum by recursion",
        "statement": (
            "Implement `digit_sum(n)` recursively (no loops and no `str`): it\n"
            "returns the sum of the digits of a non-negative number `n`.\n\n"
            "```python\n"
            "digit_sum(1234)  # 10  (1+2+3+4)\n"
            "digit_sum(7)     # 7\n"
            "digit_sum(0)     # 0\n"
            "```\n\n"
            "The base case is a single digit (`n < 10`) - return it itself.\n"
            "The step: the last digit is `n % 10`, the rest of the number is\n"
            "`n // 10`, so the answer is `digit_sum(n // 10) + n % 10`."
        ),
        "tests": [
            {"args": [1234], "expected": 10},
            {"args": [7], "expected": 7},
            {"args": [0], "expected": 0},
            {"args": [999], "expected": 27},
            {"args": [10], "expected": 1},
        ],
        "solution": (
            "def digit_sum(n):\n"
            "    if n < 10:\n"
            "        return n\n"
            "    return digit_sum(n // 10) + n % 10\n"
        ),
    },
    "hint.l31t4": (
        "Base: if n < 10: return n; step: digit_sum(n // 10) + n % 10 - the rest of "
        "the number plus the last digit."
    ),
    "task.l31t5": {
        "title": "Palindrome by recursion",
        "statement": (
            "Implement the function `is_palindrome(text)`, which checks\n"
            "recursively (no step-`[::-1]` slices and no `reversed`) whether\n"
            "the string `text` is a palindrome - reads the same both ways.\n"
            "Returns `True` or `False`.\n\n"
            "```python\n"
            'is_palindrome("level")  # True\n'
            'is_palindrome("hello")  # False\n'
            'is_palindrome("")       # True (an empty string is a palindrome)\n'
            'is_palindrome("a")      # True\n'
            "```\n\n"
            "Base: strings of length 0 or 1 are always palindromes. Step: if\n"
            "the first and last characters are equal, check the middle part\n"
            "`text[1:-1]` recursively."
        ),
        "tests": [
            {"args": ["level"], "expected": True},
            {"args": ["hello"], "expected": False},
            {"args": [""], "expected": True},
            {"args": ["a"], "expected": True},
            {"args": ["abba"], "expected": True},
            {"args": ["abab"], "expected": False},
        ],
        "solution": (
            "def is_palindrome(text):\n"
            "    if len(text) <= 1:\n"
            "        return True\n"
            "    if text[0] != text[-1]:\n"
            "        return False\n"
            "    return is_palindrome(text[1:-1])\n"
        ),
    },
    "hint.l31t5": (
        "Base: len(text) <= 1 - True; the outer characters differ - False, otherwise "
        "recurse on text[1:-1]."
    ),
    # ----------------------------------------------- lesson 32 (network)
    "lesson.l32": {
        "title": "Networking: addresses, ports and sockets",
        "intro": (
            "Every computer on a network has an address (IP), and every\n"
            "program has a port (a number from 0 to 65535). Data is\n"
            'exchanged through a socket - a "plug" between two programs:\n\n'
            "```python\n"
            "import socket\n"
            "\n"
            "sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\n"
            "sock.settimeout(3)        # do not wait longer than 3 seconds\n"
            'sock.connect(("127.0.0.1", 8080))\n'
            'sock.sendall(b"ping")     # bytes go over the wire, not strings!\n'
            "data = sock.recv(1024)    # read up to 1024 bytes\n"
            "sock.close()\n"
            "```\n\n"
            'The address `127.0.0.1` (localhost) means "this very\n'
            'computer" - handy for learning programs. A server and a\n'
            "client are two sides of one conversation: the server listens\n"
            "on a port, the client connects. Get a host address with\n"
            "`socket.gethostbyname(host)`, and your machine name with\n"
            "`socket.gethostname()`.\n\n"
            "The tasks of this lesson do not need a real network: sockets\n"
            "are checked on localhost addresses and by parsing strings.\n\n"
            "**Repo example:** `examples/pcinfo/netinfo.py` — network\n"
            "interfaces (`python examples/pcinfo/netinfo.py --offline`)."
        ),
    },
    "task.l32t1": {
        "title": "Parsing an IP address",
        "statement": (
            "Implement a function `parse_ipv4(address)` that validates an\n"
            "IPv4 string: four numbers from 0 to 255 separated by dots.\n"
            "Return the list of numbers, or `None` if the address is\n"
            "invalid.\n\n"
            "```python\n"
            'parse_ipv4("192.168.1.1")   # [192, 168, 1, 1]\n'
            'parse_ipv4("256.1.1.1")     # None (256 > 255)\n'
            'parse_ipv4("1.2.3")         # None (not four parts)\n'
            'parse_ipv4("a.b.c.d")       # None (not numbers)\n'
            "```\n\n"
            'Split the string with `split(".")`, check the number of\n'
            "parts and each number: a string of digits (`isdigit`) and a\n"
            "value of at most 255."
        ),
        "tests": [
            {"args": ["192.168.1.1"], "expected": [192, 168, 1, 1]},
            {"args": ["0.0.0.0"], "expected": [0, 0, 0, 0]},
            {"args": ["255.255.255.255"], "expected": [255, 255, 255, 255]},
            {"args": ["256.1.1.1"], "expected": None},
            {"args": ["1.2.3"], "expected": None},
            {"args": ["1.2.3.4.5"], "expected": None},
            {"args": ["a.b.c.d"], "expected": None},
            {"args": [""], "expected": None},
        ],
        "solution": (
            "def parse_ipv4(address):\n"
            '    parts = address.split(".")\n'
            "    if len(parts) != 4:\n"
            "        return None\n"
            "    numbers = []\n"
            "    for part in parts:\n"
            "        if not part.isdigit():\n"
            "            return None\n"
            "        value = int(part)\n"
            "        if value > 255:\n"
            "            return None\n"
            "        numbers.append(value)\n"
            "    return numbers\n"
        ),
    },
    "hint.l32t1": (
        'split("."), check len(parts) == 4, each part.isdigit() and int(part) <= 255; '
        "any violation - return None."
    ),
    "task.l32t2": {
        "title": "Checking a port number",
        "statement": (
            "Implement a function `check_port(port)`: return `True` if\n"
            "`port` is a valid port number (an integer from 1 to 65535),\n"
            "otherwise `False`. Strings and fractional numbers are not\n"
            "ports.\n\n"
            "```python\n"
            "check_port(80)      # True\n"
            "check_port(8080)    # True\n"
            "check_port(0)       # False (port 0 is reserved)\n"
            "check_port(65536)   # False (too large)\n"
            'check_port("80")    # False (a string is not a port)\n'
            "```\n\n"
            "Type check: `isinstance(port, int)` - but careful, `bool` is\n"
            "also an `int` in Python, and the port `True` is invalid."
        ),
        "tests": [
            {"args": [80], "expected": True},
            {"args": [65535], "expected": True},
            {"args": [1], "expected": True},
            {"args": [0], "expected": False},
            {"args": [-1], "expected": False},
            {"args": [65536], "expected": False},
            {"args": ["80"], "expected": False},
            {"args": [True], "expected": False},
            {"args": [3.5], "expected": False},
        ],
        "solution": (
            "def check_port(port):\n"
            "    if isinstance(port, bool) or not isinstance(port, int):\n"
            "        return False\n"
            "    return 1 <= port <= 65535\n"
        ),
    },
    "hint.l32t2": ("isinstance(port, bool) or not int - False; otherwise 1 <= port <= 65535."),
    "task.l32t3": {
        "title": "Host name to address",
        "statement": (
            "Implement a function `describe_host(host)` that returns a\n"
            "dictionary describing the host:\n\n"
            '- `"name"` - the host name;\n'
            '- `"ip"` - the first IPv4 address of that name;\n'
            '- `"loopback"` - `True` if the address starts with `"127."`.\n\n'
            "Use `socket.gethostbyname(host)` for the lookup.\n\n"
            "```python\n"
            'describe_host("localhost")\n'
            "# {'name': 'localhost', 'ip': '127.0.0.1', 'loopback': True}\n"
            "```\n\n"
            "If the host is not found, `gethostbyname` raises\n"
            "`socket.gaierror` - catch it and return `None`."
        ),
        "tests": [
            {
                "args": ["localhost"],
                "expected": {"name": "localhost", "ip": "127.0.0.1", "loopback": True},
            },
        ],
        "solution": (
            "import socket\n"
            "\n"
            "\n"
            "def describe_host(host):\n"
            "    try:\n"
            "        ip = socket.gethostbyname(host)\n"
            "    except socket.gaierror:\n"
            "        return None\n"
            "    return {\n"
            '        "name": host,\n'
            '        "ip": ip,\n'
            '        "loopback": ip.startswith("127."),\n'
            "    }\n"
        ),
    },
    "hint.l32t3": (
        "ip = socket.gethostbyname(host) in try/except socket.gaierror: return None; "
        'loopback - ip.startswith("127."). '
    ),
    "task.l32t4": {
        "title": "Echo server in a list",
        "statement": (
            "A client and a server exchange messages. Implement a\n"
            "function `echo_session(messages)` that imitates a talk with\n"
            "an echo server: return the list of server responses, where\n"
            "each response is the client message in upper case with the\n"
            'prefix `"ECHO: "`.\n\n'
            "```python\n"
            'echo_session(["hello", "bye"])\n'
            "# ['ECHO: HELLO', 'ECHO: BYE']\n"
            "```\n\n"
            "Remember: strings travel over the wire as bytes, but here we\n"
            "work with strings - as after `recv().decode()`."
        ),
        "tests": [
            {"args": [["hello", "bye"]], "expected": ["ECHO: HELLO", "ECHO: BYE"]},
            {"args": [[]], "expected": []},
            {"args": [["ping"]], "expected": ["ECHO: PING"]},
        ],
        "solution": (
            "def echo_session(messages):\n"
            '    return ["ECHO: " + message.upper() for message in messages]\n'
        ),
    },
    "hint.l32t4": ('A list comprehension: "ECHO: " + message.upper() for each message. '),
    # ----------------------------------------------- lesson 33 (HTTP)
    "lesson.l33": {
        "title": "HTTP requests without libraries",
        "intro": (
            "The web is HTTP: a client sends a request (method, address,\n"
            "headers), the server replies (status code, headers, body).\n"
            "Python offers two levels:\n\n"
            "```python\n"
            "from urllib.request import urlopen\n"
            "from urllib.parse import urlencode\n"
            "\n"
            'url = "https://api.example.com/search?" + urlencode({"q": "python"})\n'
            "with urlopen(url, timeout=5) as response:\n"
            "    status = response.status        # 200 - success\n"
            '    body = response.read().decode("utf-8")\n'
            "```\n\n"
            "The status code tells the result: `200` - success, `404` -\n"
            "not found, `500` - server error. The query string (after\n"
            '`?`) is built from "key=value" pairs, and spaces and non-\n'
            "ASCII letters must be encoded - `urlencode` and `quote` do\n"
            "that.\n\n"
            "The tasks of this lesson do not touch the network: we parse\n"
            "ready-made response strings and build correct URLs."
        ),
    },
    "task.l33t1": {
        "title": "Building a URL with parameters",
        "statement": (
            "Implement a function `build_query(base, params)` that attaches\n"
            "a query string built from the `params` dictionary to the `base`\n"
            'address: "key=value" pairs joined by `&`, keys in sorted order,\n'
            "values encoded with `urllib.parse.quote` (a space becomes\n"
            "`%20`). If `params` is empty - return `base` unchanged.\n\n"
            "```python\n"
            'build_query("https://api.test/search", {"q": "py thon", "page": 2})\n'
            "# 'https://api.test/search?page=2&q=py%20thon'\n"
            'build_query("https://api.test", {})\n'
            "# 'https://api.test'\n"
            "```\n\n"
            "Sorting matters: the same URL is easier to cache and compare\n"
            "in tests."
        ),
        "tests": [
            {
                "args": ["https://api.test/search", {"q": "py thon", "page": 2}],
                "expected": "https://api.test/search?page=2&q=py%20thon",
            },
            {"args": ["https://api.test", {}], "expected": "https://api.test"},
            {
                "args": ["https://a.ru", {"b": "1", "a": "2"}],
                "expected": "https://a.ru?a=2&b=1",
            },
        ],
        "solution": (
            "from urllib.parse import quote\n"
            "\n"
            "\n"
            "def build_query(base, params):\n"
            "    if not params:\n"
            "        return base\n"
            "    pairs = []\n"
            "    for key in sorted(params):\n"
            "        value = quote(str(params[key]))\n"
            '        pairs.append(str(key) + "=" + value)\n'
            '    return base + "?" + "&".join(pairs)\n'
        ),
    },
    "hint.l33t1": (
        "if not params: return base; for key in sorted(params): pairs.append(str(key) "
        '+ "=" + quote(str(params[key]))); base + "?" + "&".join(pairs).'
    ),
    "task.l33t2": {
        "title": "Parsing a query string",
        "statement": (
            "Implement a function `parse_query(query)` that parses a URL\n"
            "query string (the text after `?`) into a dictionary:\n"
            "`\"a=1&b=2\"` becomes `{'a': '1', 'b': '2'}`. Decode values with\n"
            "`urllib.parse.unquote` (`%20` is a space). Skip pairs without\n"
            "an `=` sign. An empty string gives an empty dictionary.\n\n"
            "```python\n"
            'parse_query("q=py%20thon&page=2")\n'
            "# {'q': 'py thon', 'page': '2'}\n"
            'parse_query("")          # {}\n'
            'parse_query("flag")      # {} (no = sign in the pair)\n'
            "```"
        ),
        "tests": [
            {
                "args": ["q=py%20thon&page=2"],
                "expected": {"q": "py thon", "page": "2"},
            },
            {"args": [""], "expected": {}},
            {"args": ["flag"], "expected": {}},
            {"args": ["a=1&b=2"], "expected": {"a": "1", "b": "2"}},
        ],
        "solution": (
            "from urllib.parse import unquote\n"
            "\n"
            "\n"
            "def parse_query(query):\n"
            "    result = {}\n"
            '    for pair in query.split("&"):\n'
            '        if "=" not in pair:\n'
            "            continue\n"
            '        key, value = pair.split("=", 1)\n'
            "        result[key] = unquote(value)\n"
            "    return result\n"
        ),
    },
    "hint.l33t2": (
        'for pair in query.split("&"): if "=" not in pair: continue; key, value = '
        'pair.split("=", 1); result[key] = unquote(value).'
    ),
    "task.l33t3": {
        "title": "Reading the response status",
        "statement": (
            "Implement a function `describe_status(code)` that maps an\n"
            'HTTP status code to a category: `"ok"` for 2xx (200-299),\n'
            '`"redirect"` for 3xx (300-399), `"client_error"` for 4xx\n'
            '(400-499), `"server_error"` for 5xx (500-599), otherwise\n'
            '`"unknown"`.\n\n'
            "```python\n"
            "describe_status(200)   # 'ok'\n"
            "describe_status(404)   # 'client_error'\n"
            "describe_status(503)   # 'server_error'\n"
            "describe_status(600)   # 'unknown'\n"
            "```"
        ),
        "tests": [
            {"args": [200], "expected": "ok"},
            {"args": [299], "expected": "ok"},
            {"args": [301], "expected": "redirect"},
            {"args": [404], "expected": "client_error"},
            {"args": [500], "expected": "server_error"},
            {"args": [503], "expected": "server_error"},
            {"args": [600], "expected": "unknown"},
            {"args": [99], "expected": "unknown"},
        ],
        "solution": (
            "def describe_status(code):\n"
            "    if 200 <= code < 300:\n"
            '        return "ok"\n'
            "    if 300 <= code < 400:\n"
            '        return "redirect"\n'
            "    if 400 <= code < 500:\n"
            '        return "client_error"\n'
            "    if 500 <= code < 600:\n"
            '        return "server_error"\n'
            '    return "unknown"\n'
        ),
    },
    "hint.l33t3": (
        'A chain of if 200 <= code < 300: "ok"; 300-399: "redirect"; 400-499: '
        '"client_error"; 500-599: "server_error"; otherwise "unknown". '
    ),
    "task.l33t4": {
        "title": "Parsing headers",
        "statement": (
            'HTTP headers arrive as lines like "Name: value". Implement\n'
            "a function `parse_headers(lines)` that collects them into a\n"
            "dictionary: the name in lower case, the value stripped of\n"
            "surrounding spaces. Skip lines without a colon.\n\n"
            "```python\n"
            'parse_headers(["Content-Type: text/html", "Server : nginx"])\n'
            "# {'content-type': 'text/html', 'server': 'nginx'}\n"
            'parse_headers(["no colon here"])   # {}\n'
            "```"
        ),
        "tests": [
            {
                "args": [["Content-Type: text/html", "Server : nginx"]],
                "expected": {"content-type": "text/html", "server": "nginx"},
            },
            {"args": [["no colon here"]], "expected": {}},
            {"args": [[]], "expected": {}},
        ],
        "solution": (
            "def parse_headers(lines):\n"
            "    headers = {}\n"
            "    for line in lines:\n"
            '        if ":" not in line:\n'
            "            continue\n"
            '        name, value = line.split(":", 1)\n'
            "        headers[name.strip().lower()] = value.strip()\n"
            "    return headers\n"
        ),
    },
    "hint.l33t4": (
        'if ":" not in line: continue; name, value = line.split(":", 1); '
        "headers[name.strip().lower()] = value.strip()."
    ),
    # ----------------------------------------------- lesson 34 (OS)
    "lesson.l34": {
        "title": "OS: paths, environment and time",
        "intro": (
            "Programs do not live in a vacuum: they read files, check\n"
            "environment variables, measure time. Python tools:\n\n"
            "```python\n"
            "import os\n"
            "from pathlib import Path\n"
            "from datetime import datetime\n"
            "import time\n"
            "\n"
            'path = Path.home() / "students" / "grade.txt"   # a cross-platform path\n'
            'os.environ.get("M7T_HOME", "")     # an environment variable\n'
            "datetime.now().strftime(\"%Y-%m-%d\")  # '2026-12-07'\n"
            "start = time.perf_counter()          # measuring execution time\n"
            "```\n\n"
            "`pathlib` builds a path from parts with `/` and works the\n"
            "same on Windows (`\\`) and Linux (`/`). Environment variables\n"
            "pass settings to a program without changing its code.\n"
            "`strftime` turns a date into a string by a template, and\n"
            "`perf_counter` is the most precise timer for measurements."
        ),
    },
    "task.l34t1": {
        "title": "Building a path from parts",
        "statement": (
            "Implement a function `build_path(folder, name, ext)` that\n"
            "assembles the path `folder/name.ext` with `pathlib.Path` and\n"
            "returns it as a string in POSIX form (the `/` separator, the\n"
            "`as_posix()` method). An empty folder - the path is just the\n"
            "name with the extension.\n\n"
            "```python\n"
            'build_path("docs", "report", "txt")   # \'docs/report.txt\'\n'
            'build_path("", "readme", "md")        # \'readme.md\'\n'
            'build_path("a/b", "f", "csv")         # \'a/b/f.csv\'\n'
            "```\n\n"
            "POSIX form is handy for URLs and tests: the path reads the\n"
            "same on Windows and Linux. Add the extension to the name\n"
            'with `name + "." + ext`.'
        ),
        "tests": [
            {"args": ["docs", "report", "txt"], "expected": "docs/report.txt"},
            {"args": ["", "readme", "md"], "expected": "readme.md"},
            {"args": ["a/b", "f", "csv"], "expected": "a/b/f.csv"},
        ],
        "solution": (
            "from pathlib import Path\n"
            "\n"
            "\n"
            "def build_path(folder, name, ext):\n"
            '    filename = name + "." + ext\n'
            "    if folder:\n"
            "        return (Path(folder) / filename).as_posix()\n"
            "    return Path(filename).as_posix()\n"
        ),
    },
    "hint.l34t1": (
        'filename = name + "." + ext; a non-empty folder - '
        "(Path(folder) / filename).as_posix(), otherwise Path(filename).as_posix(). "
    ),
    "task.l34t2": {
        "title": "Settings in a dictionary",
        "statement": (
            "Program settings often live in the environment - the\n"
            "`os.environ` dictionary. Implement a function\n"
            "`read_setting(env, name, default)` that returns the value of\n"
            "`name` from the `env` dictionary converted to lower case. If\n"
            "the key is missing - return `default` as is (without touching\n"
            "its case).\n\n"
            "```python\n"
            'read_setting({"M7T_MODE": "FAST"}, "M7T_MODE", "slow")\n'
            "# 'fast'\n"
            'read_setting({}, "M7T_MODE", "Auto")   # \'Auto\'\n'
            "```\n\n"
            "The dictionary works like `os.environ`: `env.get(name)`\n"
            "returns the value or `None` when the key is missing."
        ),
        "tests": [
            {
                "args": [{"M7T_MODE": "FAST"}, "M7T_MODE", "slow"],
                "expected": "fast",
            },
            {"args": [{}, "M7T_MODE", "Auto"], "expected": "Auto"},
            {
                "args": [{"A": "MixEd"}, "A", ""],
                "expected": "mixed",
            },
        ],
        "solution": (
            "def read_setting(env, name, default):\n"
            "    value = env.get(name)\n"
            "    if value is None:\n"
            "        return default\n"
            "    return value.lower()\n"
        ),
    },
    "hint.l34t2": ("value = env.get(name); None - return default, otherwise value.lower(). "),
    "task.l34t3": {
        "title": "A date to a string and back",
        "statement": (
            "Implement two functions:\n\n"
            '- `format_day(year, month, day)` - the `"YYYY-MM-DD"` string\n'
            '  from numbers (`strftime("%Y-%m-%d")`);\n'
            "- `parse_day(text)` - the tuple `(year, month, day)` from a\n"
            "  string of that format (`datetime.strptime`).\n\n"
            "```python\n"
            "format_day(2026, 12, 7)          # '2026-12-07'\n"
            'parse_day("2026-12-07")          # (2026, 12, 7)\n'
            "format_day(2026, 3, 5)           # '2026-03-05' (leading zeros!)\n"
            "```\n\n"
            "If the string does not match the format, `strptime` raises a\n"
            "`ValueError` - catch it in `parse_day` and return `None`."
        ),
        "tests": [
            {"args": [2026, 12, 7], "expected": "2026-12-07"},
            {"args": [2026, 3, 5], "expected": "2026-03-05"},
            {"args": [1999, 1, 1], "expected": "1999-01-01"},
        ],
        "solution": (
            "from datetime import datetime\n"
            "\n"
            "\n"
            "def format_day(year, month, day):\n"
            '    return datetime(year, month, day).strftime("%Y-%m-%d")\n'
            "\n"
            "\n"
            "def parse_day(text):\n"
            "    try:\n"
            '        parsed = datetime.strptime(text, "%Y-%m-%d")\n'
            "    except ValueError:\n"
            "        return None\n"
            "    return (parsed.year, parsed.month, parsed.day)\n"
        ),
    },
    "hint.l34t3": (
        'format_day: datetime(year, month, day).strftime("%Y-%m-%d"); parse_day: '
        'strptime(text, "%Y-%m-%d") in try/except ValueError -> None, return '
        "(parsed.year, parsed.month, parsed.day)."
    ),
    "task.l34t4": {
        "title": "Measuring execution time",
        "statement": (
            "Implement a function `is_fast_enough(action, limit_ms)` that\n"
            "measures the execution time of `action()` with the\n"
            "`time.perf_counter()` timer and returns `True` if it took\n"
            "less than `limit_ms` milliseconds, otherwise `False`.\n\n"
            "```python\n"
            "is_fast_enough(lambda: sum(range(1000)), 500)   # True\n"
            "is_fast_enough(lambda: time.sleep(0.2), 100)    # False\n"
            "```\n\n"
            "Milliseconds are seconds multiplied by 1000:\n"
            "`(end - start) * 1000 < limit_ms`."
        ),
        "tests": [
            {"args": ["sum_range", 500], "expected": True},
            {"args": ["sleep_short", 50], "expected": False},
        ],
        "solution": (
            "import time\n"
            "\n"
            "\n"
            "def is_fast_enough(action, limit_ms):\n"
            "    actions = {\n"
            '        "sum_range": lambda: sum(range(1000)),\n'
            '        "sleep_short": lambda: time.sleep(0.2),\n'
            "    }\n"
            "    start = time.perf_counter()\n"
            "    actions[action]()\n"
            "    elapsed = (time.perf_counter() - start) * 1000\n"
            "    return elapsed < limit_ms\n"
        ),
    },
    "hint.l34t4": (
        "start = time.perf_counter(); action(); elapsed = (time.perf_counter() - "
        "start) * 1000; return elapsed < limit_ms. "
    ),
    # ---------------------------------------------------------------- lesson 35
    "lesson.l35": {
        "title": "JSON: a dict to a string and back",
        "intro": (
            "JSON is a text format for exchanging data: this is how programs\n"
            "pass dictionaries, lists, numbers and strings to each other. Almost\n"
            "any web service API replies in JSON. Python handles it with the\n"
            "`json` module:\n\n"
            "```python\n"
            "import json\n"
            "\n"
            'text = json.dumps({"name": "Sonya", "age": 13})\n'
            '# \'{"name": "Sonya", "age": 13}\'\n'
            "data = json.loads(text)   # a dict again\n"
            "```\n\n"
            '`dumps` ("dump string") turns a Python object into a string,\n'
            "`loads` turns the string back into an object. Between the two calls\n"
            'the data "travels" over the network or is stored in files. For a\n'
            "nice human-readable look there is `indent`:\n"
            "`json.dumps(data, indent=2, ensure_ascii=False)` - indentation and\n"
            "real letters instead of `\\uXXXX`.\n\n"
            "The tasks of this lesson do not need files: the same strings are\n"
            "simply written to a file via `f.write(...)` and read via\n"
            "`json.load(f)`."
        ),
    },
    "task.l35t1": {
        "title": "Serializing settings",
        "statement": (
            "Implement a function `to_json(data)` that turns the object `data`\n"
            "(a dict or a list) into a JSON string without extra spaces: keys\n"
            'and values are separated by `": "` and `", "` - that is the\n'
            "standard output of `json.dumps` with default separators.\n\n"
            "```python\n"
            'to_json({"a": 1})         # \'{"a": 1}\'\n'
            "to_json([1, 2])           # '[1, 2]'\n"
            'to_json({"b": 2, "a": 1}) # \'{"b": 2, "a": 1}\' (dict order kept)\n'
            "```\n\n"
            'An empty dict is `"{}"`, an empty list is `"[]"`.'
        ),
        "solution": ("import json\n\n\ndef to_json(data):\n    return json.dumps(data)\n"),
    },
    "task.l35t2": {
        "title": "Reading data from JSON",
        "statement": (
            "Implement a function `from_json(text)` that parses a JSON string\n"
            "into a Python object. If the string is broken (cannot be parsed),\n"
            "return `None`: catch `json.JSONDecodeError`.\n\n"
            "```python\n"
            'from_json("[1, 2, 3]")        # [1, 2, 3]\n'
            'from_json(\'{"x": "y"}\')      # {"x": "y"}\n'
            'from_json("{broken string}")  # None\n'
            'from_json("")                 # None\n'
            "```\n\n"
            "`json.loads` raises `ValueError` too (the parent of\n"
            "`JSONDecodeError`) - catch `ValueError`, it is more reliable."
        ),
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def from_json(text):\n"
            "    try:\n"
            "        return json.loads(text)\n"
            "    except ValueError:\n"
            "        return None\n"
        ),
    },
    "task.l35t3": {
        "title": "Pretty-printing JSON",
        "statement": (
            "Implement a function `pretty_json(data)` that returns JSON with\n"
            "2-space indentation (`indent=2`) and real letters instead of\n"
            "`\\uXXXX` (`ensure_ascii=False`).\n\n"
            "```python\n"
            'pretty_json({"a": 1})\n'
            "# '{\\n  \"a\": 1\\n}'\n"
            "```\n\n"
            "This form is handy for logs and configs: a human can read it\n"
            "without any tools."
        ),
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def pretty_json(data):\n"
            "    return json.dumps(data, indent=2, ensure_ascii=False)\n"
        ),
    },
    "task.l35t4": {
        "title": "Data round trip",
        "statement": (
            "Let us check that data does not get lost while packed: implement\n"
            "a function `roundtrip(data)` that serializes `data` into JSON and\n"
            "immediately parses it back. Return `True` if the result equals\n"
            "the original data, otherwise `False`.\n\n"
            "```python\n"
            'roundtrip({"a": [1, 2]})    # True\n'
            'roundtrip({"t": True})      # True\n'
            "```\n\n"
            "Should the function handle broken data? No: `data` is always a\n"
            "valid Python object, serialization cannot fail."
        ),
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def roundtrip(data):\n"
            "    return json.loads(json.dumps(data)) == data\n"
        ),
    },
    "hint.l35t1": "json.dumps(data) - default separators and order; an empty dict/list gives '{}' and '[]'.",
    "hint.l35t2": "try: return json.loads(text) - except ValueError: return None (JSONDecodeError is a subclass of ValueError).",
    "hint.l35t3": "json.dumps(data, indent=2, ensure_ascii=False) - 2-space indentation and real letters.",
    "hint.l35t4": "return json.loads(json.dumps(data)) == data - pack, unpack and compare.",
    # ---------------------------------------------------------------- lesson 36
    "lesson.l36": {
        "title": "JSON: config files and API data",
        "intro": (
            "Program settings are stored in a JSON file, and API replies are\n"
            "JSON too. The `json` module has file-based versions of its\n"
            "commands:\n\n"
            "```python\n"
            "import json\n"
            "\n"
            'with open("config.json", "w", encoding="utf-8") as f:\n'
            "    json.dump(settings, f, indent=2, ensure_ascii=False)  # object -> file\n"
            "\n"
            'with open("config.json", "r", encoding="utf-8") as f:\n'
            "    settings = json.load(f)   # file -> object\n"
            "```\n\n"
            "JSON types are poorer than Python's: there are numbers, strings,\n"
            "lists, dicts, `true`/`false` (in Python `True`/`False`) and `null`\n"
            "(in Python `None`). Tuples become lists in JSON:\n"
            "`json.loads(json.dumps((1, 2))) == [1, 2]`.\n\n"
            "Let us parse and build typical API data - journal records and\n"
            "surveys. Files are not needed again: the data arrives as strings."
        ),
    },
    "task.l36t1": {
        "title": "Indexing journal records",
        "statement": (
            "An API returns a journal as a list of dicts. Implement a function\n"
            "`index_records(records, key)` that builds a dict:\n"
            "`record[key]` -> the record itself. Skip records without the key.\n"
            "If the same key repeats, the last record wins.\n\n"
            "```python\n"
            "index_records([{'id': 'r1', 'msg': 'a'}, {'id': 'r2', 'msg': 'b'}], 'id')\n"
            "# {'r1': {'id': 'r1', 'msg': 'a'}, 'r2': {'id': 'r2', 'msg': 'b'}}\n"
            "index_records([{'msg': 'a'}], 'id')   # {} (no id key)\n"
            "```"
        ),
        "solution": (
            "def index_records(records, key):\n"
            "    result = {}\n"
            "    for record in records:\n"
            "        if key in record:\n"
            "            result[record[key]] = record\n"
            "    return result\n"
        ),
    },
    "task.l36t2": {
        "title": "Extracting fields",
        "statement": (
            "Implement a function `pluck(records, key)` that returns the list\n"
            "of `record[key]` values over all records that have the key (in\n"
            "the original order).\n\n"
            "```python\n"
            "pluck([{'n': 'A', 's': 1}, {'n': 'B', 's': 2}], 'n')\n"
            "# ['A', 'B']\n"
            "pluck([{'n': 'A'}, {}], 'n')   # ['A']\n"
            "```"
        ),
        "solution": (
            "def pluck(records, key):\n"
            "    return [record[key] for record in records if key in record]\n"
        ),
    },
    "task.l36t3": {
        "title": "Average score from an API reply",
        "statement": (
            "The server sent a JSON string with a list of scores. Implement a\n"
            "function `average_score(text)` that parses the string\n"
            '(`json.loads`), takes the `"scores"` field and returns the\n'
            "average rounded to 2 digits (`round`). An empty list or a broken\n"
            "string - return `0.0` (catch `ValueError` and check for emptiness).\n\n"
            "```python\n"
            "average_score('{\"scores\": [5, 4]}')     # 4.5\n"
            "average_score('{\"scores\": [3, 3, 4]}')  # 3.33\n"
            "average_score('{\"scores\": []}')         # 0.0\n"
            'average_score("broken")                  # 0.0\n'
            "```"
        ),
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def average_score(text):\n"
            "    try:\n"
            "        data = json.loads(text)\n"
            "    except ValueError:\n"
            "        return 0.0\n"
            '    scores = data.get("scores", [])\n'
            "    if not scores:\n"
            "        return 0.0\n"
            "    return round(sum(scores) / len(scores), 2)\n"
        ),
    },
    "task.l36t4": {
        "title": "Loading a settings file",
        "statement": (
            "Implement a function `load_config(path)` that reads a JSON\n"
            "settings file (`json.load`) and returns the dict. If the file is\n"
            "missing or broken, return `None`: catch `FileNotFoundError` and\n"
            "`ValueError` (a broken JSON raises exactly that).\n\n"
            "```python\n"
            'load_config("cfg.json")      # {"theme": "ocean"}\n'
            'load_config("empty.json")    # {} ("{}" inside)\n'
            'load_config("no-such.json")  # None (no file)\n'
            'load_config("broken.json")   # None (not JSON)\n'
            "```\n\n"
            "Saving settings is done with the paired command -\n"
            "`json.dump(settings, f, indent=2, ensure_ascii=False)`; in this\n"
            "task the files are already created by the tests."
        ),
        "tests": [
            {
                "setup_write": ["cfg.json", '{"theme": "ocean", "level": 3}'],
                "args": ["cfg.json"],
                "expected": {"theme": "ocean", "level": 3},
            },
            {"setup_write": ["empty.json", "{}"], "args": ["empty.json"], "expected": {}},
            {"args": ["no-such.json"], "expected": None},
            {"setup_write": ["broken.json", "{oops"], "args": ["broken.json"], "expected": None},
        ],
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def load_config(path):\n"
            "    try:\n"
            '        with open(path, "r", encoding="utf-8") as f:\n'
            "            return json.load(f)\n"
            "    except (FileNotFoundError, ValueError):\n"
            "        return None\n"
        ),
    },
    "hint.l36t1": "for record in records: if key in record: result[record[key]] = record - repeated keys are overwritten by the last record automatically.",
    "hint.l36t2": "A list comprehension with a condition: [record[key] for record in records if key in record].",
    "hint.l36t3": "try: data = json.loads(text) except ValueError: return 0.0; scores = data.get('scores', []); empty - 0.0, otherwise round(sum(scores) / len(scores), 2).",
    "hint.l36t4": 'try: with open(path, "r", encoding="utf-8") as f: return json.load(f) - except (FileNotFoundError, ValueError): return None.',
    # ---------------------------------------------------------------- lesson 37
    "lesson.l37": {
        "title": "CSV: tables and exports",
        "intro": (
            'CSV ("comma-separated values") is a text format for tables: each\n'
            "line of the file is a table row, values are separated by commas.\n"
            "Excel, Google Sheets and almost every database can export it. In\n"
            "Python there is the `csv` module:\n\n"
            "```python\n"
            "import csv\n"
            "\n"
            'with open("marks.csv", "w", encoding="utf-8", newline="") as f:\n'
            "    writer = csv.writer(f)\n"
            '    writer.writerow(["Name", "Score"])\n'
            '    writer.writerow(["Anna", 5])\n'
            "\n"
            'with open("marks.csv", "r", encoding="utf-8", newline="") as f:\n'
            "    for row in csv.reader(f):\n"
            "        print(row)   # ['Name', 'Score'], ['Anna', '5']\n"
            "```\n\n"
            'Important: open CSV files with `newline=""`, otherwise on Windows\n'
            "empty lines appear between rows. `csv.writer` writes lists,\n"
            "`csv.reader` reads lists of strings (numbers arrive as strings!\n"
            "convert them with `int(row[1])`). For tables with a header,\n"
            "`csv.DictReader` is more convenient - rows become dicts like\n"
            '`{"Name": "Anna", "Score": "5"}`.\n\n'
            "Let us parse and build CSV strings: the same module works with\n"
            "strings via `io.StringIO`."
        ),
    },
    "task.l37t1": {
        "title": "Building a CSV row",
        "statement": (
            "Implement a function `to_csv_row(cells)` that builds a single CSV\n"
            "row: values separated by commas, and returns it with a newline at\n"
            "the end. Convert values to strings (`str`).\n\n"
            "```python\n"
            'to_csv_row(["Name", "Score"])   # \'Name,Score\\n\'\n'
            "to_csv_row([\"Vlad\", 5])          # 'Vlad,5\\n'\n"
            "to_csv_row([])                  # '\\n'\n"
            "```"
        ),
        "solution": (
            'def to_csv_row(cells):\n    return ",".join(str(cell) for cell in cells) + "\\n"\n'
        ),
        "tests": [
            {"args": [["Name", "Score"]], "expected": "Name,Score\n"},
            {"args": [["Vlad", 5]], "expected": "Vlad,5\n"},
            {"args": [[]], "expected": "\n"},
        ],
    },
    "task.l37t2": {
        "title": "Parsing a CSV row",
        "statement": (
            "Implement a function `parse_csv_line(line)` that parses a single\n"
            "CSV row (without a trailing newline) into a list of values. The\n"
            "separator is a comma; strip whitespace from each value (`strip`).\n\n"
            "```python\n"
            "parse_csv_line(\"Name,Score\")      # ['Name', 'Score']\n"
            "parse_csv_line(\"Grisha , 5\")         # ['Grisha', '5']\n"
            "parse_csv_line(\"\")                # ['']\n"
            "```\n\n"
            "An empty string gives a list of one empty value - that is how\n"
            '`"".split(",")` works.'
        ),
        "solution": (
            'def parse_csv_line(line):\n    return [cell.strip() for cell in line.split(",")]\n'
        ),
        "tests": [
            {"args": ["Name,Score"], "expected": ["Name", "Score"]},
            {"args": ["Grisha , 5"], "expected": ["Grisha", "5"]},
            {"args": [""], "expected": [""]},
            {"args": ["a,b,c"], "expected": ["a", "b", "c"]},
        ],
    },
    "task.l37t3": {
        "title": "A table into dicts",
        "statement": (
            "A CSV table arrives as two parts: a header and data rows.\n"
            "Implement a function `csv_to_dicts(header, rows)` that builds a\n"
            "list of dicts: `header[i]` is the key, `row[i]` is the value. If a\n"
            "row has fewer values than the header, the missing keys get\n"
            "`None` (use the `dict(zip(header, row))` approach - it keeps only\n"
            "pairs where both sides exist; fill the missing ones yourself).\n\n"
            "```python\n"
            "csv_to_dicts(['n', 's'], [['A', '1'], ['B']])\n"
            "# [{'n': 'A', 's': '1'}, {'n': 'B', 's': None}]\n"
            "```"
        ),
        "solution": (
            "def csv_to_dicts(header, rows):\n"
            "    result = []\n"
            "    for row in rows:\n"
            "        record = dict(zip(header, row))\n"
            "        for name in header:\n"
            "            record.setdefault(name, None)\n"
            "        result.append(record)\n"
            "    return result\n"
        ),
    },
    "task.l37t4": {
        "title": "Sum of a column",
        "statement": (
            "Implement a function `column_sum(rows, index)` that returns the\n"
            "sum of numbers in the column `index`. Values arrive as strings -\n"
            "convert them (`float`); skip an empty value; skip a non-numeric\n"
            'one (`"n/a"`) too (catch `ValueError`).\n\n'
            "```python\n"
            'column_sum([["Anna", "5"], ["Bob", "4"]], 1)   # 9.0\n'
            'column_sum([["Anna", "5"], ["Bob", "n/a"]], 1) # 5.0\n'
            "column_sum([], 0)                              # 0.0\n"
            "```"
        ),
        "tests": [
            {
                "args": [[["Anna", "5"], ["Bob", "4"]], 1],
                "expected": 9.0,
            },
            {
                "args": [[["Anna", "5"], ["Bob", "n/a"]], 1],
                "expected": 5.0,
            },
            {
                "args": [[["Anna", ""], ["Bob", "2.5"]], 1],
                "expected": 2.5,
            },
            {"args": [[], 0], "expected": 0.0},
        ],
        "solution": (
            "def column_sum(rows, index):\n"
            "    total = 0.0\n"
            "    for row in rows:\n"
            "        if index >= len(row):\n"
            "            continue\n"
            "        value = row[index]\n"
            "        if not value.strip():\n"
            "            continue\n"
            "        try:\n"
            "            total += float(value)\n"
            "        except ValueError:\n"
            "            continue\n"
            "    return total\n"
        ),
    },
    "hint.l37t1": '",".join(str(cell) for cell in cells) + "\\n" - join inserts the commas itself.',
    "hint.l37t2": '[cell.strip() for cell in line.split(",")] - split by comma, strip the spaces.',
    "hint.l37t3": "record = dict(zip(header, row)), then for name in header: record.setdefault(name, None) - missing keys get None.",
    "hint.l37t4": "value.strip() empty - continue; try: total += float(value) except ValueError: continue; return total.",
    # ---------------------------------------------------------------- lesson 38
    "lesson.l38": {
        "title": "Decorators: functions around functions",
        "intro": (
            "A function in Python is an object: you can pass it to another\n"
            "function, return it from a function, assign it to a variable.\n"
            "A decorator is a function that takes a function and returns a new\n"
            'one (usually a "wrapper" around it):\n\n'
            "```python\n"
            "def shout(func):\n"
            "    def wrapper(*args, **kwargs):\n"
            "        result = func(*args, **kwargs)\n"
            "        return result.upper()\n"
            "    return wrapper\n"
            "\n"
            "@shout\n"
            "def greet(name):\n"
            '    return "Hello, " + name\n'
            "\n"
            "greet(\"Anna\")   # 'HELLO, ANN'\n"
            "```\n\n"
            "The syntax `@shout` is the same as `greet = shout(greet)`. The\n"
            "wrapper takes `*args, **kwargs` and forwards them - so the\n"
            "decorator fits any function. To keep the original's name and\n"
            "docstring, use `functools.wraps`.\n\n"
            "Decorators are everywhere: `@staticmethod`, caching, timing,\n"
            "access control."
        ),
    },
    "task.l38t1": {
        "title": "A call-counting decorator",
        "statement": (
            "Implement the decorator `count_calls(func)` that counts calls of\n"
            "the decorated function. The counter is stored in the `calls`\n"
            "attribute of the wrapper itself and is available after the calls:\n"
            "`wrapped.calls`.\n\n"
            "```python\n"
            "@count_calls\n"
            "def double(n):\n"
            "    return n * 2\n"
            "\n"
            "double(1); double(5)\n"
            "double.calls   # 2\n"
            "```\n\n"
            "Inside the wrapper increment the counter and return the result\n"
            "of the original unchanged."
        ),
        "tests": [
            {"args": [1], "expected": 2},
            {"args": [5], "expected": 10},
            {"args": [0], "expected": 0},
        ],
        "solution": (
            "def count_calls(func):\n"
            "    def wrapper(*args, **kwargs):\n"
            "        wrapper.calls += 1\n"
            "        return func(*args, **kwargs)\n"
            "\n"
            "    wrapper.calls = 0\n"
            "    return wrapper\n"
            "\n"
            "\n"
            "@count_calls\n"
            "def double(n):\n"
            "    return n * 2\n"
        ),
    },
    "task.l38t2": {
        "title": "Decorator with an uppercase result",
        "statement": (
            "Implement the decorator `uppercase_result(func)`: every string\n"
            "result of the decorated function is returned in uppercase.\n"
            "Non-string results (numbers, lists) pass through unchanged.\n\n"
            "```python\n"
            "@uppercase_result\n"
            "def greet(name):\n"
            '    return "Hello, " + name\n'
            "\n"
            "greet(\"Sonya\")     # 'HELLO, SONYA'\n"
            "@uppercase_result\n"
            "def square(n):\n"
            "    return n * n\n"
            "square(3)        # 9 (a number is untouched)\n"
            "```\n\n"
            "Type check: `isinstance(result, str)`."
        ),
        "tests": [
            {"args": ["Sonya"], "expected": "HELLO, SONYA"},
            {"args": ["bob"], "expected": "HELLO, BOB"},
        ],
        "solution": (
            "def uppercase_result(func):\n"
            "    def wrapper(*args, **kwargs):\n"
            "        result = func(*args, **kwargs)\n"
            "        if isinstance(result, str):\n"
            "            return result.upper()\n"
            "        return result\n"
            "\n"
            "    return wrapper\n"
            "\n"
            "\n"
            "@uppercase_result\n"
            "def greet(name):\n"
            '    return "Hello, " + name\n'
        ),
    },
    "task.l38t3": {
        "title": "A logging decorator",
        "statement": (
            "Implement the decorator `log_calls(func)`: before each call it\n"
            'appends the line `"name: arg1, arg2"` to the list `wrapper.log`\n'
            "and returns the function result unchanged. Arguments in the entry\n"
            "are converted with `str(...)` and joined with a comma and space.\n\n"
            "```python\n"
            "@log_calls\n"
            "def add(a, b):\n"
            "    return a + b\n"
            "\n"
            "add(1, 2)      # 3\n"
            "add.log        # ['add: 1, 2']\n"
            "```\n\n"
            "Positional arguments arrive in `*args`: the entry is\n"
            '`func.__name__ + ": " + ", ".join(str(a) for a in args).`'
        ),
        "tests": [
            {"args": [1, 2], "expected": 3},
            {"args": [10, 20], "expected": 30},
        ],
        "solution": (
            "def log_calls(func):\n"
            "    def wrapper(*args, **kwargs):\n"
            '        entry = func.__name__ + ": " + ", ".join(\n'
            "            str(argument) for argument in args\n"
            "        )\n"
            "        wrapper.log.append(entry)\n"
            "        return func(*args, **kwargs)\n"
            "\n"
            "    wrapper.log = []\n"
            "    return wrapper\n"
            "\n"
            "\n"
            "@log_calls\n"
            "def add(a, b):\n"
            "    return a + b\n"
        ),
    },
    "task.l38t4": {
        "title": "A caching decorator",
        "statement": (
            "Implement the decorator `memoize(func)` that caches results by\n"
            "positional arguments: a repeated call with the same arguments\n"
            "does not recompute the function but takes the value from the\n"
            "dict `wrapper.cache` (the key is the tuple `args`).\n\n"
            "```python\n"
            "calls = 0\n"
            "@memoize\n"
            "def slow_square(n):\n"
            "    global calls\n"
            "    calls += 1\n"
            "    return n * n\n"
            "\n"
            "slow_square(4)   # 16 (computed)\n"
            "slow_square(4)   # 16 (from cache, calls == 1)\n"
            "```\n\n"
            "Pattern: if the key is not in the cache - compute and store,\n"
            "then return from the cache."
        ),
        "tests": [
            {"args": [4], "expected": 16},
            {"args": [7], "expected": 49},
            {"args": [0], "expected": 0},
        ],
        "solution": (
            "def memoize(func):\n"
            "    def wrapper(*args):\n"
            "        if args not in wrapper.cache:\n"
            "            wrapper.cache[args] = func(*args)\n"
            "        return wrapper.cache[args]\n"
            "\n"
            "    wrapper.cache = {}\n"
            "    return wrapper\n"
            "\n"
            "\n"
            "calls = 0\n"
            "\n"
            "\n"
            "@memoize\n"
            "def slow_square(n):\n"
            "    global calls\n"
            "    calls += 1\n"
            "    return n * n\n"
        ),
    },
    "hint.l38t1": "The wrapper does wrapper.calls += 1 and returns func(*args, **kwargs); remember wrapper.calls = 0 before return wrapper.",
    "hint.l38t2": "result = func(...); if isinstance(result, str): return result.upper() - otherwise return result as is.",
    "hint.l38t3": 'wrapper.log = [] in advance; in the wrapper entry = func.__name__ + ": " + ", ".join(str(a) for a in args), append and return the result of func.',
    "hint.l38t4": "wrapper.cache = {}; the key is the tuple args: if args not in wrapper.cache - compute and store; return from the cache.",
    # ---------------------------------------------------------------- lesson 39
    "lesson.l39": {
        "title": "Generators: lazy sequences",
        "intro": (
            "A generator is a function with `yield`: it returns values one at\n"
            "a time, on demand, and remembers its state between calls. A list\n"
            "is built entirely and sits in memory; a generator produces values\n"
            '"on the fly" - you can process even a billion of them:\n\n'
            "```python\n"
            "def countdown(n):\n"
            "    while n > 0:\n"
            "        yield n\n"
            "        n -= 1\n"
            "\n"
            "for value in countdown(3):\n"
            "    print(value)      # 3, 2, 1\n"
            "\n"
            "squares = (x * x for x in range(5))   # a generator expression\n"
            "sum(squares)                          # 30\n"
            "```\n\n"
            'When the function reaches `yield` it "falls asleep" and hands\n'
            "out the value; the next request (`next()` or a loop step) resumes\n"
            "it from the stopping point. After the function ends the generator\n"
            "raises `StopIteration` - the `for` loop catches it itself.\n\n"
            "Generators are the basis of data pipelines and reading large\n"
            "files line by line."
        ),
    },
    "task.l39t1": {
        "title": "A countdown generator",
        "statement": (
            "Implement the generator `countdown(n)`: it yields numbers from\n"
            "`n` down to 1 in descending order and finishes. `n` below 1 -\n"
            "yields nothing.\n\n"
            "```python\n"
            "list(countdown(3))   # [3, 2, 1]\n"
            "list(countdown(1))   # [1]\n"
            "list(countdown(0))   # []\n"
            "```\n\n"
            "A single `while` loop with `yield` inside is enough.\n\n"
            "For the automatic check also write the wrapper function\n"
            "`run_countdown(n)` (it has no `yield` itself): it calls\n"
            "`countdown(n)` and returns the list of yielded values, just like\n"
            "`list(...)` does."
        ),
        "tests": [
            {"args": [3], "expected": [3, 2, 1]},
            {"args": [1], "expected": [1]},
            {"args": [0], "expected": []},
            {"args": [5], "expected": [5, 4, 3, 2, 1]},
        ],
        "solution": (
            "def countdown(n):\n"
            "    while n >= 1:\n"
            "        yield n\n"
            "        n -= 1\n"
            "\n"
            "\n"
            "def run_countdown(n):\n"
            "    return list(countdown(n))\n"
        ),
    },
    "task.l39t2": {
        "title": "An endless Fibonacci sequence",
        "statement": (
            "Implement the generator `fibonacci()` that yields Fibonacci\n"
            "numbers endlessly: 1, 1, 2, 3, 5, 8, ... Take the first N values\n"
            "from it via `itertools.islice` - an endless generator is safe as\n"
            "long as you take a finite amount.\n\n"
            "```python\n"
            "from itertools import islice\n"
            "\n"
            "list(islice(fibonacci(), 6))   # [1, 1, 2, 3, 5, 8]\n"
            "```\n\n"
            "The classic: two numbers a, b = 1, 1; in the loop yield a,\n"
            "then a, b = b, a + b.\n\n"
            "For the automatic check also write the wrapper function\n"
            "`first_fibs(n)` (without `yield`): it returns the list of the\n"
            "first `n` Fibonacci numbers from the generator - via\n"
            "`itertools.islice`."
        ),
        "tests": [
            {"args": [6], "expected": [1, 1, 2, 3, 5, 8]},
            {"args": [1], "expected": [1]},
            {"args": [0], "expected": []},
        ],
        "solution": (
            "from itertools import islice\n"
            "\n"
            "\n"
            "def fibonacci():\n"
            "    a, b = 1, 1\n"
            "    while True:\n"
            "        yield a\n"
            "        a, b = b, a + b\n"
            "\n"
            "\n"
            "def first_fibs(n):\n"
            "    return list(islice(fibonacci(), n))\n"
        ),
    },
    "task.l39t3": {
        "title": "A filtering generator",
        "statement": (
            "Implement the generator `evens(items)`: it takes an iterable and\n"
            "yields only the even numbers from it (lazily, one by one).\n\n"
            "```python\n"
            "list(evens([1, 2, 3, 4, 5, 6]))   # [2, 4, 6]\n"
            "list(evens([1, 3]))               # []\n"
            "```\n\n"
            'This is a "pipeline": a filtering generator can sit between the\n'
            "source and the consumer, and no lists are created.\n\n"
            "For the automatic check also write the wrapper function\n"
            "`pick_evens(items)` (without `yield`): it returns the list of\n"
            "evens from `evens(items)`."
        ),
        "tests": [
            {"args": [[1, 2, 3, 4, 5, 6]], "expected": [2, 4, 6]},
            {"args": [[1, 3]], "expected": []},
            {"args": [[]], "expected": []},
            {"args": [[2, 2]], "expected": [2, 2]},
        ],
        "solution": (
            "def evens(items):\n"
            "    for item in items:\n"
            "        if item % 2 == 0:\n"
            "            yield item\n"
            "\n"
            "\n"
            "def pick_evens(items):\n"
            "    return list(evens(items))\n"
        ),
    },
    "task.l39t4": {
        "title": "Slicing a sequence into chunks",
        "statement": (
            "Implement the generator `chunks(items, size)`: it cuts a list\n"
            "into chunks of `size` elements and yields them as lists. The last\n"
            "chunk may be smaller. `size` below 1 - yields nothing.\n\n"
            "```python\n"
            "list(chunks([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]\n"
            "list(chunks([], 3))                # []\n"
            "list(chunks([1, 2], 0))            # []\n"
            "```\n\n"
            "Slices with a step: `items[start:start + size]` until `start`\n"
            "reaches the end.\n\n"
            "For the automatic check also write the wrapper function\n"
            "`cut_chunks(items, size)` (without `yield`): it returns the list\n"
            "of chunks from `chunks(items, size)`."
        ),
        "tests": [
            {"args": [[1, 2, 3, 4, 5], 2], "expected": [[1, 2], [3, 4], [5]]},
            {"args": [[], 3], "expected": []},
            {"args": [[1, 2], 0], "expected": []},
            {"args": [[1, 2, 3], 5], "expected": [[1, 2, 3]]},
        ],
        "solution": (
            "def chunks(items, size):\n"
            "    if size < 1:\n"
            "        return\n"
            "    for start in range(0, len(items), size):\n"
            "        yield items[start : start + size]\n"
            "\n"
            "\n"
            "def cut_chunks(items, size):\n"
            "    return list(chunks(items, size))\n"
        ),
    },
    "hint.l39t1": "while n >= 1: yield n; n -= 1 - the generator ends when the loop is over.",
    "hint.l39t2": "a, b = 1, 1; while True: yield a; a, b = b, a + b - an endless generator; the first_fibs wrapper via itertools.islice.",
    "hint.l39t3": "for item in items: if item % 2 == 0: yield item - yield inside a loop makes the function a generator.",
    "hint.l39t4": "if size < 1: return; for start in range(0, len(items), size): yield items[start:start + size].",
    # ---------------------------------------------------------------- lesson 40
    "lesson.l40": {
        "title": "Context managers: with from the inside",
        "intro": (
            "The `with` statement does more than close files - it is a general\n"
            "protocol for resource management. Any object with `__enter__` and\n"
            "`__exit__` methods is a context manager: on entering the block\n"
            "`__enter__` is called (its value lands in `as`), on leaving -\n"
            "`__exit__`, even if an exception happened inside the block:\n\n"
            "```python\n"
            "class Timer:\n"
            "    def __enter__(self):\n"
            "        self.start = time.perf_counter()\n"
            "        return self          # this lands in `as`\n"
            "\n"
            "    def __exit__(self, exc_type, exc, tb):\n"
            "        self.elapsed = time.perf_counter() - self.start\n"
            "        return False         # False = do not silence exceptions\n"
            "\n"
            "with Timer() as timer:\n"
            "    sum(range(1000))\n"
            "timer.elapsed   # seconds\n"
            "```\n\n"
            "If `__exit__` returns `True`, the exception is considered handled\n"
            "and does not escape. Writing such classes is easier with the\n"
            "`@contextmanager` decorator from `contextlib` - a function with\n"
            "`yield` before and after the block."
        ),
    },
    "task.l40t1": {
        "title": "A counter of active blocks",
        "statement": (
            "Implement the class `BlockCounter` - a context manager counting\n"
            "how many `with` blocks are open right now. `__enter__` increments\n"
            "`count`, on exit it decrements. The `count` value is an attribute\n"
            "of the object.\n\n"
            "```python\n"
            "counter = BlockCounter()\n"
            "with counter:\n"
            "    counter.count   # 1\n"
            "counter.count     # 0\n"
            "```\n\n"
            "`__exit__` takes three arguments (exception type, exception,\n"
            "traceback) and returns `False`.\n\n"
            "For the automatic check also write the function `nested_counts(n)`:\n"
            "it creates one shared `BlockCounter`, opens `n` nested `with`\n"
            "blocks (recursively) and collects the `counter.count` values on\n"
            "each level - from the outermost to the innermost, then returns\n"
            "the list of values together with the number after leaving all\n"
            "the blocks."
        ),
        "tests": [
            {"args": [1], "expected": [1, 0]},
            {"args": [3], "expected": [1, 2, 3, 0]},
            {"args": [0], "expected": [0]},
        ],
        "solution": (
            "class BlockCounter:\n"
            "    def __init__(self):\n"
            "        self.count = 0\n"
            "\n"
            "    def __enter__(self):\n"
            "        self.count += 1\n"
            "        return self\n"
            "\n"
            "    def __exit__(self, exc_type, exc, tb):\n"
            "        self.count -= 1\n"
            "        return False\n"
            "\n"
            "\n"
            "def nested_counts(n):\n"
            "    counter = BlockCounter()\n"
            "    counts = []\n"
            "\n"
            "    def open_level(depth):\n"
            "        if depth == 0:\n"
            "            return\n"
            "        with counter:\n"
            "            counts.append(counter.count)\n"
            "            open_level(depth - 1)\n"
            "\n"
            "    open_level(n)\n"
            "    return counts + [counter.count]\n"
        ),
    },
    "task.l40t2": {
        "title": "A collecting manager",
        "statement": (
            "Implement the class `Collector` - a context manager collecting\n"
            "values added inside the block into the list `items`. The method\n"
            "`add(value)` puts the value into the list (works only inside the\n"
            "block: before `with` adding is not allowed - it returns `False`);\n"
            "on leaving the block `items` is cleared.\n\n"
            "```python\n"
            "c = Collector()\n"
            "with c:\n"
            '    c.add("a")\n'
            '    c.add("b")\n'
            "    c.items       # ['a', 'b']\n"
            "c.items           # [] (cleared on exit)\n"
            'c.add("x")        # False (outside the block)\n'
            "```\n\n"
            "For the automatic check also write the function `collect_two(a,\n"
            "b)`: it opens a block, adds `a` and `b` and returns a tuple of\n"
            "(the items inside the block, whether the third add call outside\n"
            "the block succeeded)."
        ),
        "tests": [
            {"args": ["a", "b"], "expected": [["a", "b"], False]},
            {"args": [1, 2], "expected": [[1, 2], False]},
            {"args": ["", 0], "expected": [["", 0], False]},
        ],
        "solution": (
            "class Collector:\n"
            "    def __init__(self):\n"
            "        self.items = []\n"
            "        self.active = False\n"
            "\n"
            "    def add(self, value):\n"
            "        if not self.active:\n"
            "            return False\n"
            "        self.items.append(value)\n"
            "        return True\n"
            "\n"
            "    def __enter__(self):\n"
            "        self.active = True\n"
            "        return self\n"
            "\n"
            "    def __exit__(self, exc_type, exc, tb):\n"
            "        self.active = False\n"
            "        self.items = []\n"
            "        return False\n"
            "\n"
            "\n"
            "def collect_two(a, b):\n"
            "    collector = Collector()\n"
            "    with collector:\n"
            "        collector.add(a)\n"
            "        collector.add(b)\n"
            "        inside = list(collector.items)\n"
            "    return [inside, collector.add(b)]\n"
        ),
    },
    "task.l40t3": {
        "title": "A manager via @contextmanager",
        "statement": (
            "Implement, via the `@contextmanager` decorator (module\n"
            "`contextlib`), the manager `suppress_errors` that silences any\n"
            "exception inside the block: the code after the failing line runs,\n"
            "the exception does not escape.\n\n"
            "```python\n"
            "from contextlib import contextmanager\n"
            "\n"
            "@contextmanager\n"
            "def suppress_errors():\n"
            "    try:\n"
            "        yield\n"
            "    except Exception:\n"
            "        pass\n"
            "\n"
            "with suppress_errors():\n"
            "    1 / 0        # does not crash\n"
            'print("reached")  # printed\n'
            "```\n\n"
            "A function with `yield` becomes a manager: the code before\n"
            "`yield` is `__enter__`, after it - `__exit__`.\n\n"
            "For the automatic check also write the function `safe_divide(a,\n"
            "b)`: it divides `a` by `b` inside `with suppress_errors():` and\n"
            'returns the result, or the string "error" on division by zero.'
        ),
        "tests": [
            {"args": [10, 2], "expected": 5.0},
            {"args": [9, 3], "expected": 3.0},
            {"args": [1, 0], "expected": "error"},
        ],
        "solution": (
            "from contextlib import contextmanager\n"
            "\n"
            "\n"
            "@contextmanager\n"
            "def suppress_errors():\n"
            "    try:\n"
            "        yield\n"
            "    except Exception:\n"
            "        pass\n"
            "\n"
            "\n"
            "def safe_divide(a, b):\n"
            "    with suppress_errors():\n"
            "        return a / b\n"
            '    return "error"\n'
        ),
    },
    "task.l40t4": {
        "title": "Final project: a data pipeline",
        "statement": (
            "Put everything you have learned together. Implement the function\n"
            "`top_scores(text)` that takes a JSON string like\n"
            '`{"scores": [5, 4, ...]}` and returns a report string: the top-3\n'
            "scores comma-separated in descending order in the format\n"
            '"Top-3: 5, 4, 3". If there are fewer than three scores - as many\n'
            'as there are; a broken string or an empty list - return "Top-3: -".\n\n'
            "```python\n"
            'top_scores(\'{"scores": [4, 5, 3, 5]}\')   # "Top-3: 5, 5, 4"\n'
            'top_scores(\'{"scores": [2]}\')           # "Top-3: 2"\n'
            'top_scores("{oops}")                     # "Top-3: -"\n'
            "```\n\n"
            "Inside: `json.loads` in try/except, `sorted(..., reverse=True)`,\n"
            'the slice `[:3]` and `", ".join` with `str` for every number.'
        ),
        "tests": [
            {"args": ['{"scores": [4, 5, 3, 5]}'], "expected": "Top-3: 5, 5, 4"},
            {"args": ['{"scores": [2]}'], "expected": "Top-3: 2"},
            {"args": ['{"scores": []}'], "expected": "Top-3: -"},
            {"args": ["{oops}"], "expected": "Top-3: -"},
        ],
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def top_scores(text):\n"
            "    try:\n"
            "        data = json.loads(text)\n"
            "    except ValueError:\n"
            '        return "Top-3: -"\n'
            '    scores = sorted(data.get("scores", []), reverse=True)[:3]\n'
            "    if not scores:\n"
            '        return "Top-3: -"\n'
            '    return "Top-3: " + ", ".join(str(s) for s in scores)\n'
        ),
    },
    "hint.l40t1": "__enter__: count += 1, return self; __exit__: count -= 1, return False. nested_counts: recursion with with counter inside - append(counter.count) on each level.",
    "hint.l40t2": "add returns False when not self.active; __enter__ sets active = True, __exit__ - False and items = []. collect_two returns [inside, collector.add(b)] after the block.",
    "hint.l40t3": "try: yield except Exception: pass under @contextmanager. safe_divide: with suppress_errors(): return a / b; after the block return 'error'.",
    "hint.l40t4": "json.loads in try/except ValueError; sorted(scores, reverse=True)[:3]; empty or broken JSON - 'Top-3: -', else 'Top-3: ' + ', '.join(str(s) ...).",
    # ---------------------------------------------------------------- lesson 41
    "lesson.l41": {
        "title": "Mini projects",
        "intro": (
            "Five short integrative tasks: dictionaries, sorting, strings, and CSV.\n"
            "Student names match the rest of the course.\n\n"
            "This is a **bonus** lesson: open from the start and not required\n"
            "for the certificate."
        ),
    },
    "task.l41t1": {
        "title": "Class journal",
        "statement": (
            "Implement `class_journal(records)` where `records` is a list of\n"
            "tuples `(name, grade)`. Return a dict mapping each name to the\n"
            "list of that student's grades (in order of appearance).\n\n"
            "```python\n"
            'class_journal([("Anna", 5), ("Boris", 4), ("Anna", 3)])\n'
            '# {"Anna": [5, 3], "Boris": [4]}\n'
            "```"
        ),
        "tests": [
            {
                "args": [[("Anna", 5), ("Boris", 4), ("Anna", 3)]],
                "expected": {"Anna": [5, 3], "Boris": [4]},
            },
            {"args": [[("Vlad", 5)]], "expected": {"Vlad": [5]}},
            {"args": [[]], "expected": {}},
        ],
        "solution": (
            "def class_journal(records):\n"
            "    journal = {}\n"
            "    for name, grade in records:\n"
            "        journal.setdefault(name, []).append(grade)\n"
            "    return journal\n"
        ),
    },
    "task.l41t2": {
        "title": "Honor roll",
        "statement": (
            "Implement `honor_roll(records, min_grade)`. Given `(name, grade)`\n"
            "tuples, return a **sorted** list of names with grade **at least**\n"
            "`min_grade` (each name at most once).\n\n"
            "```python\n"
            'honor_roll([("Vlad", 5), ("Ilya", 3), ("Vlad", 4)], 4)\n'
            "# ['Vlad']\n"
            "honor_roll([(\"Kolya\", 4), (\"Vlad\", 5)], 4)  # ['Kolya', 'Vlad']\n"
            "```"
        ),
        "tests": [
            {
                "args": [[("Vlad", 5), ("Ilya", 3), ("Vlad", 4)], 4],
                "expected": ["Vlad"],
            },
            {
                "args": [[("Kolya", 4), ("Vlad", 5)], 4],
                "expected": ["Kolya", "Vlad"],
            },
            {"args": [[("Vera", 2)], 5], "expected": []},
        ],
        "solution": (
            "def honor_roll(records, min_grade):\n"
            "    names = {name for name, grade in records if grade >= min_grade}\n"
            "    return sorted(names)\n"
        ),
    },
    "task.l41t3": {
        "title": "Export to CSV",
        "statement": (
            "Implement `export_grades(records)`: turn a list of `(name, grade)`\n"
            "into one CSV string **without a header**: lines `name,grade`\n"
            "separated by `\\n`. Names follow first appearance in `records`.\n\n"
            "```python\n"
            'export_grades([("Vlad", 5), ("Kolya", 4)])\n'
            "# 'Vlad,5\\nKolya,4\\n'\n"
            "```"
        ),
        "tests": [
            {"args": [[("Vlad", 5), ("Kolya", 4)]], "expected": "Vlad,5\nKolya,4\n"},
            {"args": [[("Dashaa", 3)]], "expected": "Dashaa,3\n"},
            {"args": [[]], "expected": ""},
        ],
        "solution": (
            "def export_grades(records):\n"
            '    lines = [f"{name},{grade}" for name, grade in records]\n'
            '    return "\\n".join(lines) + ("\\n" if lines else "")\n'
        ),
    },
    "task.l41t4": {
        "title": "Top average grade",
        "statement": (
            "Implement `top_student(records)`: from `(name, grade)` pairs find\n"
            "the student with the highest **average** grade. On a tie return\n"
            "the name that comes first alphabetically (`sorted`). Empty list —\n"
            "`None`.\n\n"
            "```python\n"
            'top_student([("Anna", 5), ("Boris", 4), ("Anna", 3)])\n'
            "# 'Anna'  (both averages 4.0 — earlier in alphabet wins)\n"
            'top_student([("Boris", 4), ("Anna", 4)])  # "Anna"\n'
            'top_student([("Boris", 5), ("Anna", 4)])  # "Boris"\n'
            "top_student([])  # None\n"
            "```"
        ),
        "tests": [
            {
                "args": [[("Anna", 5), ("Boris", 4), ("Anna", 3)]],
                "expected": "Anna",
            },
            {"args": [[("Boris", 4), ("Anna", 4)]], "expected": "Anna"},
            {"args": [[("Boris", 5), ("Anna", 4)]], "expected": "Boris"},
            {"args": [[]], "expected": None},
        ],
        "solution": (
            "def top_student(records):\n"
            "    if not records:\n"
            "        return None\n"
            "    totals = {}\n"
            "    counts = {}\n"
            "    for name, grade in records:\n"
            "        totals[name] = totals.get(name, 0) + grade\n"
            "        counts[name] = counts.get(name, 0) + 1\n"
            "    return min(\n"
            "        totals,\n"
            "        key=lambda name: (-totals[name] / counts[name], name),\n"
            "    )\n"
        ),
    },
    "task.l41t5": {
        "title": "Import from CSV",
        "statement": (
            "Implement `parse_grades_csv(text)`: the reverse of `export_grades` —\n"
            "headerless text with exactly one comma per line (`name,grade`;\n"
            "no commas in names). Returns `(name, grade)` tuples in line order.\n"
            "Skip whitespace-only lines. Empty or all-whitespace input — `[]`.\n\n"
            "```python\n"
            'parse_grades_csv("Anna,5\\nBoris,4\\n")\n'
            "# [('Anna', 5), ('Boris', 4)]\n"
            'parse_grades_csv("")  # []\n'
            'parse_grades_csv(" \\n ")  # []  (whitespace only)\n'
            'parse_grades_csv("   ")    # []\n'
            "```\n\n"
            "**Libraries:** standard Python only (`str.split`).\n"
        ),
        "tests": [
            {
                "args": ["Anna,5\nBoris,4\n"],
                "expected": [("Anna", 5), ("Boris", 4)],
            },
            {"args": ["Vera,3\n"], "expected": [("Vera", 3)]},
            {"args": ["Anna,5\n\nBoris,4\n"], "expected": [("Anna", 5), ("Boris", 4)]},
            {"args": [" \n "], "expected": []},
            {"args": ["   "], "expected": []},
            {"args": [""], "expected": []},
        ],
        "solution": (
            "def parse_grades_csv(text):\n"
            "    if not text or not text.strip():\n"
            "        return []\n"
            "    records = []\n"
            "    for line in text.splitlines():\n"
            "        if not line.strip():\n"
            "            continue\n"
            "        name, grade_text = line.split(',', 1)\n"
            "        records.append((name, int(grade_text)))\n"
            "    return records\n"
        ),
    },
    "hint.l41t5": (
        "if not text or not text.strip(): return []. for line in splitlines(): "
        "skip blank lines; split(',', 1), int(...). One comma per line like export_grades."
    ),
    "hint.l41t4": (
        "Empty list — None. Per-name totals/counts. Highest average wins; "
        "on a tie, alphabetically first — min(names, key=lambda n: (-avg, n))."
    ),
    "hint.l41t1": "Dict of lists: journal.setdefault(name, []).append(grade) in a loop.",
    "hint.l41t2": "Set of names with grade >= min_grade, then return sorted(names).",
    "hint.l41t3": "Lines f'{name},{grade}', join with '\\n', add trailing '\\n' if non-empty.",
    "lesson.l42": {
        "title": "Monitoring: memory, CPU, network and GPU",
        "intro": (
            "Monitoring looks at a **snapshot**: memory in use, CPU load,\n"
            "whether Ethernet is up, and how much VRAM the adapters report.\n"
            "The tasks compute an answer from numbers you pass in, so the\n"
            "check does not depend on your computer. In the editor you can\n"
            "import installed libraries and take your own snapshot with Run:\n\n"
            "```python\n"
            "import psutil  # pip install psutil\n"
            "\n"
            "mem = psutil.virtual_memory()\n"
            "print(mem.percent)          # RAM, %\n"
            "print(psutil.cpu_count())   # logical CPU cores\n"
            "```\n\n"
            "For an NVIDIA GPU, if `nvidia-ml-py` is installed: `import pynvml`.\n"
            "A full memory test writes patterns across all RAM and runs as a\n"
            "separate boot program, not as an import inside the trainer.\n"
            "Here you only check a checksum of a short sample.\n\n"
            "If an `import` raises `ModuleNotFoundError`, the trainer\n"
            "suggests a `pip install` command for **this** Python.\n"
            "In the terminal: `maestro7it-trainer --packages`.\n\n"
            "**pcinfo examples:** `examples/pcinfo/sysinfo.py` and `netinfo.py`\n"
            "— system and network reports on stdlib only.\n\n"
            'Install: `pip install "maestro7it-trainer[monitoring]"` — psutil;\n'
            '`pip install "maestro7it-trainer[gpu]"` — NVIDIA GPU (pynvml).\n\n'
            "Libraries are **not required** for checking: every answer is\n"
            "computed from the numbers in the statement."
        ),
    },
    "task.l42t1": {
        "title": "How much RAM is used",
        "statement": (
            "Implement `memory_percent(used, total)`: the share of used\n"
            "memory in percent, rounded to an integer (`round`).\n"
            "`used` and `total` are bytes. If `total` is not positive or\n"
            "`used` is negative, return `None`.\n\n"
            "```python\n"
            "memory_percent(8, 16)   # 50\n"
            "memory_percent(1, 0)    # None\n"
            "```\n\n"
            "**Libraries (optional):** `import psutil` →\n"
            "`psutil.virtual_memory()` — fields `used`, `total`,\n"
            "`percent` (bytes and %).\n"
        ),
        "tests": [
            {"args": [8, 16], "expected": 50},
            {"args": [0, 16], "expected": 0},
            {"args": [16, 16], "expected": 100},
            {"args": [1, 3], "expected": 33},
            {"args": [1, 0], "expected": None},
            {"args": [-1, 16], "expected": None},
        ],
        "solution": (
            "def memory_percent(used, total):\n"
            "    if total <= 0 or used < 0:\n"
            "        return None\n"
            "    return round(used * 100 / total)\n"
        ),
    },
    "hint.l42t1": "If total <= 0 or used < 0 return None, otherwise round(used * 100 / total).",
    "task.l42t2": {
        "title": "CPU load label",
        "statement": (
            "Implement `cpu_label(percent)` for a processor load from 0 to 100:\n\n"
            '- below 20 — `"idle"`\n'
            '- from 20 inclusive up to but not including 80 — `"normal"`\n'
            '- 80 and above — `"busy"`\n\n'
            "A number outside 0…100 is `None`.\n\n"
            "```python\n"
            "cpu_label(5)     # 'idle'\n"
            "cpu_label(80)    # 'busy'\n"
            "cpu_label(120)   # None\n"
            "```\n\n"
            "**Libraries (optional):** `psutil.cpu_percent(interval=1)` —\n"
            "current CPU load in percent.\n"
        ),
        "tests": [
            {"args": [0], "expected": "idle"},
            {"args": [19], "expected": "idle"},
            {"args": [20], "expected": "normal"},
            {"args": [79], "expected": "normal"},
            {"args": [80], "expected": "busy"},
            {"args": [100], "expected": "busy"},
            {"args": [-1], "expected": None},
            {"args": [101], "expected": None},
        ],
        "solution": (
            "def cpu_label(percent):\n"
            "    if percent < 0 or percent > 100:\n"
            "        return None\n"
            "    if percent < 20:\n"
            "        return 'idle'\n"
            "    if percent < 80:\n"
            "        return 'normal'\n"
            "    return 'busy'\n"
        ),
    },
    "hint.l42t2": "Outside 0…100 return None; below 20 idle, below 80 normal, otherwise busy.",
    "task.l42t3": {
        "title": "Checksum of a memory sample",
        "statement": (
            "Implement `memory_sample_ok(values, checksum)`.\n"
            "Add the list modulo 256 and compare with `checksum`.\n"
            "An empty list is valid only when `checksum == 0`.\n\n"
            "This is a short integrity check, not a Memtest pass over all RAM.\n\n"
            "```python\n"
            "memory_sample_ok([1, 2, 3], 6)    # True\n"
            "memory_sample_ok([300], 44)       # True  (300 % 256 == 44)\n"
            "memory_sample_ok([], 0)           # True\n"
            "```\n\n"
            "**Libraries:** standard Python only; no third-party pip package.\n"
        ),
        "tests": [
            {"args": [[1, 2, 3], 6], "expected": True},
            {"args": [[1, 2, 3], 7], "expected": False},
            {"args": [[300], 44], "expected": True},
            {"args": [[], 0], "expected": True},
            {"args": [[], 1], "expected": False},
            {"args": [[255, 1], 0], "expected": True},
        ],
        "solution": (
            "def memory_sample_ok(values, checksum):\n"
            "    total = 0\n"
            "    for item in values:\n"
            "        total = (total + item) % 256\n"
            "    return total == checksum\n"
        ),
    },
    "hint.l42t3": "Running total modulo 256: total = (total + item) % 256, then compare with checksum.",
    "task.l42t4": {
        "title": "Ethernet link",
        "statement": (
            "Implement `link_report(up, speed_mbps)`.\n"
            'If the link is down, return `"down"`.\n'
            'Otherwise return `"up {speed} Mbit/s"`.\n\n'
            "```python\n"
            "link_report(False, 1000)   # 'down'\n"
            "link_report(True, 1000)    # 'up 1000 Mbit/s'\n"
            "```\n\n"
            "**Libraries (optional):** `psutil.net_if_stats()` — fields `isup` and\n"
            "`speed` (bits/s; divide by 1_000_000 for Mbit/s). Interface names\n"
            "vary by OS.\n"
        ),
        "tests": [
            {"args": [False, 1000], "expected": "down"},
            {"args": [False, 0], "expected": "down"},
            {"args": [True, 100], "expected": "up 100 Mbit/s"},
            {"args": [True, 1000], "expected": "up 1000 Mbit/s"},
            {"args": [True, 2500], "expected": "up 2500 Mbit/s"},
        ],
        "solution": (
            "def link_report(up, speed_mbps):\n"
            "    if not up:\n"
            "        return 'down'\n"
            "    return f'up {speed_mbps} Mbit/s'\n"
        ),
    },
    "hint.l42t4": "If not up return 'down', otherwise f'up {speed_mbps} Mbit/s'.",
    "task.l42t5": {
        "title": "Total video memory",
        "statement": (
            "Implement `gpu_memory_total(adapters)`. The input is a list of\n"
            "`(name, megabytes)` pairs. Return the sum of megabytes. An empty\n"
            "list is `0`.\n\n"
            "```python\n"
            'gpu_memory_total([("Arc", 8192), ("Intel", 128)])  # 8320\n'
            "gpu_memory_total([])  # 0\n"
            "```\n\n"
            "**Libraries (optional):** `import pynvml` (NVIDIA driver) for VRAM in MB;\n"
            "integrated GPUs in the task use hand-picked numbers.\n"
        ),
        "tests": [
            {"args": [[("Arc", 8192), ("Intel", 128)]], "expected": 8320},
            {"args": [[("RTX", 12288)]], "expected": 12288},
            {"args": [[]], "expected": 0},
        ],
        "solution": (
            "def gpu_memory_total(adapters):\n"
            "    total = 0\n"
            "    for _name, megabytes in adapters:\n"
            "        total += megabytes\n"
            "    return total\n"
        ),
    },
    "hint.l42t5": "Add the second item of each pair; an empty list is 0.",
    "task.l42t6": {
        "title": "Metrics line",
        "statement": (
            "Implement `metrics_line(readings)`: turn a list of `(name, value)`\n"
            "pairs into one dashboard string. Sort by name and format as\n"
            '`name=value`, joined with `", "`. An empty list is `""`.\n\n'
            "```python\n"
            'metrics_line([("mem", 50), ("cpu", 20)])\n'
            "# 'cpu=20, mem=50'\n"
            "metrics_line([])  # ''\n"
            "```\n\n"
            "**Libraries (optional):** build readings from `psutil`\n"
            "(`virtual_memory().percent`, `cpu_percent()`), then `metrics_line(...)`.\n"
        ),
        "tests": [
            {
                "args": [[("mem", 50), ("cpu", 20)]],
                "expected": "cpu=20, mem=50",
            },
            {"args": [[("a", 1)]], "expected": "a=1"},
            {"args": [[]], "expected": ""},
        ],
        "solution": (
            "def metrics_line(readings):\n"
            "    parts = [f'{name}={value}' for name, value in sorted(readings)]\n"
            "    return ', '.join(parts)\n"
        ),
    },
    "hint.l42t6": (
        "sorted(readings) orders by name (first tuple item). "
        "f'{name}={value}' parts joined with ', '; empty list → ''."
    ),
    "task.l42t7": {
        "title": "Overall health status",
        "statement": (
            "Implement `health_status(cpu, mem)` for snapshot loads 0…100.\n"
            'Out of range — `None`. Otherwise `"critical"` if either ≥ 90,\n'
            'else `"warn"` if either ≥ 70, else `"ok"`.\n\n'
            "```python\n"
            "health_status(50, 50)    # 'ok'\n"
            "health_status(69, 69)    # 'ok'  (warn starts at 70)\n"
            "health_status(70, 10)    # 'warn'\n"
            "health_status(90, 10)    # 'critical'\n"
            "health_status(50, 101)   # None\n"
            "```\n\n"
            "**Libraries (optional):** `cpu=psutil.cpu_percent()` and\n"
            "`mem=psutil.virtual_memory().percent`, then `health_status(cpu, mem)`.\n"
        ),
        "tests": [
            {"args": [50, 50], "expected": "ok"},
            {"args": [69, 69], "expected": "ok"},
            {"args": [70, 0], "expected": "warn"},
            {"args": [10, 89], "expected": "warn"},
            {"args": [90, 10], "expected": "critical"},
            {"args": [10, 95], "expected": "critical"},
            {"args": [-1, 50], "expected": None},
            {"args": [50, 101], "expected": None},
        ],
        "solution": (
            "def health_status(cpu, mem):\n"
            "    for value in (cpu, mem):\n"
            "        if value < 0 or value > 100:\n"
            "            return None\n"
            "    if cpu >= 90 or mem >= 90:\n"
            "        return 'critical'\n"
            "    if cpu >= 70 or mem >= 70:\n"
            "        return 'warn'\n"
            "    return 'ok'\n"
        ),
    },
    "hint.l42t7": (
        "Reject cpu or mem outside 0…100 (None). Then ≥90 → critical; "
        "else ≥70 → warn; else ok. 69 and 69 is still ok."
    ),
    "task.l42t8": {
        "title": "Load bar",
        "statement": (
            "Implement `level_bar(percent, width=10)`: a tiny dashboard widget.\n"
            "Brackets, `#` for the filled share, `-` for the rest, then space\n"
            "and `percent%`. Use `round(percent * width / 100)` clamped to\n"
            "0…`width`. Integer args: `percent` in 0…100, `width` ≥ 1; else `None`\n"
            "(including `percent is None`).\n\n"
            "```python\n"
            "level_bar(0)           # '[----------] 0%'\n"
            "level_bar(50, 10)      # '[#####-----] 50%'\n"
            "level_bar(100, 4)      # '[####] 100%'\n"
            "level_bar(100, 10)     # '[##########] 100%'\n"
            "level_bar(101)         # None\n"
            "```\n\n"
            "**Libraries (optional):** feed `percent` from `psutil`\n"
            "(RAM/CPU) and print `level_bar(...)`.\n"
        ),
        "tests": [
            {"args": [0], "expected": "[----------] 0%"},
            {"args": [50, 10], "expected": "[#####-----] 50%"},
            {"args": [100, 10], "expected": "[##########] 100%"},
            {"args": [100, 4], "expected": "[####] 100%"},
            {"args": [15, 5], "expected": "[#----] 15%"},
            {"args": [101], "expected": None},
            {"args": [-1], "expected": None},
            {"args": [50, 0], "expected": None},
            {"args": [None], "expected": None},
        ],
        "solution": (
            "def level_bar(percent, width=10):\n"
            "    if percent is None:\n"
            "        return None\n"
            "    if percent < 0 or percent > 100:\n"
            "        return None\n"
            "    if width < 1:\n"
            "        return None\n"
            "    filled = round(percent * width / 100)\n"
            "    filled = max(0, min(width, filled))\n"
            "    return '[' + '#' * filled + '-' * (width - filled) + f'] {percent}%'\n"
        ),
    },
    "hint.l42t8": (
        "percent is None or outside 0…100, or width < 1 → None. "
        "filled = max(0, min(width, round(percent * width / 100))). "
        "The label after the bracket uses the same percent you passed in."
    ),
    "task.l42t9": {
        "title": "Nice byte size",
        "statement": (
            "Implement `human_bytes(n)` and format bytes with `B`, `KB`, `MB`,\n"
            "`GB`, or `TB`. Divide by 1024 while the value is at least 1024\n"
            "and the unit is not yet `TB`. For bytes return `123 B`; for\n"
            "larger units use one decimal place. Negative `n` or `None` is `None`.\n\n"
            "```python\n"
            "human_bytes(1023)       # '1023 B'\n"
            "human_bytes(1024)       # '1.0 KB'\n"
            "human_bytes(1536)       # '1.5 KB'\n"
            "human_bytes(-1)         # None\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": [1023], "expected": "1023 B"},
            {"args": [1024], "expected": "1.0 KB"},
            {"args": [1536], "expected": "1.5 KB"},
            {"args": [1048576], "expected": "1.0 MB"},
            {"args": [1099511627776], "expected": "1.0 TB"},
            {"args": [-1], "expected": None},
            {"args": [None], "expected": None},
        ],
        "solution": (
            "def human_bytes(n):\n"
            "    if n is None or n < 0:\n"
            "        return None\n"
            "    units = ('B', 'KB', 'MB', 'GB', 'TB')\n"
            "    value = float(n)\n"
            "    for unit in units:\n"
            "        if value < 1024 or unit == 'TB':\n"
            "            break\n"
            "        value /= 1024\n"
            "    if unit == 'B':\n"
            "        return f'{int(value)} B'\n"
            "    return f'{value:.1f} {unit}'\n"
        ),
    },
    "hint.l42t9": (
        "For n < 0 or None return None. Loop through B/KB/MB/GB/TB "
        "and divide by 1024 until value < 1024 or the unit is TB."
    ),
    "task.l42t10": {
        "title": "Disk state",
        "statement": (
            "Implement `disk_status(used, total)`. If `total <= 0`, `used < 0`,\n"
            "or `used > total`, return `None`. Otherwise round the occupied\n"
            'percentage: below 70 is `"ok"`, 70–89 is `"warn"`, at least 90 is\n'
            '`"critical"`.\n\n'
            "```python\n"
            "disk_status(6, 10)     # 'ok'\n"
            "disk_status(7, 10)     # 'warn'\n"
            "disk_status(9, 10)     # 'critical'\n"
            "disk_status(11, 10)    # None\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": [6, 10], "expected": "ok"},
            {"args": [69, 100], "expected": "ok"},
            {"args": [7, 10], "expected": "warn"},
            {"args": [89, 100], "expected": "warn"},
            {"args": [9, 10], "expected": "critical"},
            {"args": [11, 10], "expected": None},
            {"args": [1, 0], "expected": None},
        ],
        "solution": (
            "def disk_status(used, total):\n"
            "    if total <= 0 or used < 0 or used > total:\n"
            "        return None\n"
            "    percent = round(used * 100 / total)\n"
            "    if percent < 70:\n"
            "        return 'ok'\n"
            "    if percent < 90:\n"
            "        return 'warn'\n"
            "    return 'critical'\n"
        ),
    },
    "hint.l42t10": "Return None for invalid bounds, round used*100/total, then use thresholds 70 and 90.",
    "task.l42t11": {
        "title": "Temperature label",
        "statement": (
            "Implement `temperature_label(celsius)` for a Celsius sensor.\n"
            "Below absolute zero (-273.15 °C) return `None`. Below 40 is\n"
            '`"cool"`; 40 through 79 inclusive is `"warm"`; 80 and above is\n'
            '`"hot"`.\n\n'
            "```python\n"
            "temperature_label(35)    # 'cool'\n"
            "temperature_label(40)    # 'warm'\n"
            "temperature_label(80)    # 'hot'\n"
            "temperature_label(-274)  # None\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": [35], "expected": "cool"},
            {"args": [39], "expected": "cool"},
            {"args": [40], "expected": "warm"},
            {"args": [79], "expected": "warm"},
            {"args": [80], "expected": "hot"},
            {"args": [-273.15], "expected": "cool"},
            {"args": [-274], "expected": None},
        ],
        "solution": (
            "def temperature_label(celsius):\n"
            "    if celsius < -273.15:\n"
            "        return None\n"
            "    if celsius < 40:\n"
            "        return 'cool'\n"
            "    if celsius < 80:\n"
            "        return 'warm'\n"
            "    return 'hot'\n"
        ),
    },
    "hint.l42t11": "Below -273.15 return None; below 40 cool, below 80 warm, otherwise hot.",
    "task.l42t12": {
        "title": "Readable battery line",
        "statement": (
            "Implement `battery_report(percent, charging)`. If percent is outside\n"
            "0…100, return `None`. With charging enabled return\n"
            '`"charging {percent}%"`; otherwise `"battery {percent}%"`.\n\n'
            "```python\n"
            "battery_report(42, False)  # 'battery 42%'\n"
            "battery_report(42, True)   # 'charging 42%'\n"
            "battery_report(101, True)  # None\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": [42, False], "expected": "battery 42%"},
            {"args": [42, True], "expected": "charging 42%"},
            {"args": [0, False], "expected": "battery 0%"},
            {"args": [100, True], "expected": "charging 100%"},
            {"args": [-1, False], "expected": None},
            {"args": [101, True], "expected": None},
        ],
        "solution": (
            "def battery_report(percent, charging):\n"
            "    if percent < 0 or percent > 100:\n"
            "        return None\n"
            "    state = 'charging' if charging else 'battery'\n"
            "    return f'{state} {percent}%'\n"
        ),
    },
    "hint.l42t12": "Outside 0…100 return None; choose state = 'charging' if charging else 'battery', then format.",
    "task.l42t13": {
        "title": "Readable uptime",
        "statement": (
            "Implement `uptime_text(seconds)` and format whole seconds as\n"
            '`"3 d 4 h 12 min"`. Use floor division and remainder. For zero,\n'
            'return `"0 min"`; negative numbers or `None` return `None`.\n\n'
            "```python\n"
            "uptime_text(0)       # '0 min'\n"
            "uptime_text(3723)    # '1 h 2 min'\n"
            "uptime_text(90061)   # '1 d 1 h 1 min'\n"
            "uptime_text(-1)      # None\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": [0], "expected": "0 min"},
            {"args": [3723], "expected": "1 h 2 min"},
            {"args": [90061], "expected": "1 d 1 h 1 min"},
            {"args": [86400], "expected": "1 d 0 min"},
            {"args": [-1], "expected": None},
            {"args": [None], "expected": None},
        ],
        "solution": (
            "def uptime_text(seconds):\n"
            "    if seconds is None or seconds < 0:\n"
            "        return None\n"
            "    days = seconds // 86400\n"
            "    hours = (seconds % 86400) // 3600\n"
            "    minutes = (seconds % 3600) // 60\n"
            "    parts = []\n"
            "    if days:\n"
            "        parts.append(f'{days} d')\n"
            "    if hours:\n"
            "        parts.append(f'{hours} h')\n"
            "    parts.append(f'{minutes} min')\n"
            "    return ' '.join(parts)\n"
        ),
    },
    "hint.l42t13": "Negative or None → None; d=seconds//86400, h=(seconds%86400)//3600, m=(seconds%3600)//60.",
    "task.l42t14": {
        "title": "Validate IPv4",
        "statement": (
            "Implement `parse_ipv4(text)`: split a dotted string into four\n"
            "integer parts. Empty parts, non-digits, and numbers outside\n"
            "0…255 return `None`.\n\n"
            "```python\n"
            "parse_ipv4('192.168.0.1')  # [192, 168, 0, 1]\n"
            "parse_ipv4('127.0.0')     # None\n"
            "parse_ipv4('10.0.0.256')  # None\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": ["192.168.0.1"], "expected": [192, 168, 0, 1]},
            {"args": ["127.0.0.1"], "expected": [127, 0, 0, 1]},
            {"args": ["127.0.0"], "expected": None},
            {"args": ["10.0.0.256"], "expected": None},
            {"args": ["a.0.0.1"], "expected": None},
            {"args": [None], "expected": None},
        ],
        "solution": (
            "def parse_ipv4(text):\n"
            "    if text is None:\n"
            "        return None\n"
            "    parts = text.split('.')\n"
            "    if len(parts) != 4:\n"
            "        return None\n"
            "    numbers = []\n"
            "    for part in parts:\n"
            "        if not part.isdigit():\n"
            "            return None\n"
            "        number = int(part)\n"
            "        if number > 255:\n"
            "            return None\n"
            "        numbers.append(number)\n"
            "    return numbers\n"
        ),
    },
    "hint.l42t14": "split('.'); require len == 4, each part.isdigit(), and int(part) <= 255.",
    "task.l42t15": {
        "title": "Disk free space",
        "statement": (
            "Implement `disk_free_percent(free, total)` and round the free\n"
            "space percentage with `round`. If `total <= 0`, `free < 0`, or\n"
            "`free > total`, return `None`.\n\n"
            "```python\n"
            "disk_free_percent(25, 100)  # 25\n"
            "disk_free_percent(1, 3)     # 33\n"
            "disk_free_percent(101, 100) # None\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": [25, 100], "expected": 25},
            {"args": [1, 3], "expected": 33},
            {"args": [100, 100], "expected": 100},
            {"args": [101, 100], "expected": None},
            {"args": [-1, 100], "expected": None},
            {"args": [10, 0], "expected": None},
        ],
        "solution": (
            "def disk_free_percent(free, total):\n"
            "    if total <= 0 or free < 0 or free > total:\n"
            "        return None\n"
            "    return round(free * 100 / total)\n"
        ),
    },
    "hint.l42t15": "Reject total <= 0, free < 0, or free > total; otherwise round(free*100/total).",
    "task.l42t16": {
        "title": "WMI BIOS date",
        "statement": (
            "Implement `wmi_date(text)`. A WMI string starts with year, month,\n"
            "and day as `YYYYMMDD...`; return `YYYY-MM-DD`. If text is shorter\n"
            'than 8 characters or `None`, return `""`.\n\n'
            "```python\n"
            "wmi_date('20240101120000.000000+180')  # '2024-01-01'\n"
            "wmi_date('20240229')                  # '2024-02-29'\n"
            "wmi_date(None)                         # ''\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": ["20240101120000.000000+180"], "expected": "2024-01-01"},
            {"args": ["20240229"], "expected": "2024-02-29"},
            {"args": [None], "expected": ""},
            {"args": ["202401"], "expected": ""},
        ],
        "solution": (
            "def wmi_date(text):\n"
            "    text = str(text or '')\n"
            "    if len(text) < 8:\n"
            "        return ''\n"
            "    return f'{text[0:4]}-{text[4:6]}-{text[6:8]}'\n"
        ),
    },
    "hint.l42t16": "Use str(text or '') and length >= 8; combine text[0:4], text[4:6], text[6:8].",
    "task.l42t17": {
        "title": "USB device summary",
        "statement": (
            "Implement `usb_summary(devices)`. The input is a list of\n"
            '`(name, connected)` pairs. Return `"Connected: 2 of 3"`; an empty\n'
            'list returns `"Connected: 0 of 0"`.\n\n'
            "```python\n"
            'usb_summary([("Keyboard", True), ("Mouse", False)])\n'
            "# 'Connected: 1 of 2'\n"
            "usb_summary([])  # 'Connected: 0 of 0'\n"
            "```\n\n"
            "**Libraries:** standard Python only.\n"
        ),
        "tests": [
            {"args": [[("Keyboard", True), ("Mouse", False)]], "expected": "Connected: 1 of 2"},
            {"args": [[("Drive", True), ("Camera", True)]], "expected": "Connected: 2 of 2"},
            {"args": [[]], "expected": "Connected: 0 of 0"},
        ],
        "solution": (
            "def usb_summary(devices):\n"
            "    active = sum(1 for _name, connected in devices if connected)\n"
            "    return f'Connected: {active} of {len(devices)}'\n"
        ),
    },
    "hint.l42t17": "Count active pairs with a generator expression, and use len(devices) for the total.",
}
