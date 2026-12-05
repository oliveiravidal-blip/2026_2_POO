import math

class Retangulo:
    def __init__(self, b: float, h: float):
        if b <= 0 or h <= 0:
            raise ValueError("Base e altura devem ser positivas.")
        self._b = float(b)
        self._h = float(h)

    def get_base(self) -> float:
        return self._b

    def get_altura(self) -> float:
        return self._h

    def calc_area(self) -> float:
        return self._b * self._h

    def calc_diagonal(self) -> float:
        return math.sqrt(self._b**2 + self._h**2)

    def __str__(self):
        return f"Retângulo: Base = {self._b}, Altura = {self._h}"


class Quadrado(Retangulo):
    def __init__(self, l: float):
        super().__init__(l, l)

    def __str__(self):
        return f"Quadrado: Lado = {self._b}"


if __name__ == "__main__":
    r = Retangulo(3, 4)
    print(r)
    print(f"Área: {r.calc_area()}, Diagonal: {r.calc_diagonal()}")

    q = Quadrado(5)
    print(q)
    print(f"Área: {q.calc_area()}, Diagonal: {q.calc_diagonal():.2f}")