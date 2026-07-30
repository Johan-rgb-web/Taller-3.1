# Documento de explicación – Taller 3
## Matemáticas Discretas I – Puntos 1 a 10

---

## 1. Cifrado César

### Problema que resuelve

El programa cifra y descifra mensajes utilizando el cifrado César. También permite probar todos los desplazamientos posibles para encontrar el mensaje original sin conocer la clave.

### Idea matemática

Cada letra se reemplaza por otra que está `k` posiciones más adelante en el alfabeto. Esto se modela mediante aritmética modular:

\[
C = P + k \pmod{26}
\]

donde:

- `P` es la posición de la letra original.
- `C` es la posición de la letra cifrada.
- `k` es el desplazamiento.

Para descifrar:

\[
P = C - k \pmod{26}
\]

Como solamente existen 26 desplazamientos posibles, es posible probarlos todos mediante fuerza bruta.

### Ejecución

Desde la carpeta raíz del proyecto:

```text
python src/cesar.py
```

### Pruebas realizadas

- Mensaje `"HOLA UNAL"` con `k=3`.
- Se obtiene `"KROD XQDO"`.
- Se verifica que el descifrado recupera `"HOLA UNAL"`.
- Se prueba la fuerza bruta sobre `"KROD XQDO"`.
- Se conservan espacios, números y signos.

### Limitaciones

- No se maneja la letra `ñ`.
- No se manejan caracteres acentuados.
- Es vulnerable a ataques por frecuencia.
- La fuerza bruta es sencilla porque existen solamente 26 claves posibles.

---

## 2. RSA de juguete

### Problema que resuelve

El programa genera una clave pública y una clave privada y permite cifrar y descifrar números pequeños utilizando RSA.

### Idea matemática

Dados dos números primos `p` y `q`, se calcula:

\[
n=pq
\]

Luego:

\[
\phi(n)=(p-1)(q-1)
\]

Se escoge un número `e` que sea coprimo con `φ(n)` y se calcula su inverso modular `d`.

El cifrado se realiza mediante:

\[
C=M^e\bmod n
\]

El descifrado se realiza mediante:

\[
M=C^d\bmod n
\]

### Ejecución

```text
python src/rsa.py
```

### Prueba principal

Se utiliza:

```text
p = 61
q = 53
e = 17
M = 65
```

Se obtiene:

```text
n = 3233
φ(n) = 3120
d = 2753
C = 2790
```

Al descifrar se recupera:

```text
M = 65
```

También se realiza una prueba adicional con:

```text
p = 7
q = 11
e = 13
M = 20
```

### Limitaciones

- Trabaja con números pequeños.
- No es un sistema seguro para aplicaciones reales.
- El mensaje debe ser menor que `n`.

---

## 3. MPC – Promedio secreto

### Problema que resuelve

Calcula la suma y el promedio de un conjunto de notas utilizando un esquema de reparto secreto entre tres servidores.

Ningún servidor recibe directamente la nota original.

### Idea matemática

Una nota `x` se divide en tres partes aleatorias:

\[
x\equiv s_1+s_2+s_3\pmod M
\]

Cada servidor recibe una parte.

Posteriormente, las partes pueden sumarse para reconstruir la suma total:

\[
\text{suma}
=
\sum_i s_{1,i}
+
\sum_i s_{2,i}
+
\sum_i s_{3,i}
\pmod M
\]

El promedio se obtiene mediante:

\[
\text{promedio}
=
\frac{\text{suma}}{\text{cantidad de notas}}
\]

### Ejecución

```text
python src/mpc.py
```

### Pruebas realizadas

Caso 1:

```text
Notas: [40, 35, 50, 25]
Suma: 150
Promedio: 37.5
```

Caso 2:

```text
Notas: [10, 20, 30, 40, 50]
Suma: 150
Promedio: 30.0
```

También se verifica que los servidores solamente posean las partes secretas y no las notas originales.

### Limitaciones

