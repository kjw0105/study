def solution(s):
    answer = True
    slen = len(s)
    stack = []
    for i in range(slen):
        if len(stack) == 0 and s[i] == ')':
            return False
        elif i == 0 or s[i] == '(':
            stack.append(s[i])
        elif s[i] == ')' and len(stack) > 0:
            stack.pop()

    if len(stack) >= 1:
        return False
    return True
