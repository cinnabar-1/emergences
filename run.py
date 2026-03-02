import numpy as np

# 1. 数据：总和 > 1 则 y=1
X = np.array(
    [[0, 0, 0], [0, 1, 0], [1, 0, 0], [1, 1, 0], [1, 0, 1], [0, 1, 1], [1, 1, 1]]
)
y = np.array([[0], [0], [0], [1], [1], [1], [1]])


# 激活函数：Sigmoid (把数值压缩到 0-1)
def sigmoid(x):
    return 1 / (1 + np.exp(-x))


# Sigmoid 的导数 (用于反向传播，告诉模型调整的方向)
def sigmoid_derivative(x):
    return x * (1 - x)


# 2. 随机初始化“进化”起点 (权重)
np.random.seed(1)
w0 = 2 * np.random.random((64, 16)) - 1
# 隐藏层到输出层的权重 (4x1)
w1 = 2 * np.random.random((16, 16)) - 1

w2 = 2 * np.random.random((16, 10)) - 1

print("训练前的随机预测结果：")
print(sigmoid(np.dot(X, w0)))

# 3. 核心训练循环 (演化过程)
for iteration in range(10000):
    # 前向传播 (Forward Pass)
    input_layer = X
    layer1 = sigmoid(np.dot(input_layer, w0))
    layer2 = sigmoid(np.dot(layer1, w1))
    layer3 = sigmoid(np.dot(layer2, w2))

    # 反向传播 (Backpropagation)
    # 计算误差 (Loss)
    l2_error = y - layer2
    l2_delta = l2_error * sigmoid_derivative(layer2)
    l3_error = y - layer3
    l3_delta = l3_error * sigmoid_derivative(layer3)

    # 计算隐藏层误差
    l1_error = l2_delta.dot(w1.T)
    l1_delta = l1_error * sigmoid_derivative(layer1)
    l0_error = l3_delta.dot(w2.T)
    l0_delta = l0_error * sigmoid_derivative(layer0)

    # 更新权重
    w2 += layer2.T.dot(l3_delta)
    w1 += layer1.T.dot(l2_delta)
    w0 += input_layer.T.dot(l1_delta)


# 4. 测试
test_data = np.array([[1, 1, 0]]) # 总和为2，应该接近1
l1 = sigmoid(np.dot(test_data, w0))
l2 = sigmoid(np.dot(l1, w1))
print(f"输入 [1, 5, 0] 的预测结果: {l2[0][0]:.4f}")