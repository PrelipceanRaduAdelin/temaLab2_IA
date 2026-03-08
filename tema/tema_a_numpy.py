import numpy as np

SEED = 32

def generate_matrix():
    np.random.seed(SEED)
    matrix_A = np.random.randint(1, 11, size=(4, 3))
    matrix_B = np.random.randint(1, 11, size=(3, 5))
    return matrix_A, matrix_B

def matrix_product(matrix_A, matrix_B):
    return matrix_A @ matrix_B

matrix_A = generate_matrix()[0]
matrix_B = generate_matrix()[1]
matrix_C = matrix_product(matrix_A, matrix_B)

def bonus():
    np.random.seed(SEED)
    matrix_M = np.random.randint(1, 11, size=(3, 3))
    matrix_M_inv = np.linalg.inv(matrix_M)
    matrix_M_det = np.linalg.det(matrix_M)
    matrix_M_close = np.allclose(matrix_M_inv, np.identity(3), rtol=1e-05, atol=1e-08, equal_nan=False)
    print(f"Matricea M:\n{matrix_M}")
    print("------------------------------------")
    print(f"Inversa matricei M:\n{matrix_M_inv}")
    print("------------------------------------")
    print(f"Determinantul matricei M: {matrix_M_det:.2f}")
    print("------------------------------------")
    print(f"Este aproape de matricea identitate:{matrix_M_close}")

print("====================================")
print(f"Produsul matriceal:\n{matrix_C}")
print("------------------------------------")
print(f"Suma tuturor elementelor din C: {sum(sum(matrix_C))}")
print("------------------------------------")
print(f"Media pe coloane: {np.mean(matrix_C, axis=0)}")
print("------------------------------------")
print(f"Maximul global: {np.max(matrix_C)}")
print("====================================")
print("Bonus:")
print("------------------------------------")
bonus()
print("====================================")