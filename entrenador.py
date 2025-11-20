"""
Sistema de entrenamiento para autómatas finitos deterministas
Permite definir autómatas a partir de ejemplos de cadenas aceptadas y rechazadas
"""

from typing import List, Set, Dict, Tuple
from automata import AutomataFinitoDeterminista
import json


class EntrenadorAutomata:
    """
    Clase para entrenar/definir autómatas a partir de ejemplos
    """
    
    def __init__(self):
        """Inicializa el entrenador"""
        self.automatas: Dict[str, AutomataFinitoDeterminista] = {}
        self.ejemplos_entrenamiento: Dict[str, Dict[str, List[str]]] = {}
    
    def crear_automata_manual(self, nombre: str, estados: Set[str], alfabeto: Set[str],
                              estado_inicial: str, estados_aceptacion: Set[str],
                              transiciones: List[Tuple[str, str, str]]):
        """
        Crea un autómata manualmente especificando todos sus componentes
        
        Args:
            nombre: Nombre del autómata
            estados: Conjunto de estados
            alfabeto: Conjunto de símbolos
            estado_inicial: Estado inicial
            estados_aceptacion: Estados de aceptación
            transiciones: Lista de tuplas (estado_origen, simbolo, estado_destino)
        """
        automata = AutomataFinitoDeterminista(
            nombre, estados, alfabeto, estado_inicial, estados_aceptacion
        )
        
        for origen, simbolo, destino in transiciones:
            automata.agregar_transicion(origen, simbolo, destino)
        
        self.automatas[nombre] = automata
        return automata
    
    def registrar_ejemplos(self, nombre_automata: str, 
                          cadenas_aceptadas: List[str],
                          cadenas_rechazadas: List[str]):
        """
        Registra ejemplos de entrenamiento para un autómata
        
        Args:
            nombre_automata: Nombre del autómata
            cadenas_aceptadas: Lista de cadenas que deben ser aceptadas
            cadenas_rechazadas: Lista de cadenas que deben ser rechazadas
        """
        if nombre_automata not in self.automatas:
            raise ValueError(f"El autómata '{nombre_automata}' no existe")
        
        if nombre_automata not in self.ejemplos_entrenamiento:
            self.ejemplos_entrenamiento[nombre_automata] = {
                'aceptadas': [],
                'rechazadas': []
            }
        
        self.ejemplos_entrenamiento[nombre_automata]['aceptadas'].extend(cadenas_aceptadas)
        self.ejemplos_entrenamiento[nombre_automata]['rechazadas'].extend(cadenas_rechazadas)
    
    def validar_automata(self, nombre_automata: str) -> Tuple[bool, List[str]]:
        """
        Valida que un autómata cumpla con los ejemplos de entrenamiento
        
        Args:
            nombre_automata: Nombre del autómata a validar
            
        Returns:
            Tupla (es_valido, lista_errores)
        """
        if nombre_automata not in self.automatas:
            return False, [f"El autómata '{nombre_automata}' no existe"]
        
        if nombre_automata not in self.ejemplos_entrenamiento:
            return True, []  # Sin ejemplos, se considera válido
        
        automata = self.automatas[nombre_automata]
        errores = []
        
        # Validar cadenas aceptadas
        for cadena in self.ejemplos_entrenamiento[nombre_automata]['aceptadas']:
            if not automata.acepta(cadena):
                errores.append(f"La cadena '{cadena}' debería ser aceptada pero fue rechazada")
        
        # Validar cadenas rechazadas
        for cadena in self.ejemplos_entrenamiento[nombre_automata]['rechazadas']:
            if automata.acepta(cadena):
                errores.append(f"La cadena '{cadena}' debería ser rechazada pero fue aceptada")
        
        return len(errores) == 0, errores
    
    def obtener_automata(self, nombre: str) -> AutomataFinitoDeterminista:
        """
        Obtiene un autómata por su nombre
        
        Args:
            nombre: Nombre del autómata
            
        Returns:
            El autómata solicitado
        """
        if nombre not in self.automatas:
            raise ValueError(f"El autómata '{nombre}' no existe")
        return self.automatas[nombre]
    
    def listar_automatas(self) -> List[str]:
        """
        Lista los nombres de todos los autómatas entrenados
        
        Returns:
            Lista de nombres de autómatas
        """
        return list(self.automatas.keys())
    
    def guardar_automatas(self, archivo: str):
        """
        Guarda los autómatas en un archivo JSON
        
        Args:
            archivo: Ruta del archivo donde guardar
        """
        datos = {
            'automatas': {},
            'ejemplos': self.ejemplos_entrenamiento
        }
        
        for nombre, automata in self.automatas.items():
            datos['automatas'][nombre] = {
                'estados': list(automata.estados),
                'alfabeto': list(automata.alfabeto),
                'estado_inicial': automata.estado_inicial,
                'estados_aceptacion': list(automata.estados_aceptacion),
                'transiciones': [
                    {
                        'origen': origen,
                        'simbolo': simbolo,
                        'destino': destino
                    }
                    for (origen, simbolo), destino in automata.transiciones.items()
                ]
            }
        
        with open(archivo, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    
    def cargar_automatas(self, archivo: str):
        """
        Carga autómatas desde un archivo JSON
        
        Args:
            archivo: Ruta del archivo a cargar
        """
        with open(archivo, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        
        # Cargar autómatas
        for nombre, info in datos['automatas'].items():
            automata = AutomataFinitoDeterminista(
                nombre,
                set(info['estados']),
                set(info['alfabeto']),
                info['estado_inicial'],
                set(info['estados_aceptacion'])
            )
            
            for trans in info['transiciones']:
                automata.agregar_transicion(
                    trans['origen'],
                    trans['simbolo'],
                    trans['destino']
                )
            
            self.automatas[nombre] = automata
        
        # Cargar ejemplos
        self.ejemplos_entrenamiento = datos.get('ejemplos', {})