- Es una simulación de MPC.
- Un sistema real necesitaría comunicación segura entre servidores.
- El promedio se representa mediante números de punto flotante.

---

## 4. Dijkstra – Ruta más corta

### Problema que resuelve

Encuentra la ruta de menor costo entre dos vértices de un grafo ponderado con pesos no negativos.

### Idea matemática

Dijkstra mantiene una distancia conocida para cada vértice.

En cada paso:

1. Selecciona el vértice con menor distancia conocida.
2. Revisa sus vecinos.
3. Intenta mejorar la distancia hacia ellos.
4. Repite el proceso.

La propiedad fundamental es que, cuando todos los pesos son no negativos, una vez que se selecciona definitivamente un vértice, su distancia mínima ya no puede mejorar.

### Ejecución

```text
python src/dijkstra.py
```

### Pruebas realizadas

Se utiliza un grafo de 8 vértices y 12 aristas.

Caso principal:

```text
Origen: Portal
Destino: Biblioteca
Distancia: 17
```

Ruta:

```text
Portal → Calle26 → Centro → Parque → Estadio → Biblioteca
```

También se prueba otro par de vértices.

### Limitaciones

- No funciona con pesos negativos.
- El grafo está definido directamente en el código.
- No se carga desde un archivo externo.

---

## 5. Cierre de estación – Impacto en la red

### Problema que resuelve

Mide cómo cambian las rutas más cortas de una red cuando se elimina un vértice.

### Idea matemática

Primero se calculan las distancias originales mediante Dijkstra.

Después:

1. Se elimina el vértice cerrado.
2. Se eliminan sus conexiones.
3. Se vuelven a calcular las rutas.
4. Se comparan las distancias originales con las nuevas.

Se determina si:

- La distancia aumentó.
- La distancia se mantuvo.
- El par quedó desconectado.

### Ejecución

```text
python src/impacto.py
```

### Pruebas realizadas

Se cierran los vértices:

```text
Centro
Estadio
```

Se evalúan varios pares origen-destino.

La salida muestra:

```text
Origen
Destino
Distancia antes
Distancia después
Diferencia
Estado
```

### Limitaciones

- La implementación se centra en el cierre de vértices.
- No se implementa directamente el cierre de una arista.
- Los resultados se muestran en consola.

---

# 6. Coloreo de grafos

## Problema que resuelve

El programa busca asignar colores a los vértices de un grafo de conflictos de forma que dos vértices conectados nunca tengan el mismo color.

En el problema, los vértices representan cursos y los colores pueden interpretarse como franjas horarias para realizar exámenes.

El código crea un grafo no dirigido a partir de los vértices y las aristas de conflicto. :contentReference[oaicite:2]{index=2}

## Idea matemática

El problema corresponde al **coloreo de grafos**.

Tenemos:

- Vértices → cursos.
- Aristas → conflictos.
- Colores → franjas horarias.

La condición fundamental es:

\[
(u,v)\in E
\Rightarrow
color(u)\neq color(v)
\]

El programa utiliza un algoritmo voraz.

Los vértices se procesan en orden descendente de grado y a cada vértice se le asigna el menor color positivo que no esté siendo utilizado por sus vecinos ya coloreados. :contentReference[oaicite:3]{index=3}

## Ejecución del programa

Desde la carpeta raíz:

```text
python src/punto06_coloreo.py
```

El programa muestra:

- Si la coloración es válida.
- Cuántas franjas fueron necesarias.
- Qué cursos quedan en cada franja.

## Ejecución del test

Desde la carpeta raíz del proyecto:

```text
python -m unittest tests.test_punto06 -v
```

La opción `-v` significa `verbose`, por lo que muestra información detallada de las pruebas.

## Pruebas realizadas

### Prueba 1 – Grafo de ejemplo

Se construye el grafo de ejemplo con 10 cursos.

Se verifica:

```text
Número de vértices = 10
Coloración válida = True
```

