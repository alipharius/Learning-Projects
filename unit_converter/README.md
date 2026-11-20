# Unit Converter

A small command-line unit converter, built as a Python practice project to
freshen up my skills.

## Features
- Length: meter, kilometer, mile, foot, inch, yard
- Temperature: Celsius, Fahrenheit, Kelvin, Rankine
- Short aliases (`km`, `mi`, `f`, `c`, ...)
- Input validation (rejects non-numbers, `nan`, and `inf`)

## Usage
    python unit_converter.py

Pick a category, then a "from" unit, a "to" unit, and a value. Enter `q` at
the category prompt to quit.

## How it works
Every unit stores a `(factor, offset)` pair relative to a base unit, so
ratio-based units (length) and offset-based units (temperature) use the
same conversion formula.

## Notes
This is a learning project, so it's simple and has no external dependencies.
`run_tests()` contains a few basic checks.
