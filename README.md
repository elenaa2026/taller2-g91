# taller2-g91

Repositorio del **Taller 2 (Grupo 91)** de la asignatura Programación (23200): la clase `Rectangulo` (rectángulos con lados paralelos a los ejes).

Este repositorio contiene:

- [`src/taller2/rectangulo.py`](src/taller2/rectangulo.py): el **esqueleto de la clase** `Rectangulo`, con los nombres de los métodos, sus parámetros y sus anotaciones de tipo, y `pass` en el cuerpo. Es el fichero que debes completar.
- [`tests/test_rectangulo.py`](tests/test_rectangulo.py): las **pruebas** de la clase. Algunas ya están completas y sirven de modelo; las marcadas con `pytest.skip("Por completar")` debes completarlas tú.
- [`prueba_rectangulo.py`](prueba_rectangulo.py): un **script de prueba** con los ejemplos del enunciado y algunos más.
- [`salida_esperada.txt`](salida_esperada.txt): la **salida exacta** que debe producir el script de prueba si tu clase es correcta.

> [!NOTE]
> **En este taller se permite el uso de asistentes de IA.** El Codespace tiene habilitadas todas las sugerencias de código de VS Code y GitHub Copilot.

---

## 1. Crear tu propia copia del repositorio

1. En la página de este repositorio en GitHub, pulsa el botón verde **"Use this template"** → **"Create a new repository"**.
2. Selecciona tu cuenta personal como propietario, mantén el nombre **`taller2-g91`** y márcalo como **privado**.
3. Pulsa **"Create repository"**.

## 2. Levantar un Codespace

En **tu** repositorio: botón verde **"Code"** → pestaña **"Codespaces"** → **"Create codespace on main"**. Al terminar la instalación (`uv sync`) se abrirá el fichero `src/taller2/rectangulo.py`.

## 3. Resolver el taller

1. **Programa la clase** en `src/taller2/rectangulo.py`, sustituyendo cada `pass` por tu implementación. **No cambies los nombres de los métodos ni de sus parámetros.**
2. **Ejecuta el script de prueba** y compara su salida con la esperada:
   ```bash
   uv run python prueba_rectangulo.py                   # ver la salida
   uv run python prueba_rectangulo.py > mi_salida.txt   # guardarla en un fichero
   diff mi_salida.txt salida_esperada.txt              # sin salida: coinciden
   ```
   Si `diff` no muestra nada, tu salida coincide exactamente con la esperada. Si muestra líneas, son las que difieren: las que empiezan por `<` son las tuyas y las que empiezan por `>`, las esperadas.
3. **Completa las pruebas** de `tests/test_rectangulo.py` marcadas con `pytest.skip("Por completar")` y ejecútalas:
   ```bash
   uv run pytest -v
   ```
   Las pruebas pendientes aparecen como `SKIPPED`. Al final, todas deben aparecer como `PASSED`.

## 4. Guardar y subir tus cambios

Pestaña **"Source Control"** → escribe un mensaje → **"Commit"** → **"Sync Changes"**. O desde la terminal:

```bash
git add .
git commit -m "Taller 2: clase Rectangulo"
git push
```

## 5. Terminar la ejecución del Codespace

`F1` → **"Stop Current Codespace"**. Un Codespace abierto sigue consumiendo horas de la cuota gratuita aunque no lo uses.
