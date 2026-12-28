# Day 2 Review

I ran both files with Python 3.15.3. The BMI exercise runs cleanly, and I tried the tip calculator with ten sets of inputs, both normal and unusual.

## What works

- **`coding-exercise-4-BMI-calculator.py`**: The calculation on line 6 is correct and prints `30.85399449035813`. You relied on `**` happening before `/`, so no parentheses are needed.
- **`tip-calculator.py`, the math**: A $150 bill with a 12% tip split 5 ways gives $33.60 each, which is right. A 0% tip and a 12.5% tip also work.
- **`tip-calculator.py`, the types**: You converted each `input()` to a number right away and chose the types well: `float` for money and percentages, `int` for a count of people.
- **`tip-calculator.py`, the output**: `:.2f` in the f-string always shows two decimal places, so you get `$33.60` and not `$33.6`.

## Issues

There are no bugs with normal input. These are limits to know about, and you aren't expected to handle them yet. Checking input and catching errors are coming later in the course.

| Input                                     | What happens                                                        |
| ----------------------------------------- | ------------------------------------------------------------------- |
| `$100` for the bill, or `15%` for the tip | `ValueError`: `float()` can't convert text with symbols in it       |
| `2.5` for the number of people            | `ValueError`: `int()` can't convert text containing a decimal point |
| `0` for the number of people              | `ZeroDivisionError`                                                 |
| `-2` for the number of people             | No error, but it says each person should pay `$-57.50`              |

**Question:** Three of these stop the program and one doesn't. Which kind would be harder to notice in a larger program, and why?

## Readability and style

- **`tip-calculator.py`, line 10**: This line works out the tip, adds the bill, and divides by the number of people all at once. It's correct, but the reader has to unpack it. If you had to explain the calculation to a friend out loud, what steps would you name? Could each step have its own variable?
- **`tip-calculator.py`, line 10**: There is one pair of parentheses that changes nothing. Which pair could you remove and still get the same answer?
- **`tip-calculator.py`, line 13**: The tip prints as `12.00%`. Two decimals make sense for money. Do they make sense for the percentage?
- **`tip-calculator.py`, line 13**: The file doesn't end with a blank new line. You fixed this in your Day 1 files, so it's just one to remember.

Your variable names are clear, and the three comments split the program into input, calculation, and output. That is a good structure to keep using.

## Questions to think about

Write each answer under its question, starting with **My Answer:**.

1. If you removed `float()` from line 5 and the user typed `150`, what type would `total_bill` be? Which line would fail, and why there?
   
   **My Answer:** It would be a string and line 10 would fail, because a string can not have mathematical operations applied to it.

   **Claude's reply:** Right about the type and the line. The reason needs a small adjustment, because strings do accept some operators. You joined strings with `+` on Day 1, and `"ha" * 3` gives `hahaha`. Line 10 fails because it multiplies the string by a decimal number: `TypeError: can't multiply sequence by non-int of type 'float'`. Line 5 is fine because storing text in a variable is always allowed. The error only appears when you try to do math with it.
   
2. Split a $100 bill 3 ways with a 0% tip. Each person pays $33.33. What do the three payments add up to? Where did the difference go?
   
   **My Answer:** The total adds to 99.99. The difference gets lost somewhere in the way python handles the operations. There are work arounds as discussed with Claude (I asked this exact question after testing my code with a 1 dollar total bill and 15% tip, split two ways), but they are outside what I've learned so far.

   **Claude's reply:** 99.99 is correct, but in this example Python's math didn't lose the cent. `total_per_person` holds `33.333333333333336`, and multiplying that by 3 gives `100.0`. The cent goes missing when `:.2f` rounds the number *for printing*. $100 doesn't divide into three equal amounts of whole cents, so someone would have to pay the extra cent. Your $1 example is a different problem, and there your explanation fits. The exact answer is $0.575, but Python stores a number very slightly below that, so it prints `$0.57` and not `$0.58`. You're right that the workarounds can wait.
   
3. In the BMI exercise, what would `(weight / height) ** 2` calculate instead? Predict whether the result would be bigger or smaller, then try it.
   
   **My Answer:** It would calculate the squared quotient of weight divided by height. It would be bigger. Around 2,591 and some decimal places.

   **Claude's reply:** Correct. It gives `2591.735537190083`. The parentheses make the division happen first, so the weight gets squared too, not just the height.

## Concepts to revisit

- **Order of operations**: which parentheses are needed, and which are there only to help the reader.
- **Type conversion**: what text `int()` and `float()` will and won't accept.
- **Rounding for display**: `:.2f` changes what is printed, not the value stored in the variable.
