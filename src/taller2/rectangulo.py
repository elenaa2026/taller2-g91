# rectangulo.py
"""Clase Rectangulo: rectángulos con lados paralelos a los ejes (Taller 2)."""

Punto = tuple[float, float]


class Rectangulo:
    """Rectángulo [xmin, xmax] x [ymin, ymax] con lados paralelos a los ejes.

    Invariante: xmin < xmax e ymin < ymax.
    """

    # ---------- Inciso 1 ----------

    def __init__(self, p: Punto, q: Punto) -> None:
        """Crea el rectángulo de esquinas opuestas p y q, dadas en cualquier orden."""
        pass

    @property
    def esquina_inferior(self) -> Punto:
        """Esquina inferior izquierda (xmin, ymin), de solo lectura."""
        pass

    @property
    def esquina_superior(self) -> Punto:
        """Esquina superior derecha (xmax, ymax), de solo lectura."""
        pass

    def __repr__(self) -> str:
        """Representación: Rectangulo((xmin, ymin), (xmax, ymax))."""
        pass

    def __eq__(self, otro: object) -> bool:
        """R == S si tienen las mismas esquinas normalizadas."""
        pass

    # ---------- Inciso 2 ----------

    @classmethod
    def desde_centro(cls, centro: Punto, ancho: float, alto: float) -> "Rectangulo":
        """Crea el rectángulo de centro, ancho y alto dados."""
        pass

    # ---------- Inciso 3 ----------

    @property
    def ancho(self) -> float:
        """Ancho: xmax - xmin."""
        pass

    @property
    def alto(self) -> float:
        """Alto: ymax - ymin."""
        pass

    @property
    def area(self) -> float:
        """Área: ancho * alto."""
        pass

    @property
    def perimetro(self) -> float:
        """Perímetro: 2 * (ancho + alto)."""
        pass

    def __contains__(self, punto: Punto) -> bool:
        """punto in R: el punto pertenece al rectángulo (borde incluido)."""
        pass

    def __lt__(self, otro: "Rectangulo") -> bool:
        """R < S: compara por área."""
        pass

    # ---------- Inciso 4 ----------

    def __and__(self, otro: "Rectangulo") -> "Rectangulo | None":
        """R & S: intersección, o None si es vacía o degenerada."""
        pass

    def __or__(self, otro: "Rectangulo") -> "Rectangulo":
        """R | S: menor rectángulo que contiene a los dos."""
        pass

    def area_union(self, otro: "Rectangulo") -> float:
        """Área de la unión por inclusión-exclusión."""
        pass
