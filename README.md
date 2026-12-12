# Python Programming — MCA240102

A collection of Python practice programs and assignments covering Units 1–4 of the MCA240102 Python Programming course.

---

## 📁 Project Structure

```
python/
├── main.py
├── README.md
├── Unit1_Programs/          → Practice (P-series) & Assignment 1 (Q-series)
│   ├── P1_eval_expression.py
│   ├── P2_cricket_scores.py
│   ├── P3_positive_negative.py
│   ├── P4_maximum_three_numbers.py
│   ├── P5_sum_until_zero.py
│   ├── P6_not_divisible.py
│   ├── P7_armstrong_number.py
│   ├── P8_perfect_number.py
│   ├── P9_date_time.py
│   ├── P10_add_days_to_date.py
│   ├── P11_sum_of_series.py
│   ├── P12_char_frequency_file.py
│   ├── P13_hcf_gcd.py
│   ├── P14_swap_first_last_digit.py
│   ├── P15_prime_numbers_upto_n.py
│   ├── P16_sum_odd_numbers.py
│   ├── P17_palindrome_number.py
│   ├── P18_char_frequency_string.py
│   ├── P19_multiplication_table.py
│   ├── P20_power_of_number.py
│   ├── P21_count_digits.py
│   ├── P22_sum_of_powers.py
│   ├── P23_factorial_recursion.py
│   ├── P24_fibonacci_series.py
│   ├── P25_factors_prime_check.py
│   ├── Q1_gross_salary.py
│   ├── Q2_menu_area.py
│   ├── Q3_employee_bonus.py
│   ├── Q4_list_methods.py
│   ├── Q5_tuple_methods.py
│   ├── Q6_dictionary_methods.py
│   ├── Q7_calculator_menu.py
│   ├── Q8_percentage_grade.py
│   └── sample.txt
│
├── Unit2_Programs/          → Assignment 2
│   ├── A2_Q1_list_operations.py
│   ├── A2_Q2_student_list.py
│   ├── A2_Q3_tuple_operations.py
│   ├── A2_Q4_string_operations.py
│   ├── A2_Q5_string_methods.py
│   └── A2_Q6_array_operations.py
│
├── Unit3_Programs/          → Assignment 3
│   ├── A3_Q1_second_largest_smallest.py
│   ├── A3_Q2_remove_duplicates.py
│   ├── A3_Q3_list_alias_clone.py
│   ├── A3_Q4_nested_lists.py
│   ├── A3_Q5_tuple_max_min_sum.py
│   ├── A3_Q6_dictionary_operations.py
│   ├── A3_Q7_sort_dictionary_by_value.py
│   ├── A3_Q8_merge_dictionaries.py
│   ├── A3_Q9_tuples_to_dictionary.py
│   ├── A3_Q10_args_kwargs.py
│   ├── A3_Q11_factorial_recursion.py
│   ├── A3_Q12_fibonacci_recursion.py
│   └── A3_Q13_filter_even_lambda.py
│
├── Unit4_Programs/          → Assignment 4
│   ├── A4_Q1_electric_vehicle.py
│   ├── A4_Q2_temperature_class.py
│   ├── A4_Q3_polygon_inheritance.py
│   ├── A4_Q4_savings_account.py
│   ├── A4_Q5_multilevel_inheritance.py
│   ├── A4_Q6_multiple_inheritance_inventory.py
│   ├── A4_Q7_developer_tester.py
│   ├── A4_Q8_laptop_super.py
│   ├── A4_Q9_payment_override.py
│   ├── A4_Q10_duck_typing.py
│   ├── A4_Q11_time_operator_overload.py
│   ├── A4_Q12_shopping_cart_operator.py
│   ├── A4_Q13_transport_fare.py
│   ├── A4_Q14_area_calculator_default_args.py
│   └── A4_Q15_polymorphism_payment.py
│
└── Unit5_Programs/          → Assignment 5
    ├── A5_Q1_division_exception.py
    ├── A5_Q2_square_valueerror.py
    ├── A5_Q3_multiple_exceptions.py
    ├── A5_Q4_student_database.py
    └── A5_Q5_company_department_menu.py
```

