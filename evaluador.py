"""
Sistema de evaluación para verificar cadenas en múltiples autómatas
"""

from typing import List, Dict, Tuple
from automata import AutomataFinitoDeterminista
from entrenador import EntrenadorAutomata


class EvaluadorCadenas:
    """
    Clase para evaluar cadenas en múltiples autómatas
    """
    
    def __init__(self, entrenador: EntrenadorAutomata):
        """
        Inicializa el evaluador con un entrenador
        
        Args:
            entrenador: Instancia del entrenador que contiene los autómatas
        """
        self.entrenador = entrenador
    
    def evaluar_cadena(self, cadena: str) -> Dict[str, bool]:
        """
        Evalúa una cadena en todos los autómatas disponibles
        
        Args:
            cadena: Cadena a evaluar
            
        Returns:
            Diccionario con el nombre de cada autómata y si acepta la cadena
        """
        resultados = {}
        
        for nombre in self.entrenador.listar_automatas():
            automata = self.entrenador.obtener_automata(nombre)
            resultados[nombre] = automata.acepta(cadena)
        
        return resultados
    
    def obtener_automatas_aceptantes(self, cadena: str) -> List[str]:
        """
        Obtiene la lista de autómatas que aceptan una cadena
        
        Args:
            cadena: Cadena a evaluar
            
        Returns:
            Lista de nombres de autómatas que aceptan la cadena
        """
        resultados = self.evaluar_cadena(cadena)
        return [nombre for nombre, acepta in resultados.items() if acepta]
    
    def obtener_automatas_rechazantes(self, cadena: str) -> List[str]:
        """
        Obtiene la lista de autómatas que rechazan una cadena
        
        Args:
            cadena: Cadena a evaluar
            
        Returns:
            Lista de nombres de autómatas que rechazan la cadena
        """
        resultados = self.evaluar_cadena(cadena)
        return [nombre for nombre, acepta in resultados.items() if not acepta]
    
    def evaluar_con_detalles(self, cadena: str) -> Dict[str, Dict]:
        """
        Evalúa una cadena con información detallada de cada autómata
        
        Args:
            cadena: Cadena a evaluar
            
        Returns:
            Diccionario con información detallada de cada autómata
        """
        detalles = {}
        
        for nombre in self.entrenador.listar_automatas():
            automata = self.entrenador.obtener_automata(nombre)
            es_aceptada, estado_final = automata.procesar_cadena(cadena)
            
            detalles[nombre] = {
                'acepta': es_aceptada,
                'estado_final': estado_final,
                'cadena': cadena
            }
        
        return detalles
    
    def generar_reporte(self, cadena: str) -> str:
        """
        Genera un reporte legible de la evaluación de una cadena
        
        Args:
            cadena: Cadena a evaluar
            
        Returns:
            Reporte en formato de texto
        """
        detalles = self.evaluar_con_detalles(cadena)
        aceptantes = self.obtener_automatas_aceptantes(cadena)
        rechazantes = self.obtener_automatas_rechazantes(cadena)
        
        reporte = f"\n{'='*60}\n"
        reporte += f"EVALUACIÓN DE CADENA: '{cadena}'\n"
        reporte += f"{'='*60}\n\n"
        
        if aceptantes:
            reporte += f"✓ AUTÓMATAS QUE ACEPTAN LA CADENA ({len(aceptantes)}):\n"
            for nombre in aceptantes:
                estado_final = detalles[nombre]['estado_final']
                reporte += f"  • {nombre} (estado final: {estado_final})\n"
            reporte += "\n"
        else:
            reporte += "✗ Ningún autómata acepta esta cadena\n\n"
        
        if rechazantes:
            reporte += f"✗ AUTÓMATAS QUE RECHAZAN LA CADENA ({len(rechazantes)}):\n"
            for nombre in rechazantes:
                estado_final = detalles[nombre]['estado_final']
                reporte += f"  • {nombre} (estado final: {estado_final})\n"
            reporte += "\n"
        
        reporte += f"{'='*60}\n"
        
        return reporte

