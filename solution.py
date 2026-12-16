def longest_valid_parentheses(s: str) -> int:
    stack = [-1]
    longest = 0

    for index, char in enumerate(s):
        if char == "(":
            stack.append(index)
        elif len(stack) == 1:
            # A valid substring can't cross an unmatched closing parenthesis.
            stack[0] = index
        else:
            stack.pop()
            longest = max(longest, index - stack[-1])

    return longest