---

## 🚀 Getting Started

**Requirements:** Python 3.x — no external libraries needed (except `array` module which is built-in).

```bash
# Run any program
python Unit1_Programs/P1_eval_expression.py
python Unit3_Programs/A3_Q1_second_largest_smallest.py
```

> All programs use hardcoded values and print output directly — no user input required.

---

## 📘 Unit 1 — Practice Programs (P-Series)

### P1 — Evaluate Expression
**File:** `Unit1_Programs/P1_eval_expression.py`
Evaluates a math expression string at runtime using `eval()`.
```
Input:  5 + 3 * 2       Output: Result = 11
```

### P2 — Cricket Scores Dictionary
**File:** `Unit1_Programs/P2_cricket_scores.py`
Builds a player→score dictionary and retrieves a player's score by name.
```
Input:  Virat→82, Rohit→56, Dhoni→44    Output: Rohit scored 56 runs.
```

### P3 — Positive or Negative
**File:** `Unit1_Programs/P3_positive_negative.py`
Checks whether a number is positive or negative using `if-else`.

### P4 — Maximum of Three Numbers
**File:** `Unit1_Programs/P4_maximum_three_numbers.py`
Finds the largest of three integers using `if/elif/else`.

### P5 — Sum Until Zero
**File:** `Unit1_Programs/P5_sum_until_zero.py`
Accumulates a running sum in a loop, stops when user enters 0.

### P6 — Numbers Not Divisible by First 8 Primes
**File:** `Unit1_Programs/P6_not_divisible.py`
Prints all integers from 1–1000 not divisible by 2, 3, 5, 7, 11, 13, 17, 19.

### P7 — Armstrong Number
**File:** `Unit1_Programs/P7_armstrong_number.py`
Checks if a number equals the sum of its digits each raised to the power of the digit count.
```
153 → Armstrong  (1³+5³+3³=153)
```

### P8 — Perfect Number
**File:** `Unit1_Programs/P8_perfect_number.py`
Checks if the sum of proper divisors equals the number.
```
6 → Perfect  (1+2+3=6)
```

### P9 — Date and Time
**File:** `Unit1_Programs/P9_date_time.py`
Displays today's date, current time, and combined datetime using `datetime` module.

### P10 — Add Days to Date
**File:** `Unit1_Programs/P10_add_days_to_date.py`
Adds N days to today's date using `timedelta`.

### P11 — Sum of Series (1/2 + 1/3 + ... + 1/N)
**File:** `Unit1_Programs/P11_sum_of_series.py`
Computes the harmonic-style series sum.

### P12 — Character Frequency from File
**File:** `Unit1_Programs/P12_char_frequency_file.py`
Writes a string to `sample.txt`, reads it back, counts character frequency.

### P13 — HCF / GCD
**File:** `Unit1_Programs/P13_hcf_gcd.py`
Finds GCD of two integers using the Euclidean algorithm.

### P14 — Swap First and Last Digit
**File:** `Unit1_Programs/P14_swap_first_last_digit.py`
Swaps first and last characters of a number string.
```
12345 → 52341
```

### P15 — Prime Numbers Up to N
**File:** `Unit1_Programs/P15_prime_numbers_upto_n.py`
Prints all primes from 2 to N using trial division.

### P16 — Sum of Odd Numbers
**File:** `Unit1_Programs/P16_sum_odd_numbers.py`
Sums all odd numbers from 1 to N using `range(1, n+1, 2)`.

### P17 — Palindrome Number
**File:** `Unit1_Programs/P17_palindrome_number.py`
Checks if a number reads the same forwards and backwards.

### P18 — Character Frequency from String
**File:** `Unit1_Programs/P18_char_frequency_string.py`
Counts character frequency in a user-input string into a dictionary.

### P19 — Multiplication Table
**File:** `Unit1_Programs/P19_multiplication_table.py`
Prints the 1–10 multiplication table for a given number.

### P20 — Power of a Number
**File:** `Unit1_Programs/P20_power_of_number.py`
Computes `base ** power`.

