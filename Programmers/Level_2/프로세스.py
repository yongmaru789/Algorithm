from collections import deque

def solution(priorities, location):
    q = deque([(i, p) for i, p in enumerate(priorities)])
    sorted_p = sorted(priorities, reverse=True)
    answer = 0
    
    while q:
        curr = q.popleft()
        if curr[1] == sorted_p[answer]:
            answer += 1
            if curr[0] == location:
                return answer
        else:
            q.append(curr)