# Longest Valid Parentheses

`longest_valid_parentheses(s)` returns the length of the longest well-formed substring in a string of parentheses.

```python
from solution import longest_valid_parentheses

longest_valid_parentheses("(()")     # 2
longest_valid_parentheses(")()())")  # 4
longest_valid_parentheses("")        # 0
```

The stack tracks unmatched opening parentheses and the last unmatched closing parenthesis. It starts with `-1` so a valid substring can start at the first character. After matching a pair, the distance to the index left on top gives the length of the valid substring ending there.

The function takes O(n) time and O(n) space in the worst case.