### P21 — Count Digits
**File:** `Unit1_Programs/P21_count_digits.py`
Counts digits in a number using a `while` loop inside `count_digits(num)`.

### P22 — Sum of Powers (1⁵ + 2⁵ + ... + N⁵)
**File:** `Unit1_Programs/P22_sum_of_powers.py`
Computes the sum of fifth powers up to N.

### P23 — Factorial Using Recursion
**File:** `Unit1_Programs/P23_factorial_recursion.py`
Computes factorial recursively. Base case: `n == 0 or n == 1`.

### P24 — Fibonacci Series
**File:** `Unit1_Programs/P24_fibonacci_series.py`
Prints N terms of the Fibonacci sequence iteratively.

### P25 — Factors and Prime Check
**File:** `Unit1_Programs/P25_factors_prime_check.py`
Returns all divisors of N; checks primality by testing if exactly 2 factors exist.

---

## 📗 Unit 1 — Assignment 1 (Q-Series)

### Q1 — Gross Salary Calculator
**File:** `Unit1_Programs/Q1_gross_salary.py`

| Basic Salary | HRA | DA  |
|-------------|-----|-----|
| ≤ ₹10,000   | 20% | 80% |
| ≤ ₹20,000   | 25% | 90% |
| > ₹20,000   | 30% | 95% |

### Q2 — Menu-Driven Area Calculator
**File:** `Unit1_Programs/Q2_menu_area.py`
5 options: Circle, Triangle, Square, Rectangle, Simple Interest.

### Q3 — Employee Bonus Calculator
**File:** `Unit1_Programs/Q3_employee_bonus.py`

| Years of Service | Bonus |
|-----------------|-------|
| < 2 yrs         | 5%    |
| 2–5 yrs         | 10%   |
| 6–10 yrs        | 15%   |
| > 10 yrs        | 20%   |

### Q4 — List Methods Demo
**File:** `Unit1_Programs/Q4_list_methods.py`
Demonstrates `insert()`, `remove()`, `append()`, `len()`, `pop()`, `del` on a languages list.

### Q5 — Tuple Methods Demo
**File:** `Unit1_Programs/Q5_tuple_methods.py`
Demonstrates tuple concatenation, `in`, `len()`, and index access.

### Q6 — Dictionary Methods Demo
**File:** `Unit1_Programs/Q6_dictionary_methods.py`
Demonstrates `get()`, value mutation, and `len()` on a student record dict.

### Q7 — Menu-Driven Calculator
**File:** `Unit1_Programs/Q7_calculator_menu.py`
Four arithmetic operations as separate functions; division guards against zero.

### Q8 — Percentage and Grade Calculator
**File:** `Unit1_Programs/Q8_percentage_grade.py`

| Percentage | Grade |
|-----------|-------|
| ≥ 90      | O     |
| ≥ 80      | A     |
| ≥ 70      | B     |
| ≥ 60      | C     |
| ≥ 50      | D     |
| ≥ 40      | E     |
| < 40      | F     |

---

## 📒 Unit 2 — Assignment 2

> **Topic:** Lists, Tuples, Strings, Arrays

### A2 Q1 — List Operations with `range()`
**File:** `Unit2_Programs/A2_Q1_list_operations.py`
Creates a list of 10 integers using `range()`. Covers indexing, slicing, concatenation, repetition, membership, all list methods, sorting, aliasing vs cloning, `max()`/`min()`/`len()`.

### A2 Q2 — Student List and Nested List
**File:** `Unit2_Programs/A2_Q2_student_list.py`
Search, sort, add/remove in a name list (`list1`). Finds highest marks and average from a nested list (`list2`).

### A2 Q3 — Tuple Operations
**File:** `Unit2_Programs/A2_Q3_tuple_operations.py`
Indexing, slicing, concatenation, repetition, membership, `max()`/`min()`/`len()`, `count()`, `index()` with `ValueError` handling.

### A2 Q4 — String Operations
**File:** `Unit2_Programs/A2_Q4_string_operations.py`
Indexing, slicing, repetition, concatenation, membership (`in`/`not in`), comparison operators, `upper()`/`lower()`.

