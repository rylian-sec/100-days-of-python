# Day 1 Review

I ran all four files with Python 3.15.3. They all finish without errors, and one shows a warning (see Issues).

## What works

- **`coding-exercise-1-printing-practice.py`**: The output matches the recipe in your comments exactly.
- **`coding-exercise-2-debugging-practice.py`**: You fixed the missing quote, the missing parenthesis, the misspelled `print`, and the extra parenthesis. Keeping the broken lines above the fixed ones makes it easy to see what changed.
- **`coding-exercise-3-variables.py`**: The swap is correct. I checked the values at the end: `glass1` holds juice and `glass2` holds milk. Your comment explains *why* the third glass is needed, which is what a good comment does.
- **`band-name-generator.py`**: It meets all five requirements in your comments. You remembered the space between the two names, and the cursor lands on a new line for both questions.

## Issues

### 1. The backslash causes a warning: `coding-exercise-2-debugging-practice.py`, line 13

The line prints the right text, but Python also shows this:

```
SyntaxWarning: "\ " is an invalid escape sequence. Such sequences will not work in the future.
```

Inside a string, a backslash tells Python that it and the next character form a special code. You used one of these in the band name project: `\n` means "new line." Here the backslash is followed by a space, and `\ ` isn't a code Python knows. For now, Python prints the backslash anyway and warns you. A future version may treat it as an error.

The same idea applies to other special characters. For example, `\"` puts a double quote inside a string that is already wrapped in double quotes.

**Question:** If a backslash can make a quote mark lose its special meaning, how could you make a *backslash* lose its special meaning?

## Readability and style

- **`coding-exercise-3-variables.py`, line 15**: The check is commented out, so running the file shows nothing. What would someone running it for the first time think happened? Consider whether that line is more useful switched on.
- **`band-name-generator.py`, lines 11-12**: Line 11 ends with `\n` and line 12 starts with one, so there are two blank lines after the welcome message but only one between the later parts. `print()` also adds a new line of its own at the end. If you want even spacing, which `\n` could go?
- **`coding-exercise-1-printing-practice.py`, line 1**: "ouput" should be "output."
- **Comment spacing**: Python's style guide (PEP 8) puts one space after `#`. You do this in most places, but not in lines 3-7 of exercise 1.

Your variable names `home_city` and `pet_name` are clear and follow Python's style. Keep doing that.

## Questions to think about

1. In exercise 3, what would each glass hold if you skipped `glass3` and wrote only `glass1 = glass2` and then `glass2 = glass1`? Work it out on paper first, then try it.
   1. **My Answer:** If I skip glass3 and only use `glass1 = glass2` and then `glass2 = glass 1`, both glasses would contain juice and the milk would disappear.
   2. **Claude's reply:** Correct. After `glass1 = glass2`, nothing holds "milk" anymore, so the second line just copies juice back onto juice. Assigning a new value to a variable replaces the old one.
2. In the band name generator, what do you expect to see if the user presses Enter without typing anything? Try it. Why doesn't Python report an error? (Handling this is coming later in the course.)
   1. **My Answer:** I would expect that the input would then be blank, resulting in the potential band name also being blank. Python doesn't report an error, because there are no guardrails in the code to require a response that contains characters.
   2. **Claude's reply:** Right about the missing guardrails. One refinement: the band name isn't completely blank. The program prints `Great! Your band could be named  !`, because the space you add between the names is still there. Python has no reason to complain, because pressing Enter gives you an empty string (`""`), which is a real string and joins with `+` like any other.
3. `print()` moves to a new line after its text, but `input()` leaves the cursor right after its prompt. Where in your project did you have to account for that?
   1. **My Answer:** I accounted for that at the end of each input request by adding the `\n`. I also added one at the beginning for the pet_name `input()` request and both `print()` lines so that everything wouldn't come up as a giant wall of text.
   2. **Claude's reply:** Correct, and you've separated the two jobs well. The `\n` at the end of each prompt moves the cursor down for the user's typing. The ones at the beginning only add blank lines for readability.

## Concepts to revisit

- **Escape sequences in strings**: what the backslash does, beyond `\n`.
- **Reading warnings**: a program can finish and still have a problem. Get in the habit of reading everything Python prints, not just your own output.
