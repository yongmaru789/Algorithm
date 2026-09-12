import math

def solution(progresses, speeds):
    days = [math.ceil((100 - p) / s) for p, s in zip(progresses, speeds) ]
    answer = []
    count = 0
    release_day = days[0]
    
    for d in days:
        if d <= release_day:
            count += 1
        else:
            answer.append(count)
            count = 1
            release_day = d
            
    answer.append(count)    
    
    return answer