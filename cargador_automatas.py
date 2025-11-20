"""
Módulo para cargar autómatas desde archivos externos
Soporta diferentes formatos de archivos con datos de autómatas
"""

import json
import csv
from typing import Dict, List, Set, Tuple, Any
from entrenador import EntrenadorAutomata
from automata import AutomataFinitoDeterminista


class CargadorAutomatas:
    """
    Clase para cargar autómatas desde archivos externos
    """
    
    def __init__(self, entrenador: EntrenadorAutomata):
        """
        Inicializa el cargador con un entrenador
        
        Args:
            entrenador: Instancia del entrenador donde cargar los autómatas
        """
        self.entrenador = entrenador
    
    def cargar_desde_json(self, archivo: str):
        """
        Carga un autómata desde un archivo JSON con el formato:
        {
            "nombre": "nombre_automata",
            "regex": "expresión regular",
            "alfabeto": ["a", "b"],
            "estados_aceptacion": ["q1", "q2"],
            "transiciones": [
                {"origen": "q0", "simbolo": "a", "destino": "q1"},
                ...
            ],
            "ejemplos": {
                "cadena1": true,
                "cadena2": false,
                ...
            }
        }
        
        Args:
            archivo: Ruta del archivo JSON
        """
        with open(archivo, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        
        nombre = datos.get('nombre', 'Automata')
        alfabeto = set(datos.get('alfabeto', []))
        estados_aceptacion = set(datos.get('estados_aceptacion', []))
        transiciones_data = datos.get('transiciones', [])
        ejemplos = datos.get('ejemplos', {})
        regex = datos.get('regex', '')
        
        # Determinar todos los estados a partir de las transiciones
        estados = set()
        for trans in transiciones_data:
            estados.add(trans['origen'])
            estados.add(trans['destino'])
        
        # Si no hay estados de aceptación, usar todos los estados
        if not estados_aceptacion:
            estados_aceptacion = estados
        
        # Determinar estado inicial (primer estado que aparece o q0)
        estado_inicial = datos.get('estado_inicial')
        if not estado_inicial:
            # Buscar el estado que no aparece como destino (típicamente el inicial)
            estados_destino = {trans['destino'] for trans in transiciones_data}
            estados_origen = {trans['origen'] for trans in transiciones_data}
            estado_inicial = datos.get('estado_inicial', 
                                      next(iter(estados_origen - estados_destino), 
                                           next(iter(estados), 'q0')))
        
        # Crear el autómata
        transiciones = [
            (trans['origen'], trans['simbolo'], trans['destino'])
            for trans in transiciones_data
        ]
        
        automata = self.entrenador.crear_automata_manual(
            nombre=nombre,
            estados=estados,
            alfabeto=alfabeto,
            estado_inicial=estado_inicial,
            estados_aceptacion=estados_aceptacion,
            transiciones=transiciones
        )
        
        # Registrar ejemplos
        cadenas_aceptadas = [cadena for cadena, acepta in ejemplos.items() if acepta]
        cadenas_rechazadas = [cadena for cadena, acepta in ejemplos.items() if not acepta]
        
        if cadenas_aceptadas or cadenas_rechazadas:
            self.entrenador.registrar_ejemplos(
                nombre,
                cadenas_aceptadas,
                cadenas_rechazadas
            )
        
        print(f"✓ Autómata '{nombre}' cargado desde {archivo}")
        if regex:
            print(f"  Regex asociada: {regex}")
        
        return automata
    
    def cargar_desde_csv(self, archivo: str, indice_fila: int = 1, nombre: str = None):
        """
        Carga un autómata desde un archivo CSV con el formato dataset3000.csv:
        - Primera fila: encabezados (Regex, Alfabeto, Estados de aceptación, Estados, Transiciones, Clase)
        - Filas siguientes: datos de autómatas
        
        Args:
            archivo: Ruta del archivo CSV
            indice_fila: Índice de la fila a cargar (1 = primera fila de datos, por defecto)
            nombre: Nombre del autómata (si no se especifica, se usa la regex)
        """
        import csv
        import json
        import re
        
        with open(archivo, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            filas = list(reader)
        
        if indice_fila < 1 or indice_fila > len(filas):
            raise ValueError(f"Índice de fila {indice_fila} fuera de rango. Hay {len(filas)} filas disponibles.")
        
        fila = filas[indice_fila - 1]  # Convertir a índice 0-based
        
        # Extraer datos
        regex = fila.get('Regex', '')
        alfabeto_str = fila.get('Alfabeto', '')
        estados_aceptacion_str = fila.get('Estados de aceptación', '')
        estados_str = fila.get('Estados', '')
        transiciones_str = fila.get('Transiciones', '')
        clase_str = fila.get('Clase', '{}')
        
        # Parsear alfabeto
        alfabeto = set(s.strip() for s in alfabeto_str.split() if s.strip())
        
        # Parsear estados
        estados = set(s.strip() for s in estados_str.split() if s.strip())
        
        # Parsear estados de aceptación
        estados_aceptacion = set(s.strip() for s in estados_aceptacion_str.split() if s.strip())
        
        # Parsear transiciones (formato: "S3 --C--> S4 | S3 --G--> S1 | ...")
        transiciones = []
        if transiciones_str:
            # Dividir por el separador " | "
            partes_trans = transiciones_str.split(' | ')
            for parte in partes_trans:
                parte = parte.strip()
                # Buscar patrón: "origen --simbolo--> destino"
                match = re.match(r'(\S+)\s+--(\S+)-->\s+(\S+)', parte)
                if match:
                    origen, simbolo, destino = match.groups()
                    transiciones.append((origen.strip(), simbolo.strip(), destino.strip()))
        
        # Determinar estado inicial (primer estado que aparece o el que no es destino)
        estados_destino = {dest for _, _, dest in transiciones}
        estados_origen = {orig for orig, _, _ in transiciones}
        estado_inicial = next(iter(estados_origen - estados_destino), 
                              next(iter(estados), 'S0'))
        
        # Si no hay estados de aceptación, usar todos los estados
        if not estados_aceptacion:
            estados_aceptacion = estados
        
        # Parsear ejemplos de la columna "Clase" (formato JSON)
        ejemplos = {}
        try:
            # La columna Clase es un diccionario JSON
            ejemplos = json.loads(clase_str)
        except json.JSONDecodeError:
            print(f"⚠️  Advertencia: No se pudo parsear la columna 'Clase' como JSON")
        
        # Determinar nombre del autómata
        if not nombre:
            nombre = regex if regex else f"Automata_{indice_fila}"
        
        # Crear el autómata
        automata = self.entrenador.crear_automata_manual(
            nombre=nombre,
            estados=estados,
            alfabeto=alfabeto,
            estado_inicial=estado_inicial,
            estados_aceptacion=estados_aceptacion,
            transiciones=transiciones
        )
        
        # Registrar ejemplos
        cadenas_aceptadas = [cadena for cadena, acepta in ejemplos.items() if acepta]
        cadenas_rechazadas = [cadena for cadena, acepta in ejemplos.items() if not acepta]
        
        if cadenas_aceptadas or cadenas_rechazadas:
            self.entrenador.registrar_ejemplos(
                nombre,
                cadenas_aceptadas,
                cadenas_rechazadas
            )
        
        print(f"✓ Autómata '{nombre}' cargado desde fila {indice_fila} de {archivo}")
        if regex:
            print(f"  Regex: {regex}")
        print(f"  Estados: {len(estados)}, Alfabeto: {sorted(alfabeto)}")
        print(f"  Ejemplos: {len(cadenas_aceptadas)} aceptadas, {len(cadenas_rechazadas)} rechazadas")
        
        return automata
    
    def cargar_todos_desde_csv(self, archivo: str, limite: int = None):
        """
        Carga todos los autómatas del archivo CSV
        
        Args:
            archivo: Ruta del archivo CSV
            limite: Número máximo de autómatas a cargar (None = todos)
        
        Returns:
            Lista de autómatas cargados
        """
        import csv
        
        with open(archivo, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            filas = list(reader)
        
        total_filas = len(filas)
        if limite:
            total_filas = min(limite, total_filas)
        
        automatas = []
        for i in range(1, total_filas + 1):
            try:
                nombre = f"Automata_{i}"
                automata = self.cargar_desde_csv(archivo, indice_fila=i, nombre=nombre)
                automatas.append(automata)
            except Exception as e:
                print(f"❌ Error al cargar fila {i}: {e}")
                continue
        
        print(f"\n✓ Se cargaron {len(automatas)} autómatas desde {archivo}")
        return automatas
    
    def cargar_desde_dict(self, datos: Dict[str, Any]) -> AutomataFinitoDeterminista:
        """
        Carga un autómata desde un diccionario de Python
        
        Args:
            datos: Diccionario con los datos del autómata
            
        Returns:
            El autómata creado
        """
        nombre = datos.get('nombre', 'Automata')
        alfabeto = set(datos.get('alfabeto', []))
        estados_aceptacion = set(datos.get('estados_aceptacion', []))
        transiciones_data = datos.get('transiciones', [])
        ejemplos = datos.get('ejemplos', {})
        regex = datos.get('regex', '')
        estado_inicial = datos.get('estado_inicial')
        
        # Determinar todos los estados
        estados = set()
        for trans in transiciones_data:
            estados.add(trans['origen'])
            estados.add(trans['destino'])
        
        # Si no hay estado inicial especificado, determinarlo
        if not estado_inicial:
            estados_destino = {trans['destino'] for trans in transiciones_data}
            estados_origen = {trans['origen'] for trans in transiciones_data}
            estado_inicial = next(iter(estados_origen - estados_destino), 
                                 next(iter(estados), 'q0'))
        
        # Si no hay estados de aceptación, usar todos
        if not estados_aceptacion:
            estados_aceptacion = estados
        
        # Crear transiciones
        transiciones = [
            (trans['origen'], trans['simbolo'], trans['destino'])
            for trans in transiciones_data
        ]
        
        # Crear el autómata
        automata = self.entrenador.crear_automata_manual(
            nombre=nombre,
            estados=estados,
            alfabeto=alfabeto,
            estado_inicial=estado_inicial,
            estados_aceptacion=estados_aceptacion,
            transiciones=transiciones
        )
        
        # Registrar ejemplos
        cadenas_aceptadas = [cadena for cadena, acepta in ejemplos.items() if acepta]
        cadenas_rechazadas = [cadena for cadena, acepta in ejemplos.items() if not acepta]
        
        if cadenas_aceptadas or cadenas_rechazadas:
            self.entrenador.registrar_ejemplos(
                nombre,
                cadenas_aceptadas,
                cadenas_rechazadas
            )
        
        return automata
    
    def detectar_formato_y_cargar(self, archivo: str):
        """
        Detecta automáticamente el formato del archivo y lo carga
        
        Args:
            archivo: Ruta del archivo
        """
        if archivo.endswith('.json'):
            return self.cargar_desde_json(archivo)
        elif archivo.endswith('.csv'):
            return self.cargar_desde_csv(archivo)
        else:
            # Intentar como JSON primero
            try:
                return self.cargar_desde_json(archivo)
            except:
                raise ValueError(f"No se pudo determinar el formato del archivo: {archivo}")

