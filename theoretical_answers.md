## THEORETICAL ANSWERS

### 1. Mutable vs Immutable Data Types

Mutable data types can be changed after creation.
Examples: list, dictionary, set.

Example:

```python
numbers = [1, 2, 3]
numbers.append(4)
print(numbers)   # Output: [1, 2, 3, 4]
```

Immutable data types cannot be changed after creation.
Examples: int, float, string, tuple.

Example:

```python
text = "hello"
# text[0] = "H"   # This gives an error because strings are immutable
text = "Hello"
print(text)      # Output: Hello
```

### 2. Purpose of try-except

The try-except block is used to handle errors without stopping the program.
It is useful when an operation may fail, such as invalid input, division by zero, or file handling.

Example:

```python
try:
    value = int("abc")
except ValueError:
    print("Invalid input. Cannot convert to integer.")
```

### 3. Difference between Function and Generator

A function returns a value using return and finishes execution.

A generator uses yield to produce values one by one, which makes it more memory efficient.

Example of a function:

```python
def get_numbers():
    return [1, 2, 3]
```

Example of a generator:

```python
def generate_numbers():
    yield 1
    yield 2
    yield 3

# Using generator
for number in generate_numbers():
    print(number)
```
