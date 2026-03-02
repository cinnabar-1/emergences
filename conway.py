import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 1. 定义宇宙的大小
N = 500
ON = 255
OFF = 0
vals = [ON, OFF]

# 2. 随机初始化宇宙（给一部分格子“生命”）
# 这里可以看作是系统的初始“阴阳”分布
grid = np.random.choice(vals, N*N, p=[0.1, 0.9]).reshape(N, N)

def update(frameNum, img, grid, N):
    # 复制一份当前的宇宙，用于计算下一轮的状态
    newGrid = grid.copy()
    for i in range(N):
        for j in range(N):
            # 3. 计算每个细胞周围 8 个邻居的活细胞数量（系统的相互作用）
            total = int((grid[i, (j-1)%N] + grid[i, (j+1)%N] + 
                         grid[(i-1)%N, j] + grid[(i+1)%N, j] + 
                         grid[(i-1)%N, (j-1)%N] + grid[(i-1)%N, (j+1)%N] + 
                         grid[(i+1)%N, (j-1)%N] + grid[(i+1)%N, (j+1)%N])/255)

            # 4. 康威生命游戏的核心规则（简单的底层逻辑）：
            if grid[i, j]  == ON:
                if (total < 2) or (total > 3):
                    newGrid[i, j] = OFF # 孤独或拥挤导致死亡
            else:
                if total == 3:
                    newGrid[i, j] = ON # 环境适宜，生命诞生

    # 更新图像
    img.set_data(newGrid)
    grid[:] = newGrid[:]
    return img,

# 设置动画
fig, ax = plt.subplots()
img = ax.imshow(grid, interpolation='nearest', cmap='binary')
i = animation.FuncAnimation(fig, update, fargs=(img, grid, N, ),
                              frames = 10,
                              interval=50,
                              save_count=50)

plt.show()