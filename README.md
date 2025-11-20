# Sistema de Autómatas Finitos Deterministas (AFD)

Sistema completo para entrenar y evaluar autómatas finitos deterministas. Permite definir autómatas con ejemplos de cadenas aceptadas y rechazadas, y luego evaluar nuevas cadenas para determinar en qué autómatas son válidas.

## Características

- ✅ Definición de autómatas finitos deterministas (AFD)
- ✅ Sistema de entrenamiento con ejemplos de aceptación/rechazo
- ✅ Validación de autómatas contra ejemplos de entrenamiento
- ✅ Evaluación de cadenas en múltiples autómatas simultáneamente
- ✅ Persistencia de autómatas en archivos JSON
- ✅ **Carga de autómatas desde archivos CSV (formato dataset3000.csv)**
- ✅ **División de datos en conjuntos de entrenamiento, validación y test**
- ✅ **Entrenamiento completo del modelo con métricas de precisión**
- ✅ Interfaz de línea de comandos interactiva
- ✅ Autómatas de ejemplo predefinidos

## Estructura del Proyecto

```
.
├── automata.py              # Clase base para representar AFDs
├── entrenador.py            # Sistema de entrenamiento y gestión de autómatas
├── evaluador.py             # Sistema de evaluación de cadenas
├── ejemplos_automatas.py    # Autómatas de ejemplo predefinidos
├── main.py                  # Interfaz principal del programa
└── README.md               # Este archivo
```

## Requisitos

- Python 3.7 o superior
- No se requieren dependencias externas (solo biblioteca estándar)

## Instalación

1. Clona o descarga este repositorio
2. Asegúrate de tener Python 3.7+ instalado
3. No es necesario instalar dependencias adicionales

## Uso

### Ejecución del programa principal

```bash
python main.py
```

### Uso programático

```python
from entrenador import EntrenadorAutomata
from evaluador import EvaluadorCadenas

# Crear entrenador
entrenador = EntrenadorAutomata()

# Crear un autómata manualmente
automata = entrenador.crear_automata_manual(
    nombre="MiAutomata",
    estados={"q0", "q1"},
    alfabeto={"a", "b"},
    estado_inicial="q0",
    estados_aceptacion={"q1"},
    transiciones=[
        ("q0", "a", "q1"),
        ("q0", "b", "q0"),
        ("q1", "a", "q1"),
        ("q1", "b", "q1"),
    ]
)

# Registrar ejemplos de entrenamiento
entrenador.registrar_ejemplos(
    "MiAutomata",
    cadenas_aceptadas=["a", "aa", "ab", "aaa"],
    cadenas_rechazadas=["", "b", "bb", "ba"]
)

# Validar el autómata
es_valido, errores = entrenador.validar_automata("MiAutomata")

# Evaluar cadenas
evaluador = EvaluadorCadenas(entrenador)
resultados = evaluador.evaluar_cadena("aab")
automatas_aceptantes = evaluador.obtener_automatas_aceptantes("aab")
```

## Ejemplos de Autómatas Incluidos

El sistema incluye 5 autómatas de ejemplo predefinidos:

1. **Par_de_a**: Acepta cadenas con número par de 'a'
2. **Termina_en_ab**: Acepta cadenas que terminan en 'ab'
3. **Contiene_a**: Acepta cadenas que contienen al menos una 'a'
4. **Exactamente_dos_a**: Acepta cadenas con exactamente dos 'a'
5. **Empieza_con_ab**: Acepta cadenas que empiezan con 'ab'

## Funcionalidades del Menú

1. **Cargar autómatas de ejemplo**: Carga los 5 autómatas predefinidos
2. **Crear nuevo autómata**: Interfaz interactiva para crear un autómata desde cero
3. **Registrar ejemplos de entrenamiento**: Agrega ejemplos de cadenas aceptadas/rechazadas
4. **Validar autómata con ejemplos**: Verifica que el autómata cumpla con los ejemplos
5. **Evaluar cadena en todos los autómatas**: Evalúa una cadena y muestra en qué autómatas es válida
6. **Listar autómatas disponibles**: Muestra todos los autómatas cargados
7. **Ver detalles de un autómata**: Muestra la definición completa de un autómata
8. **Guardar autómatas en archivo**: Guarda todos los autómatas en un archivo JSON
9. **Cargar autómatas desde archivo**: Carga autómatas desde un archivo JSON
10. **Cargar autómata desde archivo con formato completo**: Carga desde JSON con regex y ejemplos
11. **Cargar autómata desde CSV**: Carga un autómata específico desde dataset3000.csv
12. **Cargar múltiples autómatas desde CSV**: Carga varios autómatas del dataset
13. **Entrenar modelo con división train/validation/test**: Proceso completo de entrenamiento

