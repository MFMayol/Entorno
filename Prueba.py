import numpy as np
import pandas as pd

class Prueba:
    def __init__(self):
        pass

    def run(self):
        print("Hola Mundo")
    
    def numpy_test(self, a : np.array, b : np.array):
        return a + b
    
    def pandas_test(self, a : pd.DataFrame, b : pd.DataFrame):
        return a + b



if __name__ == '__main__':
    prueba = Prueba()
    prueba.run()
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    print(prueba.numpy_test(a, b))
    df_a = pd.DataFrame(a)
    df_b = pd.DataFrame(b)
    print(prueba.pandas_test(df_a, df_b))
#