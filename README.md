*This project has been created as part of the 42 curriculum by mitani.*

# Garden Guardian - Data Engineering for Smart Agriculture (Python Module 02)

## Description

**Garden Guardian** is a Python project designed to introduce robust error handling through a series of smart-agriculture exercises.

The module focuses on how Python programs detect, report, and recover from failures without crashing. It covers:

- Catching exceptions with `try` and `except`
- Raising exceptions for invalid application data
- Handling several exception types
- Creating custom exception hierarchies
- Guaranteeing cleanup with `finally`

The objective is to build small, resilient programs that handle both normal operations and failure scenarios clearly.

The project is divided into five exercises:

- **Exercise 0 (`ex0/`) - Agricultural Data Validation**
- **Exercise 1 (`ex1/`) - Agricultural Data Validation Pipeline**
- **Exercise 2 (`ex2/`) - Different Types of Problems**
- **Exercise 3 (`ex3/`) - Making Your Own Error Types**
- **Exercise 4 (`ex4/`) - Finally Block: Always Clean Up**

---

## Instructions

### Requirements

- Python **3.10 or higher**
- `flake8` for linting
- `mypy` for static type checking
- Type hints on all functions and methods

No third-party runtime packages are required.

### Development Tools

```bash
python3 -m pip install flake8 mypy
```

### Running the Exercises

```bash
# Exercise 0
python3 ex0/ft_first_exception.py

# Exercise 1
python3 ex1/ft_raise_exception.py

# Exercise 2
python3 ex2/ft_different_errors.py

# Exercise 3
python3 ex3/ft_custom_errors.py

# Exercise 4
python3 ex4/ft_finally_block.py
```

### Code Quality Checks

Run these commands from the project root:

```bash
flake8 .
mypy .
```

> Exercise 2 intentionally contains an invalid operation to demonstrate a `TypeError`. The subject notes that `mypy` is expected to report this intentional type error.

## Key Concepts Covered

- Exception propagation
- `try` and `except`
- Catching specific exception types
- Accessing exception messages with `as`
- Raising exceptions with `raise`
- Application-level data validation
- Multiple `except` handlers
- Custom exception classes
- Exception inheritance
- Catching child exceptions through a parent class
- Cleanup with `finally`
- Cleanup during early `return`

## Exercise Breakdown

### Exercise 0 - Agricultural Data Validation

**File:** `ex0/ft_first_exception.py`

**Goal:** Understand basic exception handling and exception propagation.

**Requirements:**

- Convert a temperature string to an integer.
- Test valid and invalid input.
- Catch the conversion error in the calling code.
- Demonstrate that execution continues after the error.

### Exercise 1 - Agricultural Data Validation Pipeline

**File:** `ex1/ft_raise_exception.py`

**Goal:** Raise exceptions for values that are syntactically valid but invalid for the application.

**Requirements:**

- Convert the input to an integer.
- Accept temperatures from `0` to `40` degrees Celsius, inclusive.
- Raise an exception when the temperature is too hot or too cold.
- Test valid input, invalid text, and out-of-range values.

### Exercise 2 - Different Types of Problems

**File:** `ex2/ft_different_errors.py`

**Goal:** Recognize and handle different built-in exception types.

**Requirements:**

- Trigger `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, and `TypeError` naturally.
- Catch each error using the appropriate handler.
- Attach multiple `except` handlers to one `try` statement.
- Demonstrate a successful operation that raises no exception.

### Exercise 3 - Making Your Own Error Types

**File:** `ex3/ft_custom_errors.py`

**Goal:** Create and use a custom exception hierarchy.

**Requirements:**

- Create `GardenError` as the base garden exception.
- Create `PlantError` and `WaterError` as child exceptions.
- Provide a default message for each exception class.
- Catch child exceptions specifically.
- Demonstrate that `GardenError` catches both child exception types.

### Exercise 4 - Finally Block: Always Clean Up

**File:** `ex4/ft_finally_block.py`

**Goal:** Guarantee resource cleanup whether an operation succeeds or fails.

**Requirements:**

- Validate that plant names are capitalized.
- Raise `PlantError` for an invalid plant name.
- Simulate opening and closing a watering system.
- Use `try`, `except`, and `finally` together.
- Show that `finally` executes even when `except` returns early.

## Project Structure

```text
.
|-- README.md
|-- ex0/
|   `-- ft_first_exception.py
|-- ex1/
|   `-- ft_raise_exception.py
|-- ex2/
|   `-- ft_different_errors.py
|-- ex3/
|   `-- ft_custom_errors.py
`-- ex4/
    `-- ft_finally_block.py
```

## Resources

- Python documentation: Errors and Exceptions
- Python documentation: Built-in Exceptions
- Python documentation: Defining Clean-up Actions
- The Module 02 project subject

## Conclusion

This module introduces the foundations of resilient Python programs.

You learned how to:

- Detect and handle failures without crashing
- Raise meaningful application errors
- Distinguish between different failure types
- Organize related errors using inheritance
- Guarantee cleanup with `finally`

These skills are essential for reliable data pipelines, backend services, command-line tools, and production Python applications.
