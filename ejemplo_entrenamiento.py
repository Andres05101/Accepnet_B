"""
Ejemplo completo de entrenamiento del modelo con división de datos
"""

from entrenamiento_modelo import EntrenadorModelo


def ejemplo_entrenamiento_basico():
    """Ejemplo básico de entrenamiento"""
    print("="*60)
    print("EJEMPLO: ENTRENAMIENTO BÁSICO DEL MODELO")
    print("="*60)
    
    archivo = "dataset3000.csv"
    
    try:
        # Crear entrenador del modelo
        print("\n1. Creando entrenador del modelo...")
        entrenador = EntrenadorModelo(archivo, semilla=42)
        
        # Entrenar con división estándar (80% train, 20% test)
        # Del 80% de train: 70% train real, 30% validación
        print("\n2. Iniciando proceso de entrenamiento...")
        entrenador.entrenar(
            porcentaje_test=0.2,        # 20% para test
            porcentaje_validacion=0.3    # 30% del conjunto de entrenamiento para validación
        )
        
        # Guardar modelo
        print("\n3. Guardando modelo entrenado...")
        entrenador.guardar_modelo("modelo_entrenado_ejemplo.json")
        
        # Guardar división
        print("\n4. Guardando división de datos...")
        entrenador.division.guardar_division("division_ejemplo.json")
        
        print("\n✓ Entrenamiento completado exitosamente")
        
    except FileNotFoundError:
        print(f"❌ El archivo '{archivo}' no existe")
    except Exception as e:
        print(f"❌ Error: {e}")


def ejemplo_entrenamiento_personalizado():
    """Ejemplo con división personalizada"""
    print("\n" + "="*60)
    print("EJEMPLO: ENTRENAMIENTO CON DIVISIÓN PERSONALIZADA")
    print("="*60)
    
    archivo = "dataset3000.csv"
    
    try:
        # División personalizada: 70% train, 15% validation, 15% test
        print("\nUsando división personalizada:")
        print("  - 70% entrenamiento")
        print("  - 15% validación")
        print("  - 15% test")
        
        entrenador = EntrenadorModelo(archivo, semilla=123)
        
        # Para lograr 70/15/15:
        # porcentaje_test = 0.15 (15% del total)
        # porcentaje_validacion = 0.15 / 0.85 ≈ 0.176 (15% del 85% restante)
        porcentaje_test = 0.15
        porcentaje_validacion = 0.15 / 0.85  # Aproximadamente 0.176
        
        entrenador.entrenar(
            porcentaje_test=porcentaje_test,
            porcentaje_validacion=porcentaje_validacion
        )
        
        # Mostrar estadísticas
        stats = entrenador.division.obtener_estadisticas()
        print("\nEstadísticas finales:")
        print(f"  Entrenamiento: {stats['entrenamiento']} ({stats['porcentaje_entrenamiento']:.1f}%)")
        print(f"  Validación: {stats['validacion']} ({stats['porcentaje_validacion']:.1f}%)")
        print(f"  Test: {stats['test']} ({stats['porcentaje_test']:.1f}%)")
        
    except FileNotFoundError:
        print(f"❌ El archivo '{archivo}' no existe")
    except Exception as e:
        print(f"❌ Error: {e}")


def ejemplo_evaluar_cadenas():
    """Ejemplo de evaluación de cadenas después del entrenamiento"""
    print("\n" + "="*60)
    print("EJEMPLO: EVALUAR CADENAS DESPUÉS DEL ENTRENAMIENTO")
    print("="*60)
    
    archivo = "dataset3000.csv"
    
    try:
        # Entrenar modelo (solo cargar algunos para el ejemplo)
        print("\n1. Cargando modelo (limitado para ejemplo)...")
        entrenador = EntrenadorModelo(archivo, semilla=42)
        
        # Usar una división pequeña para el ejemplo
        entrenador.preparar_datos(porcentaje_test=0.2, porcentaje_validacion=0.3)
        
        # Cargar solo algunos autómatas para el ejemplo
        print("\n2. Cargando conjuntos (limitado a 10 autómatas por conjunto)...")
        # Modificar para cargar solo algunos
        entrenador.division.dividir_datos(porcentaje_test=0.2, porcentaje_validacion=0.3)
        
        # Cargar manualmente algunos
        from cargador_automatas import CargadorAutomatas
        cargador = CargadorAutomatas(entrenador.entrenador)
        
        # Cargar algunos del conjunto de test
        filas_test = entrenador.division.obtener_filas_test()[:5]
        for i, fila in enumerate(filas_test):
            idx = entrenador.division.indices_test[i] + 1
            cargador.cargar_desde_csv(archivo, indice_fila=idx, nombre=f"Test_{idx}")
        
        # Evaluar algunas cadenas
        print("\n3. Evaluando cadenas en el conjunto de test:")
        cadenas = ["C", "CC", "CG", "G", "GC"]
        
        for cadena in cadenas:
            resultado = entrenador.evaluar_cadena(cadena, conjunto='test')
            print(f"\n  Cadena: '{cadena}'")
            print(f"    Total autómatas: {resultado['total_automatas']}")
            print(f"    Aceptantes: {resultado['automatas_aceptantes']}")
            print(f"    Rechazantes: {resultado['automatas_rechazantes']}")
            if resultado['nombres_aceptantes']:
                print(f"    Autómatas que aceptan: {', '.join(resultado['nombres_aceptantes'][:3])}")
        
    except FileNotFoundError:
        print(f"❌ El archivo '{archivo}' no existe")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    ejemplo_entrenamiento_basico()
    ejemplo_entrenamiento_personalizado()
    ejemplo_evaluar_cadenas()
    
    print("\n" + "="*60)
    print("EJEMPLOS COMPLETADOS")
    print("="*60)