El test correspondiente comprueba exactamente estas dos condiciones. :contentReference[oaicite:4]{index=4}

### Prueba 2 – Triángulo

Se construye:

```text
A ----- B
 \     /
  \   /
    C
```

Los tres vértices están conectados entre sí.

Por lo tanto, cada vértice necesita un color diferente.

Resultado esperado:

\[
3\text{ colores}
\]

### Prueba 3 – Grafo sin aristas

Se construye:

```text
A    B    C
```

Como no existen conflictos, todos pueden utilizar el mismo color.

Resultado esperado:

\[
1\text{ color}
\]

### Prueba 4 – Coloración inválida

Se crea:

```text
A ----- B
```

y se asigna:

```text
A → 1
B → 1
```

Como ambos están conectados y tienen el mismo color, la coloración es inválida.

El test verifica que:

```text
coloracion_valida(...) == False
```

Las cuatro pruebas están definidas en `tests/test_punto06.py`. :contentReference[oaicite:5]{index=5}

## Resultado esperado

```text
Ran 4 tests

OK
```

## Limitaciones

El algoritmo utilizado es voraz.

Esto significa que encuentra una coloración válida, pero no necesariamente garantiza utilizar el número mínimo posible de colores para cualquier grafo.

---

# 7. Tablas de verdad

## Problema que resuelve

El programa genera tablas de verdad para expresiones booleanas utilizando cuatro variables:

\[
A,B,C,D
\]

También permite evaluar las expresiones para valores específicos. :contentReference[oaicite:6]{index=6}

## Idea matemática

Cada variable puede tener dos valores:

\[
0 \quad\text{o}\quad 1
\]

Como tenemos cuatro variables, existen:

\[
2^4=16
\]

combinaciones posibles.

Por eso cada tabla de verdad tiene exactamente 16 filas.

El programa implementa tres expresiones.

### Expresión 1

\[
(A\ AND\ B)\ OR\ (\neg C)
\]

### Expresión 2

\[
(A\ XOR\ B)\ AND\ C
\]

### Expresión 3

\[
(A\ OR\ B)\ AND\ ((\neg A)\ OR\ C)
\]

Estas expresiones están implementadas directamente en el código. :contentReference[oaicite:7]{index=7}

## Ejecución del programa

```text
python src/punto07_tablas_verdad.py
```

## Ejecución del test

```text
python -m unittest tests.test_punto07 -v
```

## Pruebas realizadas

### Prueba 1 – 16 filas

Se verifica:

\[
2^4=16
\]

por lo que:

```text
len(generar_tabla(expresion_1)) == 16
```

### Prueba 2 – Primera expresión

Se utilizan:

```text
A = 0
B = 0
C = 0
D = 0
```

Para:

\[
(A\land B)\lor(\neg C)
\]

se obtiene:

\[
(0\land0)\lor(\neg0)
\]

\[
0\lor1=1
\]

Resultado esperado:

```text
True
```

### Prueba 3 – Segunda expresión

Se utilizan:

```text
A = 1
B = 0
C = 1
D = 0
```

Entonces:

\[
(1\ XOR\ 0)\land1
\]

\[
1\land1=1
\]

Resultado:

```text
True
```

### Prueba 4 – Tercera expresión

Se utilizan:

```text
A = 1
B = 0
C = 0
D = 1
```

Entonces:

\[
(1\lor0)\land((\neg1)\lor0)
\]

\[
1\land(0\lor0)
\]

\[
1\land0=0
\]

Resultado:

```text
False
```

### Prueba 5 – Variables faltantes

Se intenta evaluar una expresión proporcionando solamente:

```text
A = True
```

Como faltan `B`, `C` y `D`, el programa debe producir:

```text
ValueError
```

Estas pruebas están incluidas en `tests/test_punto07.py`. :contentReference[oaicite:8]{index=8}

## Resultado esperado

```text
Ran 5 tests

OK
```

## Limitaciones

