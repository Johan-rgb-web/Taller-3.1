# Documento de explicación – Taller 3
## Matemáticas Discretas I – Puntos 1 a 5

---

## 1. Cifrado César

**Problema que resuelve**  
El programa cifra y descifra mensajes usando el cifrado César, y también permite probar todos los desplazamientos posibles para romper un mensaje sin conocer la clave.

**Idea matemática**  
Cada letra se reemplaza por otra que está `k` posiciones más adelante en el alfabeto. Esto se modela como una suma modular:

\[
C = P + k \pmod{26}
\]

donde `P` es la posición de la letra original y `C` la de la letra cifrada. El descifrado es la resta:

\[
P = C - k \pmod{26}
\]

Como el alfabeto tiene solo 26 letras, probar todas las `k` posibles es un ataque de fuerza bruta trivial.

**Ejecución**  
`python3 src/cesar.py`

**Pruebas realizadas**  
- Mensaje "HOLA UNAL" con `k=3` → cifra "KROD XQDO" y descifra correctamente.  
- Fuerza bruta sobre "KROD XQDO" encuentra "HOLA UNAL" en `k=3`.  
- Se conservan espacios, números y signos.

**Limitaciones**  
- No maneja la letra `ñ` ni caracteres acentuados.  
- Es vulnerable a ataques por frecuencia, pero eso no se implementa.

---

## 2. RSA de juguete

**Problema que resuelve**  
Genera las claves pública y privada, cifra y descifra un número pequeño usando el algoritmo RSA.

**Idea matemática**  
RSA se basa en la factorización de números grandes. Dados dos primos `p` y `q`:

- `n = p · q`
- `φ(n) = (p−1)(q−1)`
- Se elige `e` coprimo con `φ(n)` y se calcula su inverso modular `d` con el algoritmo de Euclides extendido.
- Cifrado: `C = M^e mod n`
- Descifrado: `M = C^d mod n`

El inverso modular garantiza que `(M^e)^d ≡ M (mod n)` gracias al Teorema de Euler.

**Ejecución**  
`python3 src/rsa.py`

**Pruebas realizadas**  
- Caso obligatorio: `p=61, q=53, e=17, M=65` → `n=3233`, `φ=3120`, `d=2753`, `C=2790`, descifra `65`.  
- Prueba adicional con `p=7, q=11, e=13, M=20`.

**Limitaciones**  
- Solo funciona con números pequeños; no es seguro para uso real.  
- El mensaje debe ser menor que `n`.

---

## 3. MPC – Promedio secreto

**Problema que resuelve**  
Calcula la suma y el promedio de un conjunto de notas sin que ningún servidor (de tres) conozca las notas individuales.

**Idea matemática**  
Cada nota `x` se descompone en tres partes aleatorias `s1, s2, s3` tales que:

\[
x \equiv s_1 + s_2 + s_3 \pmod{M}
\]

donde `M` es un módulo grande (e.g., 1000003). Cada servidor recibe una parte de cada nota. Al final, se suman todas las partes de cada servidor y se reconstruye la suma total:

\[
\text{suma} = \sum_{i} s_{1,i} + \sum_{i} s_{2,i} + \sum_{i} s_{3,i} \pmod{M}
\]

Como la suma real es pequeña (máximo 50 * número_de_notas) y `M` es grande, la suma modular coincide con la suma entera.

**Ejecución**  
`python3 src/mpc.py`

**Pruebas realizadas**  
- Notas `[40, 35, 50, 25]` → suma `150`, promedio `37.5`.  
- Notas `[10, 20, 30, 40, 50]` → suma `150`, promedio `30.0`.  
- Se verifica que los servidores solo tienen partes, no las notas originales.

**Limitaciones**  
- Es una simulación; en un protocolo real se necesitaría comunicación segura entre servidores.  
- Los números se manejan en módulo, pero el promedio se calcula como flotante.

---

## 4. Dijkstra – Ruta más corta

**Problema que resuelve**  
Encuentra la ruta de menor distancia (costo) entre dos vértices en un grafo ponderado con pesos no negativos.

**Idea matemática**  
El algoritmo de Dijkstra es un método voraz que mantiene un conjunto de vértices con distancias mínimas conocidas. Usa una cola de prioridad para extraer siempre el vértice con menor distancia acumulada y relaja sus aristas. La optimalidad se basa en que, con pesos no negativos, una vez que un vértice es extraído, su distancia es definitiva.

**Ejecución**  
`python3 src/dijkstra.py`

**Pruebas realizadas**  
- Grafo de 8 vértices y 12 aristas (nombres de lugares).  
- Origen `Portal`, destino `Biblioteca` → distancia 17, ruta: `Portal → Calle26 → Centro → Parque → Estadio → Biblioteca`.  
- También se prueba otro par (`Calle26 → Parque`).

**Limitaciones**  
- No funciona con aristas de peso negativo.  
- El grafo debe estar completamente definido en el código; no se carga desde archivo externo (aunque es fácil de extender).

---

## 5. Cierre de estación – Impacto en la red

**Problema que resuelve**  
Mide cómo cambian las rutas más cortas entre varios pares origen-destino cuando se elimina un vértice (o arista) del grafo.

**Idea matemática**  
Se calculan las distancias antes del cierre con Dijkstra. Luego se elimina el vértice (y todas sus aristas incidentes) y se vuelven a calcular las distancias para los mismos pares. Se comparan y se reporta si la distancia aumentó, si se mantuvo o si el par quedó desconectado.

**Ejecución**  
`python3 src/impacto.py`

**Pruebas realizadas**  
- Se cierran los vértices `Centro` y `Estadio` en el mismo grafo de 8 vértices.  
- Se evalúan cinco pares origen-destino.  
- Se muestra una tabla con: origen, destino, distancia antes, distancia después, diferencia y estado.

**Limitaciones**  
- Solo elimina vértices, no aristas (aunque se puede modificar fácilmente).  
- La tabla se imprime en consola; no se genera un archivo de salida.

---

## Nota final

Todos los códigos son autocontenidos y se ejecutan sin dependencias externas. Cada archivo incluye casos de prueba dentro del bloque `if __name__ == "__main__"`, lo que facilita la verificación del correcto funcionamiento.

Para cualquier duda sobre la ejecución, revisar el archivo `README.md` que contiene las instrucciones paso a paso.