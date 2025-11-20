"""
Módulo para entrenar el modelo con división de datos en train/validation/test
"""

from typing import Dict, List, Tuple
from entrenador import EntrenadorAutomata
from evaluador import EvaluadorCadenas
from division_datos import DivisionDatos


class EntrenadorModelo:
    """
    Clase para entrenar el modelo completo con división de datos
    """
    
    def __init__(self, archivo_csv: str, semilla: int = 42):
        """
        Inicializa el entrenador del modelo
        
        Args:
            archivo_csv: Ruta del archivo CSV con los datos
            semilla: Semilla para reproducibilidad
        """
        self.archivo_csv = archivo_csv
        self.division = DivisionDatos(archivo_csv, semilla=semilla)
        self.entrenador = EntrenadorAutomata()
        self.evaluador = EvaluadorCadenas(self.entrenador)
        
        # Conjuntos de autómatas
        self.automatas_entrenamiento = []
        self.automatas_validacion = []
        self.automatas_test = []
        
        # Métricas
        self.metricas_entrenamiento = {}
        self.metricas_validacion = {}
        self.metricas_test = {}
    
    def preparar_datos(self, 
                     porcentaje_test: float = 0.2,
                     porcentaje_validacion: float = 0.3):
        """
        Prepara la división de datos
        
        Args:
            porcentaje_test: Porcentaje para test (default: 0.2 = 20%)
            porcentaje_validacion: Porcentaje del conjunto de entrenamiento para validación 
                                  (default: 0.3 = 30% del 80% = 24% del total)
        """
        self.division.dividir_datos(
            porcentaje_test=porcentaje_test,
            porcentaje_validacion=porcentaje_validacion
        )
    
    def cargar_conjuntos(self):
        """Carga los autómatas de todos los conjuntos"""
        print("\n" + "="*60)
        print("CARGANDO CONJUNTOS DE DATOS")
        print("="*60)
        
        self.automatas_entrenamiento = self.division.cargar_automatas_entrenamiento(self.entrenador)
        self.automatas_validacion = self.division.cargar_automatas_validacion(self.entrenador)
        self.automatas_test = self.division.cargar_automatas_test(self.entrenador)
        
        print(f"✓ Total de autómatas cargados: {len(self.entrenador.listar_automatas())}")
    
    def validar_automatas(self, conjunto: str = 'entrenamiento') -> Dict:
        """
        Valida los autómatas de un conjunto contra sus ejemplos
        
        Args:
            conjunto: 'entrenamiento', 'validacion' o 'test'
            
        Returns:
            Diccionario con métricas de validación
        """
        if conjunto == 'entrenamiento':
            automatas = self.automatas_entrenamiento
        elif conjunto == 'validacion':
            automatas = self.automatas_validacion
        elif conjunto == 'test':
            automatas = self.automatas_test
        else:
            raise ValueError(f"Conjunto '{conjunto}' no válido")
        
        total_automatas = len(automatas)
        automatas_validos = 0
        total_errores = 0
        errores_por_automata = []
        
        print(f"\nValidando {total_automatas} autómatas del conjunto de {conjunto}...")
        
        for automata in automatas:
            es_valido, errores = self.entrenador.validar_automata(automata.nombre)
            if es_valido:
                automatas_validos += 1
            else:
                total_errores += len(errores)
                errores_por_automata.append({
                    'nombre': automata.nombre,
                    'errores': len(errores)
                })
        
        precision = (automatas_validos / total_automatas * 100) if total_automatas > 0 else 0
        
        metricas = {
            'total_automatas': total_automatas,
            'automatas_validos': automatas_validos,
            'automatas_invalidos': total_automatas - automatas_validos,
            'precision': precision,
            'total_errores': total_errores,
            'errores_promedio': total_errores / total_automatas if total_automatas > 0 else 0,
            'errores_por_automata': errores_por_automata[:10]  # Primeros 10
        }
        
        if conjunto == 'entrenamiento':
            self.metricas_entrenamiento = metricas
        elif conjunto == 'validacion':
            self.metricas_validacion = metricas
        elif conjunto == 'test':
            self.metricas_test = metricas
        
        return metricas
    
    def entrenar(self, porcentaje_test: float = 0.2, porcentaje_validacion: float = 0.3):
        """
        Proceso completo de entrenamiento
        
        Args:
            porcentaje_test: Porcentaje para test (default: 0.2)
            porcentaje_validacion: Porcentaje del conjunto de entrenamiento para validación (default: 0.3)
        """
        print("\n" + "="*60)
        print("PROCESO DE ENTRENAMIENTO DEL MODELO")
        print("="*60)
        
        # 1. Preparar división de datos
        print("\n[PASO 1] Preparando división de datos...")
        self.preparar_datos(porcentaje_test, porcentaje_validacion)
        
        # 2. Cargar conjuntos
        print("\n[PASO 2] Cargando autómatas de los conjuntos...")
        self.cargar_conjuntos()
        
        # 3. Validar conjunto de entrenamiento
        print("\n[PASO 3] Validando conjunto de ENTRENAMIENTO...")
        metricas_train = self.validar_automatas('entrenamiento')
        self._mostrar_metricas(metricas_train, "ENTRENAMIENTO")
        
        # 4. Validar conjunto de validación
        print("\n[PASO 4] Validando conjunto de VALIDACIÓN...")
        metricas_val = self.validar_automatas('validacion')
        self._mostrar_metricas(metricas_val, "VALIDACIÓN")
        
        # 5. Validar conjunto de test
        print("\n[PASO 5] Validando conjunto de TEST...")
        metricas_test = self.validar_automatas('test')
        self._mostrar_metricas(metricas_test, "TEST")
        
        # 6. Resumen final
        print("\n" + "="*60)
        print("RESUMEN DEL ENTRENAMIENTO")
        print("="*60)
        print(f"Precisión en ENTRENAMIENTO: {metricas_train['precision']:.2f}%")
        print(f"Precisión en VALIDACIÓN: {metricas_val['precision']:.2f}%")
        print(f"Precisión en TEST: {metricas_test['precision']:.2f}%")
        print("="*60)
    
    def _mostrar_metricas(self, metricas: Dict, conjunto: str):
        """Muestra las métricas de un conjunto"""
        print(f"\n  Métricas de {conjunto}:")
        print(f"    Total de autómatas: {metricas['total_automatas']}")
        print(f"    Autómatas válidos: {metricas['automatas_validos']}")
        print(f"    Autómatas inválidos: {metricas['automatas_invalidos']}")
        print(f"    Precisión: {metricas['precision']:.2f}%")
        print(f"    Total de errores: {metricas['total_errores']}")
        print(f"    Errores promedio: {metricas['errores_promedio']:.2f}")
    
    def evaluar_cadena(self, cadena: str, conjunto: str = 'test') -> Dict:
        """
        Evalúa una cadena en los autómatas de un conjunto específico
        
        Args:
            cadena: Cadena a evaluar
            conjunto: 'entrenamiento', 'validacion' o 'test'
            
        Returns:
            Diccionario con resultados
        """
        if conjunto == 'entrenamiento':
            nombres = [a.nombre for a in self.automatas_entrenamiento]
        elif conjunto == 'validacion':
            nombres = [a.nombre for a in self.automatas_validacion]
        elif conjunto == 'test':
            nombres = [a.nombre for a in self.automatas_test]
        else:
            raise ValueError(f"Conjunto '{conjunto}' no válido")
        
        resultados = {}
        aceptantes = []
        
        for nombre in nombres:
            automata = self.entrenador.obtener_automata(nombre)
            acepta = automata.acepta(cadena)
            resultados[nombre] = acepta
            if acepta:
                aceptantes.append(nombre)
        
        return {
            'cadena': cadena,
            'conjunto': conjunto,
            'total_automatas': len(nombres),
            'automatas_aceptantes': len(aceptantes),
            'automatas_rechazantes': len(nombres) - len(aceptantes),
            'nombres_aceptantes': aceptantes,
            'resultados': resultados
        }
    
    def guardar_modelo(self, archivo: str):
        """
        Guarda el modelo entrenado (todos los autómatas)
        
        Args:
            archivo: Ruta del archivo donde guardar
        """
        self.entrenador.guardar_automatas(archivo)
        print(f"✓ Modelo guardado en '{archivo}'")