- Se trabaja con cuatro variables.
- Las expresiones están definidas directamente en el código.
- No se implementa un parser para introducir expresiones arbitrarias.

---

# 8. Simplificación booleana

## Problema que resuelve

El programa simplifica funciones booleanas expresadas mediante minterminos.

La implementación utiliza una versión pequeña del algoritmo **Quine-McCluskey** y produce una suma de productos. :contentReference[oaicite:9]{index=9}

## Idea matemática

Los minterminos representan las combinaciones de variables para las cuales una función booleana vale `1`.

El algoritmo realiza aproximadamente los siguientes pasos:

1. Convierte los minterminos a representación binaria.
2. Compara términos.
3. Combina términos que difieren en una sola posición.
4. Obtiene implicantes primos.
5. Busca una cobertura de los minterminos.
6. Construye la expresión booleana simplificada.

Por ejemplo:

\[
F(A,B,C)=\Sigma m(1,3,5,7)
\]

Los minterminos son:

```text
1 = 001
3 = 011
5 = 101
7 = 111
```

Todos tienen:

```text
C = 1
```

por lo tanto:

\[
F=C
\]

El test del caso sugerido verifica precisamente que la expresión obtenida sea:

```text
(C)
```

y que sea equivalente a la función original. :contentReference[oaicite:10]{index=10}

## Ejecución del programa

```text
python src/punto08_simplificacion.py
```

## Ejecución del test

```text
python -m unittest tests.test_punto08 -v
```

## Pruebas realizadas

### Prueba 1 – Caso sugerido

Se utilizan:

```text
minterminos = [1, 3, 5, 7]
```

El resultado esperado es:

```text
(C)
```

Además se comprueba la equivalencia entre la función original y la simplificada.

### Prueba 2 – Función constante cero

Se utilizan:

```text
[]
```

Al no existir minterminos, la función siempre vale `0`.

Resultado:

```text
0
```

### Prueba 3 – Función constante uno

Para tres variables existen:

\[
2^3=8
\]

minterminos:

```text
[0, 1, 2, 3, 4, 5, 6, 7]
```

Si todos aparecen, la función siempre vale `1`.

Resultado:

```text
1
```

### Prueba 4 – Función de cuatro variables

Se utiliza:

```text
[0, 2, 5, 7, 8, 10, 13, 15]
```

Se verifica que la expresión simplificada sea equivalente a la función original.

### Prueba 5 – Mintermino fuera de rango

Para tres variables, los minterminos válidos están entre:

\[
0\leq m\leq7
\]

Por tanto:

```text
8
```

está fuera del rango.

Se verifica que:

```text
simplificar(3, [8])
```

produzca:

```text
ValueError
```

Las cinco pruebas aparecen en `tests/test_punto08.py`. :contentReference[oaicite:11]{index=11}

## Resultado esperado

```text
Ran 5 tests

OK
```

## Limitaciones

- Solo se admiten funciones de 3 o 4 variables.
- No se implementan términos don't-care.
- Está diseñado para problemas pequeños.

---

# 9. Entropía de Shannon

## Problema que resuelve

El programa calcula:

- Frecuencias de los símbolos.
- Probabilidades de los símbolos.
- Entropía de Shannon.
- Comparación de entropía entre dos textos.

La implementación utiliza `Counter` para las frecuencias y `log2` para calcular la entropía. :contentReference[oaicite:12]{index=12}

## Idea matemática

La frecuencia indica cuántas veces aparece cada símbolo.

La probabilidad empírica de un símbolo es:

\[
P(x)=\frac{\text{frecuencia de }x}{\text{número total de símbolos}}
\]

La entropía de Shannon se calcula mediante:

\[
H(X)=-\sum_x P(x)\log_2(P(x))
\]

La unidad utilizada es:

\[
\text{bits/símbolo}
\]

Una distribución con mayor variedad o incertidumbre tiende a tener mayor entropía.

## Ejemplo

Para:

```text
ABAB
```

tenemos:

\[
P(A)=\frac24=0.5
\]

\[
P(B)=\frac24=0.5
\]

Entonces:

\[
H(X)
=
-(0.5\log_2(0.5)+0.5\log_2(0.5))
\]

Como:

\[
\log_2(0.5)=-1
\]

obtenemos:

\[
H(X)=1
\]

bit/símbolo.

## Ejecución del programa

```text
python src/punto09_shannon.py
```

El programa analiza un mensaje repetitivo y otro más variado y posteriormente compara sus entropías. :contentReference[oaicite:13]{index=13}

## Ejecución del test

```text
python -m unittest tests.test_punto09 -v
```

## Pruebas realizadas

### Prueba 1 – Texto repetitivo

Para:

```text
AAAAAA
```

solo existe un símbolo.

Por lo tanto:

\[
P(A)=1
\]

y:

\[
H(X)=-(1\log_2(1))=0
\]

Resultado:

```text
0
```

### Prueba 2 – Dos símbolos equiprobables

Para:

```text
ABAB
```

tenemos:

\[
P(A)=P(B)=0.5
\]

Resultado:

\[
H=1
\]

bit/símbolo.

### Prueba 3 – Cuatro símbolos equiprobables

Para:

```text
ABCD
```

cada símbolo aparece una vez:

\[
P(A)=P(B)=P(C)=P(D)=\frac14
\]

Entonces:

\[
H=2
\]

bits/símbolo.

### Prueba 4 – Texto vacío

Para:

```text
""
```

se espera:

```text
frecuencias("") = {}
probabilidades("") = {}
entropia_shannon("") = 0.0
```

### Prueba 5 – Frecuencias

Para:

```text
AAB
```

se espera:

```text
A = 2
B = 1
```

es decir:

```text
{"A": 2, "B": 1}
```

Las pruebas están implementadas en `tests/test_punto09.py`. :contentReference[oaicite:14]{index=14}

## Resultado esperado

```text
Ran 5 tests

OK
```

## Limitaciones

- La entropía se calcula a partir de las frecuencias observadas en el texto.
- No se implementan modelos probabilísticos más complejos.
- Cada carácter se considera un símbolo.

---

# 10. Simulador elemental de un qubit

## Problema que resuelve

El programa implementa un simulador elemental de un qubit mediante vectores complejos y matrices de compuertas cuánticas.

Un estado se representa como:

\[
|\psi\rangle=
\begin{pmatrix}
\alpha\\
\beta
\end{pmatrix}
\]

y debe cumplir:

\[
|\alpha|^2+|\beta|^2=1
\]

El programa permite aplicar compuertas cuánticas, calcular probabilidades de medición y simular múltiples mediciones.

## Compuertas implementadas

Se utilizan las compuertas:

```text
X
Z
H
```

La aplicación de una compuerta se realiza mediante:

\[
|\psi'\rangle=U|\psi\rangle
\]

## Probabilidades de medición

Si:

\[
|\psi\rangle=
\begin{pmatrix}
\alpha\\
\beta
\end{pmatrix}
\]

entonces:

\[
P(0)=|\alpha|^2
\]

y:

\[
P(1)=|\beta|^2
\]

## Estado |0>

El estado:

\[
|0\rangle=
\begin{pmatrix}
1\\
0
\end{pmatrix}
\]

tiene:

\[
P(0)=1
\]

\[
P(1)=0
\]

## Estado |1>

El estado:

\[
|1\rangle=
\begin{pmatrix}
0\\
1
\end{pmatrix}
\]

tiene:

\[
P(0)=0
\]

\[
P(1)=1
\]

## Compuerta X

La compuerta X intercambia los estados:

\[
X|0\rangle=|1\rangle
\]

\[
X|1\rangle=|0\rangle
\]

## Compuerta Z

La compuerta Z mantiene `|0>` y cambia la fase de `|1>`:

