def solution(participant, completion):
    answer = ''
    a=len(participant)
    b=len(completion)
    par={}
    for i in range(a):
        if(participant[i] not in par):
            par[participant[i]]=1
        else:
            par[participant[i]]+=1
    for i in range(b):
        if(completion[i] in par):
            par[completion[i]]-=1
    for key in par:
         if(par[key]==1):
                answer=key
    return answer
