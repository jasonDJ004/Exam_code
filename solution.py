def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest balanced substring."""
    # The bottom index marks the last unmatched closing parenthesis.
    stack = [-1]
    best = 0
    for i, char in enumerate(s):
        if char == "(":
            stack.append(i)
        elif len(stack) == 1:
            stack[0] = i
        else:
            stack.pop()
            # Everything after the nearest unmatched index is balanced.
            best = max(best, i - stack[-1])
    return best


if __name__ == "__main__":
    import sys

    print(longest_valid_parentheses(sys.stdin.readline().strip()))
