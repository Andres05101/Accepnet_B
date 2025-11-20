"""
Módulo para dividir el dataset en conjuntos de entrenamiento, validación y test
"""

import csv
import json
import random
from typing import List, Dict, Tuple
from cargador_automatas import CargadorAutomatas
from entrenador import EntrenadorAutomata


class DivisionDatos:
    """
    Clase para dividir y gestionar conjuntos de datos para entrenamiento
    """
    
    def __init__(self, archivo_csv: str, semilla: int = None):
        """
        Inicializa la división de datos
        
        Args:
            archivo_csv: Ruta del archivo CSV con los datos
            semilla: Semilla para reproducibilidad (opcional)
        """
        self.archivo_csv = archivo_csv
        self.filas = []
        self.indices_entrenamiento = []
        self.indices_validacion = []
        self.indices_test = []
        
        if semilla is not None:
            random.seed(semilla)
        
        self._cargar_datos()
    
    def _cargar_datos(self):
        """Carga todas las filas del CSV"""
        with open(self.archivo_csv, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.filas = list(reader)
        
        print(f"✓ Cargadas {len(self.filas)} filas del dataset")
    
    def dividir_datos(self, 
                     porcentaje_test: float = 0.2,
                     porcentaje_validacion: float = 0.3):
        """
        Divide los datos en conjuntos de entrenamiento, validación y test
        
        División típica:
        - 80% entrenamiento (que se divide en 70% train, 30% validación)
        - 20% test
        
        O usando porcentajes del total:
        - (1 - porcentaje_test) * (1 - porcentaje_validacion) = entrenamiento
        - (1 - porcentaje_test) * porcentaje_validacion = validación
        - porcentaje_test = test
        
        Args:
            porcentaje_test: Porcentaje del total para test (default: 0.2 = 20%)
            porcentaje_validacion: Porcentaje del conjunto de entrenamiento para validación 
                                  (default: 0.3 = 30% del 80% = 24% del total)
        """
        total_filas = len(self.filas)
        
        # Mezclar índices
        indices = list(range(total_filas))
        random.shuffle(indices)
        
        # Calcular tamaños
        num_test = int(total_filas * porcentaje_test)
        num_entrenamiento = total_filas - num_test
        num_validacion = int(num_entrenamiento * porcentaje_validacion)
        num_train = num_entrenamiento - num_validacion
        
        # Dividir índices
        self.indices_test = indices[:num_test]
        self.indices_validacion = indices[num_test:num_test + num_validacion]
        self.indices_entrenamiento = indices[num_test + num_validacion:]
        
        print(f"\n{'='*60}")
        print("DIVISIÓN DE DATOS")
        print(f"{'='*60}")
        print(f"Total de filas: {total_filas}")
        print(f"\nConjunto de ENTRENAMIENTO: {num_train} filas ({num_train/total_filas*100:.1f}%)")
        print(f"Conjunto de VALIDACIÓN: {num_validacion} filas ({num_validacion/total_filas*100:.1f}%)")
        print(f"Conjunto de TEST: {num_test} filas ({num_test/total_filas*100:.1f}%)")
        print(f"{'='*60}\n")
    
    def obtener_filas_entrenamiento(self) -> List[Dict]:
        """Obtiene las filas del conjunto de entrenamiento"""
        return [self.filas[i] for i in self.indices_entrenamiento]
    
    def obtener_filas_validacion(self) -> List[Dict]:
        """Obtiene las filas del conjunto de validación"""
        return [self.filas[i] for i in self.indices_validacion]
    
    def obtener_filas_test(self) -> List[Dict]:
        """Obtiene las filas del conjunto de test"""
        return [self.filas[i] for i in self.indices_test]
    
    def cargar_automatas_entrenamiento(self, entrenador: EntrenadorAutomata) -> List:
        """
        Carga los autómatas del conjunto de entrenamiento
        
        Args:
            entrenador: Instancia del entrenador donde cargar los autómatas
            
        Returns:
            Lista de autómatas cargados
        """
        cargador = CargadorAutomatas(entrenador)
        automatas = []
        
        print(f"Cargando {len(self.indices_entrenamiento)} autómatas del conjunto de entrenamiento...")
        
        for idx, indice_original in enumerate(self.indices_entrenamiento, 1):
            try:
                # +1 porque CSV empieza en 1 (fila 0 es encabezado)
                indice_csv = indice_original + 1
                nombre = f"Train_{indice_csv}"
                
                automata = cargador.cargar_desde_csv(
                    self.archivo_csv, 
                    indice_fila=indice_csv,
                    nombre=nombre
                )
                automatas.append(automata)
            except Exception as e:
                print(f"⚠️  Error al cargar autómata {idx} (fila {indice_csv}): {e}")
                continue
        
        print(f"✓ Cargados {len(automatas)} autómatas de entrenamiento\n")
        return automatas
    
    def cargar_automatas_validacion(self, entrenador: EntrenadorAutomata) -> List:
        """
        Carga los autómatas del conjunto de validación
        
        Args:
            entrenador: Instancia del entrenador donde cargar los autómatas
            
        Returns:
            Lista de autómatas cargados
        """
        cargador = CargadorAutomatas(entrenador)
        automatas = []
        
        print(f"Cargando {len(self.indices_validacion)} autómatas del conjunto de validación...")
        
        for idx, indice_original in enumerate(self.indices_validacion, 1):
            try:
                indice_csv = indice_original + 1
                nombre = f"Val_{indice_csv}"
                
                automata = cargador.cargar_desde_csv(
                    self.archivo_csv,
                    indice_fila=indice_csv,
                    nombre=nombre
                )
                automatas.append(automata)
            except Exception as e:
                print(f"⚠️  Error al cargar autómata {idx} (fila {indice_csv}): {e}")
                continue
        
        print(f"✓ Cargados {len(automatas)} autómatas de validación\n")
        return automatas
    
    def cargar_automatas_test(self, entrenador: EntrenadorAutomata) -> List:
        """
        Carga los autómatas del conjunto de test
        
        Args:
            entrenador: Instancia del entrenador donde cargar los autómatas
            
        Returns:
            Lista de autómatas cargados
        """
        cargador = CargadorAutomatas(entrenador)
        automatas = []
        
        print(f"Cargando {len(self.indices_test)} autómatas del conjunto de test...")
        
        for idx, indice_original in enumerate(self.indices_test, 1):
            try:
                indice_csv = indice_original + 1
                nombre = f"Test_{indice_csv}"
                
                automata = cargador.cargar_desde_csv(
                    self.archivo_csv,
                    indice_fila=indice_csv,
                    nombre=nombre
                )
                automatas.append(automata)
            except Exception as e:
                print(f"⚠️  Error al cargar autómata {idx} (fila {indice_csv}): {e}")
                continue
        
        print(f"✓ Cargados {len(automatas)} autómatas de test\n")
        return automatas
    
    def obtener_estadisticas(self) -> Dict:
        """
        Obtiene estadísticas de la división
        
        Returns:
            Diccionario con estadísticas
        """
        return {
            'total': len(self.filas),
            'entrenamiento': len(self.indices_entrenamiento),
            'validacion': len(self.indices_validacion),
            'test': len(self.indices_test),
            'porcentaje_entrenamiento': len(self.indices_entrenamiento) / len(self.filas) * 100,
            'porcentaje_validacion': len(self.indices_validacion) / len(self.filas) * 100,
            'porcentaje_test': len(self.indices_test) / len(self.filas) * 100
        }
    
    def guardar_division(self, archivo: str):
        """
        Guarda la división en un archivo JSON para reproducibilidad
        
        Args:
            archivo: Ruta del archivo donde guardar
        """
        datos = {
            'archivo_csv': self.archivo_csv,
            'indices_entrenamiento': self.indices_entrenamiento,
            'indices_validacion': self.indices_validacion,
            'indices_test': self.indices_test
        }
        
        with open(archivo, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=2)
        
        print(f"✓ División guardada en '{archivo}'")
    
    def cargar_division(self, archivo: str):
        """
        Carga una división previamente guardada
        
        Args:
            archivo: Ruta del archivo a cargar
        """
        with open(archivo, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        
        self.indices_entrenamiento = datos['indices_entrenamiento']
        self.indices_validacion = datos['indices_validacion']
        self.indices_test = datos['indices_test']
        
        print(f"✓ División cargada desde '{archivo}'")
        stats = self.obtener_estadisticas()
        print(f"  Entrenamiento: {stats['entrenamiento']} ({stats['porcentaje_entrenamiento']:.1f}%)")
        print(f"  Validación: {stats['validacion']} ({stats['porcentaje_validacion']:.1f}%)")
        print(f"  Test: {stats['test']} ({stats['porcentaje_test']:.1f}%)")

