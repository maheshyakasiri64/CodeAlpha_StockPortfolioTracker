# CodeAlpha Stock Portfolio Tracker

This is Task 2 from the CodeAlpha Python Programming Internship.

## Project Goal

Build a simple stock tracker that calculates the total investment value based on manually defined stock prices.

## Features

- Shows available stock symbols and prices.
- Takes stock symbol input from the user.
- Takes stock quantity input from the user.
- Calculates the total value for each stock.
- Calculates the total investment value.
- Optionally saves the result in a CSV file.

## Hardcoded Stock Prices

The project uses a dictionary with fixed stock prices:

- AAPL: 180
- TSLA: 250
- GOOGL: 140
- AMZN: 185
- MSFT: 420

## Key Python Concepts Used

- dictionary
- lists
- functions
- input/output
- if-else
- while loop
- basic arithmetic
- file handling
- CSV writing

## How to Run

Open a terminal in this folder and run:

```bash
python stock_tracker.py
```

## Example

If the user enters:

- AAPL quantity 2
- TSLA quantity 1

The total investment will be:

```text
(2 * 180) + (1 * 250) = 610
```
