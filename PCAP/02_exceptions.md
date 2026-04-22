# Exceptions

- If one `except` branch runs, the remaining `except` branches are skipped.
- `try` / `except` / `else`: `else` runs only if the `try` block succeeds.
- `try` / `except` / `finally`: `finally` runs whether an exception happens or not.
- `raise exc` raises the given exception.
- A bare `raise` re-raises the exception currently being handled.
- `assert` checks that an expression is truthy; otherwise it raises `AssertionError`.
- `break` cannot be used outside of a loop.
- You cannot put any more exceptions after the bare except block.
- Exceptions are objects.
- Values passed when raising an exception are stored in `args`.
- `str(exc)` formats the exception arguments for display.
- Example hierarchy paths:
  - `BaseException -> Exception -> ArithmeticError -> ZeroDivisionError`
  - `BaseException -> Exception -> LookupError -> IndexError`
  - `BaseException -> Exception -> LookupError -> KeyError`
  - `BaseException -> KeyboardInterrupt`
  - `BaseException -> Exception -> MemoryError`
  - `BaseException -> Exception -> ArithmeticError -> OverflowError`

Reference: <https://docs.python.org/3/library/exceptions.html>
