# 深度优先搜索
# 通常是通过递归或者栈来实现
# 此处用邻接表来存图
adj = [
    [1, 2],
    [0, 3],
    [0],
    [1]
]

visited = set() # 准备一个集合，用于记录过去的点（防止死循环）

def dfs(u):
    if u in visited:
        return

    visited.add(u)
    print(u)
    for v in adj[u]:
        dfs(v)

dfs(0)