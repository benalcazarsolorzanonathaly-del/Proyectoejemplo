class FiguraGeometrica:
    def __init__(self, ancho: float, alto: float):
        self._ancho = ancho
        self._alto = alto

    @property
    def ancho(self) -> float:
        return self._ancho

    @ancho.setter
    def ancho(self, valor: float):
        if valor <= 0:
            raise ValueError("El ancho debe ser mayor que 0")
        self._ancho = valor

    @property
    def alto(self) -> float:
        return self._alto

    @alto.setter
    def alto(self, valor: float):
        if valor <= 0:
            raise ValueError("El alto debe ser mayor que 0")
        self._alto = valor

    def area(self) -> float:
        return self._ancho * self._alto

    def perimetro(self) -> float:
        pass

    def __str__(self) -> str:
        return f"FiguraGeometrica [Ancho: {self._ancho}, Alto: {self._alto}]"