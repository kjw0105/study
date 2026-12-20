def solution(arr):
    answer = []
    length = len(arr)
    for i in range(length):
        if i == 0:
            answer.append(arr[i])
        elif arr[i - 1] == arr[i]:
            continue
        elif arr[i - 1] != arr[i]:
            answer.append(arr[i])
    return answer