### A2 Q5 — String Methods
**File:** `Unit2_Programs/A2_Q5_string_methods.py`
`lstrip()`/`rstrip()`/`strip()`, `find()`/`index()`, `count()`, `replace()`, `split()`/`join()`, immutability demo, alphabetical sort.

### A2 Q6 — Array Module Operations
**File:** `Unit2_Programs/A2_Q6_array_operations.py`
Uses `array` module. Covers indexing, slicing, `insert()`, `remove()`, `pop()`, search, membership, `max()`/`min()`/`len()`, `reverse()`.

---

## 📕 Unit 3 — Assignment 3

> **Topic:** Advanced Lists, Tuples, Dictionaries, Functions, Recursion, Lambda

### A3 Q1 — Second Largest and Second Smallest
**File:** `Unit3_Programs/A3_Q1_second_largest_smallest.py`
Finds second-largest and second-smallest from a list using `sorted()` and `set()`.
```
[45,12,78,34,89,23,56,7,90,11] → Second Smallest: 11 | Second Largest: 89
```

### A3 Q2 — Remove Duplicates
**File:** `Unit3_Programs/A3_Q2_remove_duplicates.py`
Removes duplicate elements while preserving order using `dict.fromkeys()`.
```
[10,20,30,20,40,10,50] → [10,20,30,40,50]
```

### A3 Q3 — List Aliasing and Cloning
**File:** `Unit3_Programs/A3_Q3_list_alias_clone.py`
Demonstrates that an alias shares the same object (changes affect original) while a clone `[:]` is independent.

### A3 Q4 — Nested Lists
**File:** `Unit3_Programs/A3_Q4_nested_lists.py`
Creates and accesses nested lists (student records and a 3×3 matrix) using 2D indexing.

### A3 Q5 — Tuple Max, Min, Sum
**File:** `Unit3_Programs/A3_Q5_tuple_max_min_sum.py`
Finds `max()`, `min()`, `sum()`, `len()`, and average of a tuple of marks.

### A3 Q6 — Dictionary Insertion, Deletion, Update
**File:** `Unit3_Programs/A3_Q6_dictionary_operations.py`
Performs insert, update (`dict[key] = value`), and `del` on a student marks dictionary.

### A3 Q7 — Sort Dictionary by Value
**File:** `Unit3_Programs/A3_Q7_sort_dictionary_by_value.py`
Sorts a dictionary by its values in ascending and descending order using `sorted()` with a lambda key.

### A3 Q8 — Merge Two Dictionaries
**File:** `Unit3_Programs/A3_Q8_merge_dictionaries.py`
Merges two dictionaries; values for common keys are added together.
```
{'a':10,'b':20} + {'b':5,'d':40} → {'a':10,'b':25,'d':40}
```

### A3 Q9 — List of Tuples to Dictionary
**File:** `Unit3_Programs/A3_Q9_tuples_to_dictionary.py`
Converts a list of `(key, value)` tuples into a dictionary using `dict()`.

### A3 Q10 — `*args` and `**kwargs`
**File:** `Unit3_Programs/A3_Q10_args_kwargs.py`
Demonstrates variable-length positional arguments (`*args`) and keyword arguments (`**kwargs`).

### A3 Q11 — Factorial Using Recursion
**File:** `Unit3_Programs/A3_Q11_factorial_recursion.py`
Recursive factorial. Base case: `n == 0 or n == 1`.
```
factorial(5) = 120
```

### A3 Q12 — Fibonacci Using Recursion
**File:** `Unit3_Programs/A3_Q12_fibonacci_recursion.py`
Generates first N Fibonacci terms using a recursive function.
```
0 1 1 2 3 5 8 13 21 34
```

### A3 Q13 — Filter Even Numbers with Lambda
**File:** `Unit3_Programs/A3_Q13_filter_even_lambda.py`
Uses `filter()` with a `lambda` to extract even and odd numbers from a list.

---

## 📓 Unit 4 — Assignment 4

> **Topic:** OOP — Classes, Inheritance, Polymorphism, Operator Overloading

### A4 Q1 — Electric Vehicle (Inheritance)
**File:** `Unit4_Programs/A4_Q1_electric_vehicle.py`
`Vehicle` base class → `ElectricVehicle` child with `battery_capacity` and `price`. Creates 3 objects and displays the one with highest battery capacity.

