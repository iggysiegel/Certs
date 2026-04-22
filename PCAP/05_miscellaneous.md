# Miscellaneous

- A generator can produce a series of values and control iteration.
- An iterator should provide `__iter__()` and `__next__()`.
- `__iter__()` should return the iterator object itself.
- `__next__()` returns the next value or raises `StopIteration`.
- Conditional expression form: `value_if_true if condition else value_if_false`
- Brackets create a list; parentheses can create a generator expression.
- Generators do not have a length, so `len(generator)` raises `TypeError`.
- A lambda function is an anonymous function.
- Lambda form: `lambda parameters: expression`
- `map(function, iterable)` applies the function to each element and returns an iterator.
- `filter(function, iterable)` returns only the elements for which the function is true.
- A closure lets a function remember values from an enclosing scope after that scope is gone.
- File modes:
  - read mode: read only
  - write mode: write only
  - update mode: read and write
- `TextIOBase` is for text streams; `BufferedIOBase` can handle binary data.
- Standard streams:
  - `sys.stdin` is standard input
  - `sys.stdout` is standard output
  - `sys.stderr` is standard error
- `write()` does not add a newline automatically.
- `bytearray` is a mutable sequence of bytes.
- Each `bytearray` element must be an integer from `0` to `255`.
- `readinto(buffer)` fills a buffer with bytes from a stream.
- Common stream methods:
  - `read(number)`
  - `readline()`
  - `readlines(number)`
  - `write(string)`
  - `write(bytearray)`

Example: [examples/misc_examples.py](examples/misc_examples.py)
