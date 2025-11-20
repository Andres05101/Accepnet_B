"""
Ejemplo de cómo cargar autómatas desde el archivo dataset3000.csv
"""

from entrenador import EntrenadorAutomata
from evaluador import EvaluadorCadenas
from cargador_automatas import CargadorAutomatas


def ejemplo_cargar_un_automata():
    """Ejemplo de cargar un solo autómata desde CSV"""
    print("="*60)
    print("EJEMPLO: CARGAR UN AUTÓMATA DESDE CSV")
    print("="*60)
    
    entrenador = EntrenadorAutomata()
    cargador = CargadorAutomatas(entrenador)
    
    archivo = "dataset3000.csv"
    
    try:
        print(f"\n1. Cargando autómata de la fila 1 desde {archivo}...")
        automata = cargador.cargar_desde_csv(archivo, indice_fila=1)
        
        print(f"\n2. Información del autómata '{automata.nombre}':")
        print(f"   Estados: {sorted(automata.estados)}")
        print(f"   Alfabeto: {sorted(automata.alfabeto)}")
        print(f"   Estado inicial: {automata.estado_inicial}")
        print(f"   Estados de aceptación: {sorted(automata.estados_aceptacion)}")
        print(f"   Número de transiciones: {len(automata.transiciones)}")
        
        # Validar con ejemplos
        print("\n3. Validando autómata con ejemplos de entrenamiento...")
        es_valido, errores = entrenador.validar_automata(automata.nombre)
        
        if es_valido:
            print("   ✓ El autómata es válido según los ejemplos")
        else:
            print(f"   ⚠️  Se encontraron {len(errores)} error(es) de validación")
            for error in errores[:3]:
                print(f"     • {error}")
        
        # Probar algunas cadenas
        print("\n4. Probando algunas cadenas:")
        cadenas_prueba = ["C", "CC", "CG", "G", "GC", ""]
        for cadena in cadenas_prueba:
            acepta = automata.acepta(cadena)
            estado = "✓ Acepta" if acepta else "✗ Rechaza"
            print(f"   '{cadena}': {estado}")
        
    except FileNotFoundError:
        print(f"❌ El archivo '{archivo}' no existe")
        print("   Asegúrate de que el archivo esté en el directorio actual")
    except Exception as e:
        print(f"❌ Error: {e}")


def ejemplo_cargar_multiples():
    """Ejemplo de cargar múltiples autómatas desde CSV"""
    print("\n" + "="*60)
    print("EJEMPLO: CARGAR MÚLTIPLES AUTÓMATAS DESDE CSV")
    print("="*60)
    
    entrenador = EntrenadorAutomata()
    evaluador = EvaluadorCadenas(entrenador)
    cargador = CargadorAutomatas(entrenador)
    
    archivo = "dataset3000.csv"
    
    try:
        # Cargar los primeros 5 autómatas
        print(f"\n1. Cargando los primeros 5 autómatas desde {archivo}...")
        automatas = cargador.cargar_todos_desde_csv(archivo, limite=5)
        
        print(f"\n2. Autómatas cargados: {len(automatas)}")
        for i, automata in enumerate(automatas, 1):
            print(f"   {i}. {automata.nombre} ({len(automata.estados)} estados)")
        
        # Evaluar una cadena en todos los autómatas
        print("\n3. Evaluando la cadena 'C' en todos los autómatas:")
        resultados = evaluador.evaluar_cadena("C")
        for nombre, acepta in resultados.items():
            estado = "✓ Acepta" if acepta else "✗ Rechaza"
            print(f"   {nombre}: {estado}")
        
        # Ver qué autómatas aceptan la cadena
        print("\n4. Autómatas que aceptan 'C':")
        aceptantes = evaluador.obtener_automatas_aceptantes("C")
        if aceptantes:
            for nombre in aceptantes:
                print(f"   • {nombre}")
        else:
            print("   Ninguno")
        
    except FileNotFoundError:
        print(f"❌ El archivo '{archivo}' no existe")
    except Exception as e:
        print(f"❌ Error: {e}")


def ejemplo_entrenamiento_completo():
    """Ejemplo completo: cargar, entrenar y evaluar"""
    print("\n" + "="*60)
    print("EJEMPLO: ENTRENAMIENTO COMPLETO")
    print("="*60)
    
    entrenador = EntrenadorAutomata()
    evaluador = EvaluadorCadenas(entrenador)
    cargador = CargadorAutomatas(entrenador)
    
    archivo = "dataset3000.csv"
    
    try:
        # Cargar algunos autómatas
        print(f"\n1. Cargando 3 autómatas desde {archivo}...")
        automatas = cargador.cargar_todos_desde_csv(archivo, limite=3)
        
        print(f"\n2. Autómatas disponibles: {entrenador.listar_automatas()}")
        
        # Evaluar varias cadenas
        print("\n3. Evaluando múltiples cadenas:")
        cadenas = ["C", "CC", "CG", "G", "GC", "GG", ""]
        
        for cadena in cadenas:
            aceptantes = evaluador.obtener_automatas_aceptantes(cadena)
            print(f"   '{cadena}': aceptada por {len(aceptantes)} autómata(s)")
            if aceptantes:
                print(f"      {', '.join(aceptantes)}")
        
        # Generar reporte detallado
        print("\n4. Reporte detallado para 'CG':")
        reporte = evaluador.generar_reporte("CG")
        print(reporte)
        
    except FileNotFoundError:
        print(f"❌ El archivo '{archivo}' no existe")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    ejemplo_cargar_un_automata()
    ejemplo_cargar_multiples()
    ejemplo_entrenamiento_completo()
    
    print("\n" + "="*60)
    print("EJEMPLOS COMPLETADOS")
    print("="*60)

