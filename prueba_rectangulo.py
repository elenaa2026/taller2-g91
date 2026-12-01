"""Script de prueba de la clase Rectangulo (Taller 2).

Ejecútalo desde la raíz del proyecto con:

    uv run python prueba_rectangulo.py

y compara su salida con el fichero salida_esperada.txt. Si tu clase es correcta,
las dos salidas deben coincidir exactamente.
"""

from taller2.rectangulo import Rectangulo


def comprobar_error(descripcion: str, funcion) -> None:
    """Ejecuta funcion() y muestra si lanza ValueError, como exige la precondición."""
    try:
        funcion()
        print(f"{descripcion}: NO se lanzó ValueError")
    except ValueError:
        print(f"{descripcion}: ValueError")


print("=== Inciso 1: constructor, representación e igualdad ===")
a = Rectangulo((0, 0), (4, 3))
b = Rectangulo((6, 5), (2, 1))
print(a)
print(b)
print(Rectangulo((4, 0), (0, 3)) == a)
print(Rectangulo((-1, -2), (1, 2)))
print(a.esquina_inferior, a.esquina_superior)
print(a == b, a == "no es un rectángulo")
comprobar_error("Ancho nulo", lambda: Rectangulo((1, 1), (1, 5)))
comprobar_error("Alto nulo", lambda: Rectangulo((0, 2), (3, 2)))

print()
print("=== Inciso 2: constructor alternativo ===")
r = Rectangulo.desde_centro((2, 1.5), 4, 3)
print(r)
print(r == a)
print(Rectangulo.desde_centro((0, 0), 2, 2))
comprobar_error("Ancho negativo", lambda: Rectangulo.desde_centro((0, 0), -2, 1))
comprobar_error("Alto cero", lambda: Rectangulo.desde_centro((0, 0), 2, 0))

print()
print("=== Inciso 3: medidas, pertenencia y comparación ===")
print(a.ancho, a.alto, a.area, a.perimetro)
print(b.ancho, b.alto, b.area, b.perimetro)
print((2, 1) in a, (4, 3) in a, (5, 1) in a, (0, -0.5) in a)
print(a < b, b < a)
print(sorted([b, a, Rectangulo((0, 0), (1, 1))]))

print()
print("=== Inciso 4: intersección, envolvente y área de la unión ===")
print(a & b)
print(b & a)
print(a | b)
print(a.area_union(b))
print(a & Rectangulo((4, 0), (6, 2)))
print(a & Rectangulo((4, 3), (5, 5)))
print(a & Rectangulo((5, 5), (6, 6)))
print(a.area_union(Rectangulo((5, 5), (6, 6))))
c = Rectangulo((1, 1), (2, 2))
print(a & c == c, a | c == a)
print(a.area_union(c))
