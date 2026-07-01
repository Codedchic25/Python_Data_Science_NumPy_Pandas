import numpy as np

def s15_ex2_rezolvare_sistem_liniar():
    A = np.array([[3, 1, -1], [1, -2, 2], [1, 1, 1]])
    b = np.array([4, -2, 5])
    return np.linalg.solve(A, b)

def s15_ex3_neuron_relu(X, W, b):
    z = np.dot(X, W) + b
    return np.maximum(0.0, z)

def s15_ex5_retea_doua_straturi_vectorizata():
    X = np.random.randn(4, 3)
    W1 = np.random.randn(3, 5)
    b1 = np.zeros((1, 5))
    W2 = np.random.randn(5, 2)
    b2 = np.zeros((1, 2))
    H1 = np.maximum(0, np.dot(X, W1) + b1)
    return np.dot(H1, W2) + b2
