# List comprehension builds the full list immediately in memory.
values = [1 if x % 2 == 0 else 0 for x in range(10)]
print(values)

# Generator expression produces values lazily as they are requested.
generated = (1 if x % 2 == 0 else 0 for x in range(10))
print(list(generated))

# `map()` applies the lambda to each item and returns an iterator.
sqr = lambda x: x * x
print(list(map(sqr, range(-2, 3))))

# `filter()` keeps only the items for which the lambda returns `True`.
print(list(filter(lambda x: x % 2 == 0, range(10))))

# Closure: inner() remembers the value of tg and closing even after tag() finshes.
def tag(tg):
    closing = tg[0] + "/" + tg[1:]

    def inner(text):
        return tg + text + closing

    return inner

b_tag = tag("<b>") # returns the function inner
print(b_tag("Monty Python")) # returns "<b>Monty Python</b>"

#Standard streams: `stderr` is separate from normal program output.
import sys
sys.stderr.write("Example error message\n")
