import numpy as np

# 1. 准备数据 (输入: 3个神经元, 输出: 1个结果)
# 规律：输出总是等于输入的第一个数
X = np.array([[1, 0, 0], [1, 1, 1], [0, 0, 1], [0, 1, 0]])
y = np.array([[1], [1], [0], [0]])

# 2. 随机初始化“进化”起点 (权重)
# 我们只有一层连接，所以权重是 3x1 的矩阵
np.random.seed(1)
weights = 2 * np.random.random((3, 1)) - 1

# 激活函数：Sigmoid (把数值压缩到 0-1)
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Sigmoid 的导数 (用于反向传播，告诉模型调整的方向)
def sigmoid_derivative(x):
    return x * (1 - x)

print("训练前的随机预测结果：")
print(sigmoid(np.dot(X, weights)))

# 3. 核心训练循环 (演化过程)
for iteration in range(10000):
    # 前向传播 (Forward Pass)
    input_layer = X
    outputs = sigmoid(np.dot(input_layer, weights))

    # 计算误差 (Loss)
    error = y - outputs

    # 反向传播 (Backpropagation)
    # 这一步最关键：误差 * 激活函数的斜率 = 调整力度
    adjustments = error * sigmoid_derivative(outputs)
    
    # 更新权重 (Gradient Descent)
    weights += np.dot(input_layer.T, adjustments)

print("\n训练 10000 次后的权重（你可以看到第一个权重变得很大）：")
print(weights)

print("\n训练后的预测结果（接近 1, 1, 0, 0）：")
print(sigmoid(np.dot(X, weights)))