## Entrenamiento del Modelo con División de Datos

El sistema incluye un módulo completo para entrenar el modelo con división de datos en conjuntos de entrenamiento, validación y test.

### División Estándar

La división típica es:
- **80% para entrenamiento** (que se divide en):
  - 70% del total para entrenamiento real
  - 30% del conjunto de entrenamiento (24% del total) para validación
- **20% para test**

### Uso del Entrenador de Modelo

```python
from entrenamiento_modelo import EntrenadorModelo

# Crear entrenador
entrenador = EntrenadorModelo("dataset3000.csv", semilla=42)

# Entrenar con división estándar
entrenador.entrenar(
    porcentaje_test=0.2,        # 20% para test
    porcentaje_validacion=0.3   # 30% del conjunto de entrenamiento
)

# Guardar modelo
entrenador.guardar_modelo("modelo_entrenado.json")

# Guardar división para reproducibilidad
entrenador.division.guardar_division("division_datos.json")
```

### Métricas del Entrenamiento

El sistema calcula automáticamente:
- Precisión en el conjunto de entrenamiento
- Precisión en el conjunto de validación
- Precisión en el conjunto de test
- Número de autómatas válidos/inválidos por conjunto
- Errores promedio por autómata

## Ejemplo de Uso Completo

```python
# 1. Crear entrenador y evaluador
from entrenador import EntrenadorAutomata
from evaluador import EvaluadorCadenas
from ejemplos_automatas import crear_automatas_ejemplo

entrenador = EntrenadorAutomata()
evaluador = EvaluadorCadenas(entrenador)

# 2. Cargar autómatas de ejemplo
crear_automatas_ejemplo(entrenador)

# 3. Evaluar una cadena
cadena = "abab"
reporte = evaluador.generar_reporte(cadena)
print(reporte)

# 4. Ver qué autómatas aceptan la cadena
aceptantes = evaluador.obtener_automatas_aceptantes(cadena)
print(f"Autómatas que aceptan '{cadena}': {aceptantes}")

# 5. Guardar los autómatas
entrenador.guardar_automatas("mis_automatas.json")
```

## Carga desde Archivo CSV (dataset3000.csv)

El sistema puede cargar autómatas desde archivos CSV con el formato del dataset3000.csv:

```python
from entrenador import EntrenadorAutomata
from cargador_automatas import CargadorAutomatas

entrenador = EntrenadorAutomata()
cargador = CargadorAutomatas(entrenador)

# Cargar un autómata específico (fila 1)
automata = cargador.cargar_desde_csv("dataset3000.csv", indice_fila=1)

# Cargar múltiples autómatas (primeros 10)
automatas = cargador.cargar_todos_desde_csv("dataset3000.csv", limite=10)
```

El formato CSV esperado tiene las siguientes columnas:
- **Regex**: Expresión regular asociada
- **Alfabeto**: Símbolos separados por espacios
- **Estados de aceptación**: Estados separados por espacios
- **Estados**: Todos los estados separados por espacios
- **Transiciones**: Formato "S3 --C--> S4 | S3 --G--> S1 | ..."
- **Clase**: Diccionario JSON con cadenas y valores true/false

## Formato de Archivo JSON

Los autómatas se guardan en formato JSON con la siguiente estructura:

```json
{
  "automatas": {
    "NombreAutomata": {
      "estados": ["q0", "q1"],
      "alfabeto": ["a", "b"],
      "estado_inicial": "q0",
      "estados_aceptacion": ["q1"],
      "transiciones": [
        {"origen": "q0", "simbolo": "a", "destino": "q1"},
        {"origen": "q0", "simbolo": "b", "destino": "q0"}
      ]
    }
  },
  "ejemplos": {
    "NombreAutomata": {
      "aceptadas": ["a", "aa"],
      "rechazadas": ["b", "bb"]
    }
  }
}
```

## Conceptos Teóricos

### Autómata Finito Determinista (AFD)

Un AFD es una tupla (Q, Σ, δ, q₀, F) donde:
- **Q**: Conjunto finito de estados
- **Σ**: Alfabeto (conjunto finito de símbolos)
- **δ**: Función de transición (Q × Σ → Q)
- **q₀**: Estado inicial
- **F**: Conjunto de estados de aceptación

### Procesamiento de Cadenas

Una cadena es aceptada por un AFD si:
1. Se comienza en el estado inicial
2. Se procesa cada símbolo de la cadena aplicando la función de transición
3. Al terminar, se está en un estado de aceptación

## Contribuciones

Este proyecto es parte de un trabajo académico sobre lenguajes de programación y autómatas finitos deterministas.

## Licencia

Este proyecto es de uso educativo.