### A4 Q2 — Temperature Class
**File:** `Unit4_Programs/A4_Q2_temperature_class.py`
Demonstrates all three method types:
- **Instance method** — converts Celsius to Fahrenheit
- **Class method** — displays measurement unit
- **Static method** — checks if temperature is below freezing

### A4 Q3 — Polygon and Shapes (Inheritance)
**File:** `Unit4_Programs/A4_Q3_polygon_inheritance.py`
Base class `Polygon` → derived classes `Triangle`, `Rectangle`, `Square`, each with an `area()` method.

### A4 Q4 — Savings Account (Inheritance + Constructor)
**File:** `Unit4_Programs/A4_Q4_savings_account.py`
`Account` → `SavingsAccount` using `super().__init__()` to chain constructors.

### A4 Q5 — Multilevel Inheritance
**File:** `Unit4_Programs/A4_Q5_multilevel_inheritance.py`
`Person` → `Employee` → `Manager`. Displays all attributes through the Manager object.

### A4 Q6 — Multiple Inheritance (Inventory)
**File:** `Unit4_Programs/A4_Q6_multiple_inheritance_inventory.py`
`Product` + `Supplier` → `Inventory` inherits both parent classes.

### A4 Q7 — Developer and Tester
**File:** `Unit4_Programs/A4_Q7_developer_tester.py`
`Employee` base → `Developer` (programming language) and `Tester` (testing tool) derived classes.

### A4 Q8 — Laptop with `super()`
**File:** `Unit4_Programs/A4_Q8_laptop_super.py`
`Device` → `Laptop` using `super()` to initialize parent attributes.

### A4 Q9 — Payment Method Override
**File:** `Unit4_Programs/A4_Q9_payment_override.py`
`Payment.make_payment()` overridden by `CreditCardPayment` and `UPIPayment`.

### A4 Q10 — Duck Typing
**File:** `Unit4_Programs/A4_Q10_duck_typing.py`
`EmailNotification` and `SMSNotification` both have `send()`. A common function calls `send()` on any object passed to it.

### A4 Q11 — Time Operator Overloading (`+`)
**File:** `Unit4_Programs/A4_Q11_time_operator_overload.py`
`Time` class overloads `__add__` to add two time objects with carry-over from minutes to hours.
```
2h 45m + 1h 30m = 4h 15m
```

### A4 Q12 — Shopping Cart Operator Overloading
**File:** `Unit4_Programs/A4_Q12_shopping_cart_operator.py`
`ShoppingCart` overloads `+` to combine items and total prices of two carts.

### A4 Q13 — Transport Fare Override
**File:** `Unit4_Programs/A4_Q13_transport_fare.py`
`Transport.calculate_fare()` overridden by `Bus` (flat rate) and `Taxi` (base fare + per km).

### A4 Q14 — Area Calculator with Default Arguments
**File:** `Unit4_Programs/A4_Q14_area_calculator_default_args.py`
`calculate_area(length, breadth=None)` — one argument calculates square area, two arguments calculate rectangle area.

### A4 Q15 — Polymorphism with Payment Classes
**File:** `Unit4_Programs/A4_Q15_polymorphism_payment.py`
`CashPayment`, `CardPayment`, `UPIPayment` each have `process_payment()`. Polymorphism demonstrated by calling the same method on different objects in a loop.

---

---

## 📔 Unit 5 — Assignment 5

> **Topic:** Exception Handling, MySQL Database Connectivity

### A5 Q1 — Division with Exception Handling
**File:** `Unit5_Programs/A5_Q1_division_exception.py`
Performs division and demonstrates `ZeroDivisionError` (divide by zero) and `ValueError` (non-numeric input) with three test cases.
```
10 / 2  → 5.0
10 / 0  → ZeroDivisionError: division by zero
"abc"/5 → ValueError: invalid literal for int() with base 10: 'abc'
```

