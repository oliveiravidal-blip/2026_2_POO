from abc import ABC, abstractmethod
import math

class Figura3D(ABC):
    @abstractmethod
    def get_volume(self) -> float:
        pass


class Esfera(Figura3D):
    def __init__(self, raio: float):
        if raio <= 0:
            raise ValueError("O raio da esfera deve ser positivo.")
        self._raio = float(raio)

    def get_volume(self) -> float:
        return (4 / 3) * math.pi * (self._raio ** 3)

    def __str__(self):
        return f"Esfera: Raio = {self._raio}"


class Cubo(Figura3D):
    def __init__(self, lado: float):
        if lado <= 0:
            raise ValueError("O lado do cubo deve ser positivo.")
        self._lado = float(lado)

    def get_volume(self) -> float:
        return self._lado ** 3

    def __str__(self):
        return f"Cubo: Lado = {self._lado}"


if __name__ == "__main__":
    figuras: list[Figura3D] = [
        Esfera(3.0),
        Cubo(4.0)
    ]

    for fig in figuras:
        print(f"{fig} | Volume: {fig.get_volume():.2f}")