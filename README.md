# Password Strength Checker

A simple Python command line tool that rates how strong a password is and gives tips to improve it.

## Features
- Checks length, uppercase, lowercase, numbers and special characters
- Detects very common passwords
- Flags repeated characters (`aaa`) and simple sequences (`abc`, `123`)
- Gives a score out of 6 with a label from Very Weak to Very Strong
- Password input is hidden while typing

## Requirements
- Python 3.8 or newer
- No external libraries needed

## How to run
```bash
python password_checker.py
```

## Example output
```
=== Password Strength Checker ===
Enter a password (input is hidden):

Strength: Fair (3/6)
Tips:
  - Add uppercase letters.
  - Add special characters like ! @ # $.
```

## Run the tests
```bash
python -m unittest -v
```

## How it works
Each rule adds or removes points: length (up to 2), lowercase, uppercase, digits and symbols (1 each), minus 1 for repeated characters and 1 for sequences. The final score is mapped to a label.

## Ideas for improvement
- Load a large wordlist of leaked passwords from a file
- Estimate how long it would take to crack
- Add a simple GUI with Tkinter
- Build a password generator that uses this checker

## Note
The checker runs locally and never stores or sends your password anywhere.