### A5 Q2 — Square with ValueError Handling
**File:** `Unit5_Programs/A5_Q2_square_valueerror.py`
Accepts an integer and prints its square. Handles `ValueError` when a float string or non-numeric string is passed to `int()`.
```
"9"     → Square: 81
"3.14"  → ValueError caught
"hello" → ValueError caught
```

### A5 Q3 — Multiple Built-in Exceptions
**File:** `Unit5_Programs/A5_Q3_multiple_exceptions.py`
Demonstrates handling of four built-in exceptions in separate `try/except` blocks, plus a combined loop:

| Exception | Trigger |
|-----------|---------|
| `ZeroDivisionError` | `100 / 0` |
| `ValueError` | `int("xyz")` |
| `IndexError` | `list[10]` on a 3-element list |
| `KeyError` | accessing a missing dictionary key |

### A5 Q4 — Student Database (MySQL)
**File:** `Unit5_Programs/A5_Q4_student_database.py`
Connects to MySQL (`college_db`), creates a `Student` table, and inserts 5 student records using `executemany()`. Displays all records after insertion.

**Table:** `Student(student_id, name, course, semester, marks)`

> Requires: `pip install mysql-connector-python` and MySQL running locally.

### A5 Q5 — Company & Department Menu (MySQL)
**File:** `Unit5_Programs/A5_Q5_company_department_menu.py`
Full menu-driven MySQL application with two related tables and 9 operations:

**Tables:**
- `company(company_id, company_name, city, address, pincode)`
- `department(dept_id, dept_name, company_id)` — foreign key to company

**Menu Options:**

| Option | Operation |
|--------|-----------|
| 1 | Insert company and department records |
| 2 | Display all company records |
| 3 | Display all department records |
| 4 | Update company details |
| 5 | Update department details |
| 6 | Delete company record |
| 7 | Delete department record |
| 8 | Display company + departments (INNER JOIN) |
| 9 | Exit |

> Requires: `pip install mysql-connector-python`, MySQL running locally, and `CREATE DATABASE company_db;` executed first.

---

## 🧠 Concepts Covered

| Concept | Programs |
|---------|----------|
| `eval()`, expressions | P1 |
| Dictionaries | P2, P18, Q6, A3-Q6, A3-Q7, A3-Q8, A3-Q9 |
| if / elif / else | P3, P4, Q1, Q3, Q8 |
| while loops | P5, P7, P8, P13, P17, P21 |
| for loops | P6, P11, P15, P16, P19, P22, P24 |
| `datetime` module | P9, P10 |
| File I/O | P12 |
| String manipulation | P14, P18, A2-Q4, A2-Q5 |
| Functions | P21, P23, P25, Q7 |
| Recursion | P23, A3-Q11, A3-Q12 |
| `*args` / `**kwargs` | A3-Q10 |
| `lambda` / `filter()` | A3-Q13 |
| Lists | Q4, A2-Q1, A2-Q2, A3-Q1, A3-Q2, A3-Q3, A3-Q4 |
| Tuples | Q5, A2-Q3, A3-Q5, A3-Q9 |
| `array` module | A2-Q6 |
| Classes & Objects | A4-Q1 to A4-Q15 |
| Inheritance (single) | A4-Q1, A4-Q3, A4-Q4, A4-Q7, A4-Q8, A4-Q9, A4-Q13 |
| Inheritance (multilevel) | A4-Q5 |
| Inheritance (multiple) | A4-Q6 |
| `super()` | A4-Q4, A4-Q5, A4-Q8 |
| Instance / Class / Static methods | A4-Q2 |
| Polymorphism & Method overriding | A4-Q9, A4-Q13, A4-Q15 |
| Duck typing | A4-Q10 |
| Operator overloading | A4-Q11, A4-Q12 |
| Default arguments | A4-Q14 |
| Exception handling (`try/except`) | A5-Q1, A5-Q2, A5-Q3 |
| `ZeroDivisionError`, `ValueError`, `IndexError`, `KeyError` | A5-Q3 |
| MySQL connectivity (`mysql-connector-python`) | A5-Q4, A5-Q5 |
| SQL — CREATE, INSERT, SELECT, UPDATE, DELETE, INNER JOIN | A5-Q4, A5-Q5 |
