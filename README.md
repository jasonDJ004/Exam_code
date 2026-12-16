# Longest valid parentheses

Run with Python 3. The program reads one line of up to 30,000 parentheses and prints the length of the longest contiguous balanced substring.

```sh
echo ')()())' | python3 solution.py
# 4
python3 -m unittest
```

The stack holds a boundary index (initially -1) followed by unmatched opening indices. An unmatched closing parenthesis resets the boundary. After a match, the remaining top is the closest index the balanced substring cannot include. Subtracting it from the current index gives the longest balanced suffix ending there.

Each index is pushed and popped at most once, giving O(n) time and O(n) worst-case space.