\[
Z|0\rangle=|0\rangle
\]

\[
Z|1\rangle=-|1\rangle
\]

## Compuerta Hadamard

La compuerta H aplicada sobre `|0>` produce:

\[
H|0\rangle=
\frac{1}{\sqrt2}|0\rangle+
\frac{1}{\sqrt2}|1\rangle
\]

Por lo tanto:

\[
P(0)=\frac12
\]

\[
P(1)=\frac12
\]

Esto genera una superposición.

## Ejecución del programa

El archivo se encuentra en:

```text
src/punto10_qubit.py
```

Desde la carpeta raíz:

```text
python src/punto10_qubit.py
```

## Ejecución del test

Desde la carpeta raíz:

```text
python -m unittest tests.test_punto10 -v
```

Es importante ejecutar el test desde la raíz del proyecto porque el módulo `punto10_qubit.py` se encuentra dentro de `src`.

## Pruebas realizadas

### Prueba 1 – Estados normalizados

Se comprueba que:

```text
|0> = (1, 0)
|1> = (0, 1)
```

estén normalizados.

También se comprueba que:

```text
(1, 1)
```

no esté normalizado.

### Prueba 2 – Compuerta X sobre |0>

Se verifica:

\[
X|0\rangle=|1\rangle
\]

Por tanto:

```text
(1, 0) → (0, 1)
```

### Prueba 3 – Compuerta X sobre |1>

Se verifica:

\[
X|1\rangle=|0\rangle
\]

Por tanto:

```text
(0, 1) → (1, 0)
```

### Prueba 4 – Compuerta Z

Se comprueba:

\[
Z|0\rangle=|0\rangle
\]

y:

\[
Z|1\rangle=-|1\rangle
\]

### Prueba 5 – Compuerta H

Se verifica:

\[
H|0\rangle=
\frac1{\sqrt2}
\begin{pmatrix}
1\\
1
\end{pmatrix}
\]

Por lo tanto:

\[
P(0)=0.5
\]

\[
P(1)=0.5
\]

### Prueba 6 – H aplicada dos veces

Se verifica:

\[
H(H|0\rangle)=|0\rangle
\]

Esto comprueba que aplicar dos veces la compuerta Hadamard recupera el estado original.

### Prueba 7 – Probabilidades de |0>

Se espera:

```text
P(0) = 1
P(1) = 0
```

### Prueba 8 – Probabilidades de |1>

Se espera:

```text
P(0) = 0
P(1) = 1
```

### Prueba 9 – Superposición

Para:

\[
|\psi\rangle=
\begin{pmatrix}
1/\sqrt2\\
1/\sqrt2
\end{pmatrix}
\]

se espera:

```text
P(0) = 0.5
P(1) = 0.5
```

### Prueba 10 – Simulación de mediciones

Se realizan 1000 mediciones.

Se comprueba que:

\[
\text{cantidad de 0}+\text{cantidad de 1}=1000
\]

No se espera necesariamente obtener exactamente 500 resultados de cada uno porque la medición es aleatoria.

### Prueba 11 – Medición del estado |0>

Se realizan 100 mediciones.

Todas deben producir:

```text
0
```

porque:

\[
P(0)=1
\]

### Prueba 12 – Medición individual

Se verifica que una medición del estado `|0>` produzca `0`.

### Prueba 13 – Estado no normalizado

Se intenta utilizar:

```text
(1, 1)
```

como estado.

El programa debe generar:

```text
ValueError
```

### Prueba 14 – Número de mediciones inválido

Se verifica que utilizar:

```text
repeticiones = 0
```

produzca un error.

## Resultado esperado

Al ejecutar:

```text
python -m unittest tests.test_punto10 -v
```

todos los tests deben terminar correctamente:

```text
Ran ... tests

OK
```

## Limitaciones

- Es un simulador elemental de un solo qubit.
- Solo implementa las compuertas `X`, `Z` y `H`.
- No implementa múltiples qubits.
- No implementa entrelazamiento.
- Las mediciones se simulan utilizando números aleatorios.

