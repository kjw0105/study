def solution(nums):
    answer = 0
    length = len(nums)
    unique = []
    for i in range(length):
        if nums[i] not in unique:
            unique.append(nums[i])
            answer += 1
        elif nums[i] in unique:
            continue
    result = length // 2
    if answer > result:
        answer = result
    return answer
