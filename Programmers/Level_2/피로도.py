def solution(k, dungeons):
    global visited, answer
    answer = 0
    visited = [False for _ in range(len(dungeons))]
    
    dfs(k, dungeons, 0)
    return answer

def dfs(k, dungeons, cnt):
    global answer
    if cnt > answer:
        answer = cnt
        
    for i in range(len(dungeons)):
        if not visited[i] and k >= dungeons[i][0]:
            visited[i] = True
            dfs(k-dungeons[i][1], dungeons, cnt + 1)
            visited[i] = False
            
            