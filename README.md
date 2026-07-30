# Taller 3 - Matemáticas Discretas I

**Programación discreta:** Criptografía, Grafos, Álgebra de Boole y Simulación Cuántica

**Integrantes:** Miguel Angel Hincapie Santacruz - Johan Santiago Monroy Bolaños

**Lenguaje:** Python 3 (sin librerías externas)

---

## Instrucciones de ejecución

### 1. Clonar el repositorio

Clona el repositorio o descarga los archivos del proyecto.

### 2. Verificar Python

Asegúrate de tener Python 3.6 o superior instalado.

Puedes comprobarlo ejecutando:

```bash
python --version

o:

python3 --version
3. Ejecutar los módulos

Para ejecutar cada módulo de forma independiente y visualizar su demostración, utiliza los siguientes comandos desde la carpeta raíz del proyecto.

Punto 1 - Cifrado César
python src/cesar.py
Punto 2 - RSA de juguete
python src/rsa.py
Punto 3 - MPC - Promedio secreto
python src/mpc.py
Punto 4 - Dijkstra - Ruta más corta
python src/dijkstra.py
Punto 5 - Cierre de estación - Impacto en la red
python src/impacto.py
Punto 6 - Coloreo de grafos
python src/punto06_coloreo.py

Este módulo genera una coloración de un grafo de conflictos y muestra las franjas utilizadas.

Punto 7 - Tablas de verdad
python src/punto07_tablas_verdad.py

Este módulo genera las tablas de verdad de las expresiones booleanas definidas en el programa.

Punto 8 - Simplificación booleana
python src/punto08_simplificacion.py

Este módulo simplifica funciones booleanas mediante minterminos.

Punto 9 - Entropía de Shannon
python src/punto09_shannon.py

Este módulo calcula las frecuencias, probabilidades y entropía de Shannon de los textos definidos en el programa.

Punto 10 - Simulador elemental de un qubit
python src/punto10_qubit.py

Este módulo simula un qubit, permite aplicar compuertas cuánticas y calcula probabilidades de medición.

Ejecución de las pruebas

Los puntos 6 al 10 cuentan además con pruebas automatizadas utilizando unittest.

Las pruebas se encuentran en la carpeta:

tests/
Test del punto 6

Desde la carpeta raíz del proyecto:

python -m unittest tests.test_punto06 -v
Test del punto 7
python -m unittest tests.test_punto07 -v
Test del punto 8
python -m unittest tests.test_punto08 -v
Test del punto 9
python -m unittest tests.test_punto09 -v
Test del punto 10
python -m unittest tests.test_punto10 -v

La opción -v permite visualizar detalladamente el resultado de cada prueba.

Ejecutar todos los tests

Para ejecutar todas las pruebas automatizadas de los puntos 6 al 10 de una sola vez:

python -m unittest discover -s tests -v

Si todas las pruebas son exitosas, se mostrará:

OK
Estructura del proyecto
Taller-3.1/
│
├── src/
│   ├── cesar.py
│   ├── rsa.py
│   ├── mpc.py
│   ├── dijkstra.py
│   ├── impacto.py
│   ├── punto06_coloreo.py
│   ├── punto07_tablas_verdad.py
│   ├── punto08_simplificacion.py
│   ├── punto09_shannon.py
│   └── punto10_qubit.py
│
├── tests/
│   ├── test_punto06.py
│   ├── test_punto07.py
│   ├── test_punto08.py
│   ├── test_punto09.py
│   └── test_punto10.py
│
└── README.md
Dependencias

El proyecto utiliza únicamente Python 3 y no requiere instalar librerías externas.

Los puntos 6 al 10 utilizan módulos incluidos en la biblioteca estándar de Python, como unittest, math, random y collections.