def solution(s):
    answer = ''
    a = len(s)
    cnt = 0
    for i in range(a):
        if s[i] == ' ':
            cnt = 0
            answer += ' '
            continue
        if cnt % 2 == 0 and s[i] != ' ':
            answer += s[i].upper()
        elif cnt % 2 == 1 and s[i] != ' ':
            answer += s[i].lower()
        cnt += 1
    return answer