---

# Ejecución de los programas del Taller

Desde la carpeta raíz del proyecto:

```text
python src/cesar.py
python src/rsa.py
python src/mpc.py
python src/dijkstra.py
python src/impacto.py
python src/punto06_coloreo.py
python src/punto07_tablas_verdad.py
python src/punto08_simplificacion.py
python src/punto09_shannon.py
python src/punto10_qubit.py
```

---

# Ejecución de los tests

## Punto 6

```text
python -m unittest tests.test_punto06 -v
```

## Punto 7

```text
python -m unittest tests.test_punto07 -v
```

## Punto 8

```text
python -m unittest tests.test_punto08 -v
```

## Punto 9

```text
python -m unittest tests.test_punto09 -v
```

## Punto 10

```text
python -m unittest tests.test_punto10 -v
```

---

# Ejecutar todos los tests juntos

Desde la carpeta raíz del proyecto:

```text
python -m unittest discover -s tests -v
```

Este comando busca automáticamente los archivos de prueba dentro de `tests`.

Los archivos deben tener nombres como:

```text
test_punto06.py
test_punto07.py
test_punto08.py
test_punto09.py
test_punto10.py
```

---

# Estructura recomendada del proyecto

La estructura del proyecto debe ser:

```text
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
```

---

# ¿Por qué se recomienda usar `python -m unittest`?

Cuando los archivos de implementación están dentro de `src` y los tests dentro de `tests`, no es recomendable ejecutar directamente:

```text
python tests/test_punto10.py
```

Es preferible ejecutar:

```text
python -m unittest tests.test_punto10 -v
```

desde la carpeta raíz:

```text
Taller-3.1/
```

Esto permite que Python interprete correctamente el proyecto y encuentre los módulos utilizados por los tests.

Por ejemplo:

```text
Taller-3.1/
├── src/
│   └── punto10_qubit.py
│
└── tests/
    └── test_punto10.py
```

Desde:

```text
Taller-3.1/
```

se ejecuta:

```text
python -m unittest tests.test_punto10 -v
```

---

# Archivos generados por Python

Cuando Python ejecuta los programas y tests puede crear carpetas:

```text
__pycache__/
```

con archivos:

```text
.pyc
```

Estos archivos son generados automáticamente por Python y no son parte del código fuente.

Para eliminarlos desde PowerShell:

```text
Get-ChildItem -Path . -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force
```

También se recomienda agregar al `.gitignore`:

```text
__pycache__/
*.py[cod]
```

Así Git no tendrá en cuenta esos archivos generados automáticamente.

---

# Resumen de comandos

## Ejecutar un programa

```text
python src/punto06_coloreo.py
```

## Ejecutar un test específico

```text
python -m unittest tests.test_punto06 -v
```

## Ejecutar todos los tests

```text
python -m unittest discover -s tests -v
```

## Eliminar `__pycache__`

```text
Get-ChildItem -Path . -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force
```

---

# Nota final

Los puntos 6 a 10 utilizan únicamente funcionalidades estándar de Python y no requieren instalar librerías externas.

Para comprobar el funcionamiento de cada punto se recomienda:

1. Abrir PowerShell.
2. Entrar a la carpeta raíz `Taller-3.1`.
3. Ejecutar el programa correspondiente.
4. Ejecutar posteriormente su test.
5. Comprobar que el resultado termine en `OK`.

Por ejemplo, para el punto 10:

```text
cd C:\Users\AFHSMA.DESKTOP-SAULGH3\Desktop\Taller-3.1
python src/punto10_qubit.py
python -m unittest tests.test_punto10 -v
```

Para verificar todos los puntos del 6 al 10:

```text
python -m unittest discover -s tests -v
```

Si todos los tests terminan correctamente con:

```text
OK
```

se considera que las pruebas automatizadas fueron superadas.

---

# Fin del documento