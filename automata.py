"""
Módulo para representar Autómatas Finitos Deterministas (AFD)
"""

from typing import Dict, Set, Optional, Tuple
from collections import defaultdict


class AutomataFinitoDeterminista:
    """
    Representa un Autómata Finito Determinista (AFD)
    
    Un AFD se define por:
    - Estados: conjunto de estados
    - Alfabeto: conjunto de símbolos de entrada
    - Función de transición: δ: Q × Σ → Q
    - Estado inicial: q0
    - Estados de aceptación: F ⊆ Q
    """
    
    def __init__(self, nombre: str, estados: Set[str], alfabeto: Set[str], 
                 estado_inicial: str, estados_aceptacion: Set[str]):
        """
        Inicializa un AFD
        
        Args:
            nombre: Nombre identificador del autómata
            estados: Conjunto de estados
            alfabeto: Conjunto de símbolos del alfabeto
            estado_inicial: Estado inicial
            estados_aceptacion: Conjunto de estados de aceptación
        """
        self.nombre = nombre
        self.estados = estados
        self.alfabeto = alfabeto
        self.estado_inicial = estado_inicial
        self.estados_aceptacion = estados_aceptacion
        self.transiciones: Dict[Tuple[str, str], str] = {}
        
        # Validaciones
        if estado_inicial not in estados:
            raise ValueError(f"El estado inicial '{estado_inicial}' no está en el conjunto de estados")
        
        if not estados_aceptacion.issubset(estados):
            raise ValueError("Los estados de aceptación deben ser subconjunto de los estados")
    
    def agregar_transicion(self, estado_origen: str, simbolo: str, estado_destino: str):
        """
        Agrega una transición al autómata
        
        Args:
            estado_origen: Estado desde donde se realiza la transición
            simbolo: Símbolo que causa la transición
            estado_destino: Estado al que se transita
        """
        if estado_origen not in self.estados:
            raise ValueError(f"Estado origen '{estado_origen}' no existe")
        
        if estado_destino not in self.estados:
            raise ValueError(f"Estado destino '{estado_destino}' no existe")
        
        if simbolo not in self.alfabeto:
            raise ValueError(f"Símbolo '{simbolo}' no está en el alfabeto")
        
        clave = (estado_origen, simbolo)
        if clave in self.transiciones:
            raise ValueError(f"Ya existe una transición para ({estado_origen}, {simbolo})")
        
        self.transiciones[clave] = estado_destino
    
    def transicion(self, estado: str, simbolo: str) -> Optional[str]:
        """
        Obtiene el estado resultante de aplicar una transición
        
        Args:
            estado: Estado actual
            simbolo: Símbolo de entrada
            
        Returns:
            Estado destino o None si no existe la transición
        """
        return self.transiciones.get((estado, simbolo))
    
    def procesar_cadena(self, cadena: str) -> Tuple[bool, str]:
        """
        Procesa una cadena y determina si es aceptada
        
        Args:
            cadena: Cadena de entrada a procesar
            
        Returns:
            Tupla (es_aceptada, estado_final)
        """
        estado_actual = self.estado_inicial
        
        for simbolo in cadena:
            if simbolo not in self.alfabeto:
                return False, estado_actual
            
            estado_siguiente = self.transicion(estado_actual, simbolo)
            if estado_siguiente is None:
                return False, estado_actual
            
            estado_actual = estado_siguiente
        
        es_aceptada = estado_actual in self.estados_aceptacion
        return es_aceptada, estado_actual
    
    def acepta(self, cadena: str) -> bool:
        """
        Verifica si el autómata acepta una cadena
        
        Args:
            cadena: Cadena a verificar
            
        Returns:
            True si la cadena es aceptada, False en caso contrario
        """
        es_aceptada, _ = self.procesar_cadena(cadena)
        return es_aceptada
    
    def es_completo(self) -> bool:
        """
        Verifica si el autómata es completo (tiene transiciones para todos los pares (estado, símbolo))
        
        Returns:
            True si es completo, False en caso contrario
        """
        for estado in self.estados:
            for simbolo in self.alfabeto:
                if (estado, simbolo) not in self.transiciones:
                    return False
        return True
    
    def __str__(self) -> str:
        """Representación en cadena del autómata"""
        transiciones_str = "\n".join([
            f"  δ({origen}, {simbolo}) = {destino}"
            for (origen, simbolo), destino in sorted(self.transiciones.items())
        ])
        
        return f"""AFD: {self.nombre}
Estados: {sorted(self.estados)}
Alfabeto: {sorted(self.alfabeto)}
Estado inicial: {self.estado_inicial}
Estados de aceptación: {sorted(self.estados_aceptacion)}
Transiciones:
{transiciones_str}"""

