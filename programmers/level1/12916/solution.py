def solution(s):
    answer = True

    pcnt = 0
    ycnt = 0
    b = len(s)

    for i in range(0, b):
        ch = s[i]
        if ch == 'p' or ch == 'P':
            pcnt = pcnt + 1

        if ch == 'y' or ch == 'Y':
            ycnt = ycnt + 1

    if pcnt != ycnt:
        answer = False
    return answer
