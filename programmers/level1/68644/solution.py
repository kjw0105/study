def solution(numbers):
    answer = []
    a=len(numbers)
    for i in range(a):
        for j in range(i):
            if(numbers[i]+numbers[j] in answer):
                continue
            else:
                answer.append(numbers[i]+numbers[j])

    answer=sorted(answer)
    return answer
