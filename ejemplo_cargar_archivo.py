"""
Ejemplo de cómo cargar un autómata desde un archivo con formato completo
"""

from entrenador import EntrenadorAutomata
from evaluador import EvaluadorCadenas
from cargador_automatas import CargadorAutomatas


def ejemplo_cargar_desde_archivo():
    """Ejemplo de carga de autómata desde archivo"""
    print("="*60)
    print("EJEMPLO: CARGAR AUTÓMATA DESDE ARCHIVO")
    print("="*60)
    
    # Crear entrenador y cargador
    entrenador = EntrenadorAutomata()
    cargador = CargadorAutomatas(entrenador)
    evaluador = EvaluadorCadenas(entrenador)
    
    # Cargar desde el archivo de ejemplo
    archivo = "ejemplo_formato_automata.json"
    
    try:
        print(f"\n1. Cargando autómata desde '{archivo}'...")
        automata = cargador.cargar_desde_json(archivo)
        
        print(f"\n2. Autómata cargado: {automata.nombre}")
        print(f"   Estados: {sorted(automata.estados)}")
        print(f"   Alfabeto: {sorted(automata.alfabeto)}")
        print(f"   Estado inicial: {automata.estado_inicial}")
        print(f"   Estados de aceptación: {sorted(automata.estados_aceptacion)}")
        
        # Validar con ejemplos
        print("\n3. Validando autómata con ejemplos de entrenamiento...")
        es_valido, errores = entrenador.validar_automata(automata.nombre)
        
        if es_valido:
            print("   ✓ El autómata es válido según los ejemplos")
        else:
            print(f"   ✗ Se encontraron {len(errores)} error(es):")
            for error in errores[:3]:
                print(f"     • {error}")
        
        # Probar algunas cadenas
        print("\n4. Probando algunas cadenas:")
        cadenas_prueba = ["ab", "aab", "bab", "abab", "ba", "aba"]
        
        for cadena in cadenas_prueba:
            acepta = automata.acepta(cadena)
            estado = "✓ Acepta" if acepta else "✗ Rechaza"
            print(f"   '{cadena}': {estado}")
        
        # Generar reporte
        print("\n5. Reporte completo para la cadena 'abab':")
        reporte = evaluador.generar_reporte("abab")
        print(reporte)
        
    except FileNotFoundError:
        print(f"❌ El archivo '{archivo}' no existe")
        print("   Asegúrate de que el archivo 'ejemplo_formato_automata.json' esté en el directorio")
    except Exception as e:
        print(f"❌ Error al cargar: {e}")


def ejemplo_crear_archivo_automata():
    """Muestra cómo crear un archivo con el formato correcto"""
    print("\n" + "="*60)
    print("FORMATO DE ARCHIVO PARA AUTÓMATAS")
    print("="*60)
    
    formato_ejemplo = {
        "nombre": "MiAutomata",
        "regex": "(a|b)*ab",  # Opcional: expresión regular asociada
        "alfabeto": ["a", "b"],
        "estado_inicial": "q0",  # Opcional: se puede inferir
        "estados_aceptacion": ["q2"],
        "transiciones": [
            {"origen": "q0", "simbolo": "a", "destino": "q1"},
            {"origen": "q0", "simbolo": "b", "destino": "q0"},
            {"origen": "q1", "simbolo": "a", "destino": "q1"},
            {"origen": "q1", "simbolo": "b", "destino": "q2"},
            {"origen": "q2", "simbolo": "a", "destino": "q1"},
            {"origen": "q2", "simbolo": "b", "destino": "q0"}
        ],
        "ejemplos": {
            "": False,      # Cadena vacía debe ser rechazada
            "ab": True,     # Esta cadena debe ser aceptada
            "aab": True,    # Esta cadena debe ser aceptada
            "ba": False,    # Esta cadena debe ser rechazada
            "aba": False    # Esta cadena debe ser rechazada
        }
    }
    
    print("\nEl formato del archivo JSON debe ser:")
    print("""
{
  "nombre": "NombreDelAutomata",
  "regex": "expresión regular (opcional)",
  "alfabeto": ["símbolo1", "símbolo2", ...],
  "estado_inicial": "q0",  // Opcional, se puede inferir
  "estados_aceptacion": ["q1", "q2", ...],
  "transiciones": [
    {"origen": "q0", "simbolo": "a", "destino": "q1"},
    ...
  ],
  "ejemplos": {
    "cadena1": true,   // true = debe ser aceptada
    "cadena2": false,  // false = debe ser rechazada
    ...
  }
}
    """)
    
    print("\nCampos importantes:")
    print("  • nombre: Identificador único del autómata")
    print("  • regex: (Opcional) Expresión regular asociada")
    print("  • alfabeto: Lista de símbolos del alfabeto")
    print("  • estado_inicial: (Opcional) Se puede inferir de las transiciones")
    print("  • estados_aceptacion: Lista de estados finales")
    print("  • transiciones: Lista de transiciones (origen, símbolo, destino)")
    print("  • ejemplos: Diccionario con cadenas y su valor esperado (true/false)")


if __name__ == "__main__":
    ejemplo_crear_archivo_automata()
    ejemplo_cargar_desde_archivo()

