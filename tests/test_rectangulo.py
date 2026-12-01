"""Pruebas de la clase Rectangulo (Taller 2, inciso 5).

Las pruebas que ya están completas sirven de modelo. Las marcadas con
``pytest.skip("Por completar")`` debes completarlas tú: borra la línea del
``skip`` y escribe la prueba que se describe en su docstring.

Ejecuta las pruebas desde la raíz del proyecto con:

    uv run pytest -v
"""

import pytest

from taller2.rectangulo import Rectangulo


@pytest.fixture
def a() -> Rectangulo:
    """Rectángulo de esquinas (0, 0) y (4, 3): área 12."""
    return Rectangulo((0, 0), (4, 3))


@pytest.fixture
def b() -> Rectangulo:
    """Rectángulo de esquinas (2, 1) y (6, 5): área 16, se corta con a."""
    return Rectangulo((2, 1), (6, 5))


# --- Inciso 1: constructor, representación e igualdad ---


def test_esquinas_en_cualquier_orden(a):
    assert Rectangulo((4, 3), (0, 0)) == a
    assert Rectangulo((4, 0), (0, 3)) == a


def test_esquinas_normalizadas():
    r = Rectangulo((6, 5), (2, 1))
    assert r.esquina_inferior == (2, 1)
    assert r.esquina_superior == (6, 5)


def test_repr(a):
    assert repr(a) == "Rectangulo((0, 0), (4, 3))"


def test_degenerado_ancho_nulo():
    with pytest.raises(ValueError):
        Rectangulo((1, 1), (1, 5))


def test_degenerado_alto_nulo():
    """Un rectángulo con alto nulo debe lanzar ValueError."""
    pytest.skip("Por completar")


# --- Inciso 2: constructor alternativo ---


def test_desde_centro(a):
    assert Rectangulo.desde_centro((2, 1.5), 4, 3) == a


def test_desde_centro_dimensiones_no_positivas():
    """desde_centro debe lanzar ValueError si el ancho o el alto no son positivos.

    Comprueba al menos un ancho negativo y un alto igual a cero.
    """
    pytest.skip("Por completar")


# --- Inciso 3: medidas, pertenencia y comparación ---


def test_medidas(a):
    assert (a.ancho, a.alto) == (4, 3)
    assert a.area == 12
    assert a.perimetro == 14


def test_contiene_punto_interior(a):
    assert (2, 1) in a


def test_contiene_borde_y_exterior(a):
    """Un punto del borde (por ejemplo, una esquina) pertenece al rectángulo;
    un punto exterior, no."""
    pytest.skip("Por completar")


def test_comparacion_por_area(a, b):
    assert a < b
    assert not b < a


# --- Inciso 4: intersección, envolvente y área de la unión ---


def test_interseccion(a, b):
    assert a & b == Rectangulo((2, 1), (4, 3))


def test_interseccion_disjuntos(a):
    assert a & Rectangulo((5, 5), (6, 6)) is None


def test_interseccion_degenerada(a):
    """Dos rectángulos que solo comparten un lado o una esquina tienen
    intersección degenerada: & debe devolver None."""
    pytest.skip("Por completar")


def test_envolvente(a, b):
    assert a | b == Rectangulo((0, 0), (6, 5))


def test_area_union(a, b):
    assert a.area_union(b) == 24
    assert a.area_union(Rectangulo((5, 5), (6, 6))) == 13


# --- Propiedades geométricas ---


def test_interseccion_conmutativa(a, b):
    assert a & b == b & a


def test_rectangulo_contenido(a):
    """Si c está contenido en a, entonces a & c == c y a | c == a.

    Usa, por ejemplo, c = Rectangulo((1, 1), (2, 2)).
    """
    pytest.skip("Por completar")
