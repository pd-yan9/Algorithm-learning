# 一般来说，图的存储主要有两种方式，一种是邻接矩阵，一种是邻接表,python中还可以用字典来实现
# 我们假设有4个点 0 1 2 3，关系如下：0和1无相连，0和2无相连，2单方面连接3
# 邻接矩阵：

# n = 4
# graph = [[0] * n for _ in range(n)] # 初始化一个4*4的矩阵，每个元素都为0
# # 0和1无相连
# graph[0][1] = 1
# graph[1][0] = 1
# # 0和2无相连
# graph[0][2] = 1
# graph[2][0] = 1
# # 2单方面连接3
# graph[2][3] = 1
# # 查看矩阵
# for row in graph:
#     print(row)


# 邻接表：

# n = 4
# adj = [[] for _ in range(n)]
# # 0和1无相连
# adj[0].append(1)
# adj[1].append(0)
# # 0和2无相连
# adj[0].append(2)
# adj[2].append(0)
# # 2单方面连接3
# adj[2].append(3)
# # 查看邻接表
# for i in range(n):
#     print(f"{i} 的邻居: {adj[i]}")


# 字典：

# from collections import defaultdict  # 这里defaultdict的意思是如果key不存在，则自动创建一个空的list
# graph = defaultdict(list)
# # 0和1无相连
# graph[0].append(1)
# graph[1].append(0)
# # 0和2无相连
# graph[0].append(2)
# graph[2].append(0)
# # 2单方面连接3
# graph[2].append(3)
# # 查看字典
# print(graph)


# 对于带权图
# 假如有3个点0 1 2，其中0到1的距离是5，0到2的距离是10
# 我们可以用邻接矩阵来存储

# n = 3
# graph = [[] for _ in range(n)]
# # 0到1的距离是5
# graph[0].append((1, 5))
# # 0到2的距离是10
# graph[0].append((2, 10))
# # 查看矩阵
# for row in graph:
#     print(row)

