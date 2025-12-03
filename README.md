# Agent Guess Master

A sequential filtering algorithm using decision tree theory to guess a number based on user-provided hints.

## Overview

Agent Guess Master is an interactive number guessing game that uses a series of mathematical properties to narrow down and identify a number you're thinking of. The program applies decision tree logic to filter through possibilities based on your answers to specific questions about the number's characteristics.

## How It Works

The program follows a sequential filtering approach:
1. It starts with a range of numbers provided by the user
2. Asks a series of questions about the number's properties
3. Filters the possible numbers based on each answer
4. Continues until it can determine the exact number or make an educated guess

## Features

The program analyzes numbers based on various mathematical properties:
- **Even/Odd**: Determines if the number is even or odd
- **Prime/Composite**: Identifies if the number is prime, composite, or neither (1)
- **Square/Non-square**: Checks if the number is a perfect square
- **Range Position**: Determines if the number is in the upper or lower half of the range
- **Digit Sum**: Uses the sum of the number's digits as a filtering criterion
- **Fibonacci**: Checks if the number appears in the Fibonacci sequence
- **Palindrome**: Determines if the number reads the same forwards and backwards
- **Divisibility**: Tests for divisibility by a user-specified number

## How to Play

1. Run the program
2. Enter a range of numbers in the format (a,b)
3. Answer the series of questions about your number:
   - Is it even or odd?
   - Is it prime, composite, or neither?
   - Is it a square number?
   - Is it in the upper or lower half of the range?
   - What is the sum of its digits?
   - Is it in the Fibonacci sequence?
   - Is it a palindrome?
   - Is it divisible by a specific number?
4. The program will guess your number based on your answers

## Technical Implementation

The program uses a series of filtering functions, each designed to identify a specific mathematical property:

- `r(a,b)`: Creates a range of numbers from a to b
- `even(list_a)`: Filters even numbers
- `odd(list_a)`: Filters odd numbers
- `prime(list_a)`: Filters prime numbers
- `nonprime(list_a)`: Filters non-prime numbers
- `squar(list_a)`: Filters perfect squares
- `notsquar(list_a)`: Filters non-square numbers
- `half(list_a, up_down_event)`: Filters based on position in range
- `fibonaci(list_a, fibonaci_event)`: Filters based on Fibonacci sequence membership

## Example Usage

```
Enter the range of numbers in form of (a,b): 1,100
Is Your Number Even or Odd?(Ans like even or odd) odd
Is Your Number Prime?(Ans with yes , no , neither) yes
Is Your Number Up or Down of half 50 number of the range? Ans with up or down down
what is the Sum of the digits of the number? 13
Is Your Number comes in Fibonaci Series?(like 1, 1, 2, 3, 5, 8, 13....) yes
Is Your Number Palindrome?(Ans with yes or no) no
------------------< Agent Guess Master Had Your Number >-------------------
--------------------< Is Your Answer 89 1 out of 1 >---------------------------
```

## Requirements

- Python 3.x
- No additional libraries required

## Future Enhancements

- Implement a graphical user interface
- Add more mathematical properties for filtering
- Optimize the filtering sequence for more efficient guessing
- Add support for negative numbers

## Author

This project was created as part of Team 5's project portfolio.
