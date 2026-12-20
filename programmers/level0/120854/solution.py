def solution(strlist):
    answer = []
    anslen = len(strlist)
    for i in range(anslen):
        answer.append(len(strlist[i]))
    return answer
