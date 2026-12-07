# InternCircle Project 01: Interactive Calculator & Unit Converter

## Project overview
This beginner-friendly Python command-line application performs basic arithmetic,
common unit conversions, and currency conversion using an exchange rate entered
by the user.

## Features
- Addition, subtraction, multiplication, and division
- Division-by-zero protection
- Kilometers ↔ miles
- Celsius ↔ Fahrenheit
- Kilograms ↔ pounds
- Currency conversion using a user-provided exchange rate
- Input validation with `while` loops and `try/except`
- Menu repeats until the user selects Quit

## Requirements
- Python 3.10 or newer
- VS Code, IDLE, or another Python editor

## How to run
1. Download or clone this project.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python calculator.py
   ```

   On some systems, use `python3 calculator.py`.

## Currency conversion note
For currency conversion, enter the exchange rate yourself (for example, the
number of target-currency units equal to 1 unit of the source currency).
The program does not fetch live exchange rates.

## Test cases to try
1. Add 12 and 8 → 20
2. Subtract 12 and 8 → 4
3. Multiply 6 and 7 → 42
4. Divide 10 by 2 → 5
5. Divide 10 by 0 → friendly error message
6. Convert 1 km → approximately 0.62 miles
7. Enter letters where a number is requested → asks again
8. Choose Quit → exits the program

## Conversion note for submission
This project includes distance, temperature, and weight conversions:
kilometers to miles (and reverse), Celsius to Fahrenheit (and reverse),
and kilograms to pounds (and reverse). It also includes currency conversion
with a user-entered exchange rate.
