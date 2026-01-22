# 广度优先搜索
# 通常通过队列（一般是双端队列来实现）
from collections import deque # 这里导入双端对列，方便后续操作
adj = [
    [1, 2],
    [0, 3],
    [0],
    [1]
]


def bfs(start_node):
    quene = deque([start_node])

    visited = set([start_node])  # 标记起点

    while quene:
        u = quene.popleft()
        print(f"正在处理: {u}")

        for v in adj[u]:
            if v not in visited:
                visited.add(v)  # 标记
                quene.append(v)  # 入队
            
bfs(0)

# 双端队列，实际上就是既可以从左边存取，又可以从右边存取（相当于stack+list）
d = deque([1, 2, 3])  # 本质上还是一个队列，不能多个队列，但是可以嵌套
print(d)
d.append(4)  # 右边操作（list）
print(d)
x = d.pop()
print(x)
d.appendleft(0)  # 左边操作（stack）
print(d)
y = d.popleft() 
# 这里其实也可以选择pop（0），但是这个无法对双端队列使用，只能对普通的list使用
# 并且pop（0）的时间复杂度为O（N），而popleft（）的时间复杂度为O（1）（经过特殊优化）
print(y)