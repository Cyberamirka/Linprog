import numpy as np



class Step:
    """
        Step - класс контейнер хранящий в себе симплекс-таблицу (этапы решения)
    """

    def __init__(self, table: np.ndarray, out_var: tuple, basis: list):
        self.table: np.ndarray = table
        self.out_variable: tuple = out_var
        self.basis: list = basis

    def __str__(self):
        return f"Simplex table:\n{self.table}\nout_variable: {self.table[self.out_variable]}\nbasis variable: {self.basis}\n"



class Result:
    """
    Result - класс контейнер хранящий в себе результат вычислений и сообщение об статусе решения
    """

    def __init__(self, z: float, var: np.ndarray[float], msg: str, issolve: bool):
        self.z: float = z
        self.variables: np.ndarray[float] = var
        self.msg: str = msg
        self.issolve: bool = issolve

    def __str__(self):
        return f"Result:\nz: {self.z}\nvars: {self.variables}\nmessage: {self.msg}\nsolve status: {self.issolve}"
