def solution(s):
    answer = True
    a = len(s)
    for i in range(a):
        if s[i].isdigit():
            continue
        else:
            answer = False
    if a != 4 and a != 6:
        answer = False
    return answer
