def longestValidParentheses(s):
    stack = [-1]
    max_len = 0

    for index in range(len(s)):
        if s[index] == "(":
            stack.append(index)
        else:
            stack.pop()

            if not stack:
                stack.append(index)
            else:
                max_len = max(max_len, index - stack[-1])

    return max_len