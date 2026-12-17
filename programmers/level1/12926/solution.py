def solution(s, n):
    answer = ''
    a=len(s)
    for i in range(a):
        if(s[i]==' '):
            answer+=' '
            continue
        if('a'<=s[i]<='z'):
            answer+=chr(((ord(s[i])+n)%97)%26+97)
        else:
            answer+=chr(((ord(s[i])+n)%65)%26+65)
    return answer
