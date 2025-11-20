"""
Ejemplo de uso del sistema de autómatas finitos deterministas
Este script demuestra cómo usar el sistema de forma programática
"""

from entrenador import EntrenadorAutomata
from evaluador import EvaluadorCadenas
from ejemplos_automatas import crear_automatas_ejemplo


def ejemplo_basico():
    """Ejemplo básico de uso del sistema"""
    print("="*60)
    print("EJEMPLO BÁSICO DE USO")
    print("="*60)
    
    # Crear entrenador y evaluador
    entrenador = EntrenadorAutomata()
    evaluador = EvaluadorCadenas(entrenador)
    
    # Cargar autómatas de ejemplo
    print("\n1. Cargando autómatas de ejemplo...")
    crear_automatas_ejemplo(entrenador)
    
    # Listar autómatas disponibles
    print("\n2. Autómatas disponibles:")
    for nombre in entrenador.listar_automatas():
        print(f"   - {nombre}")
    
    # Evaluar algunas cadenas
    print("\n3. Evaluando cadenas:")
    cadenas_evaluar = ["ab", "aab", "abab", "ba", "aa"]
    
    for cadena in cadenas_evaluar:
        print(f"\n   Cadena: '{cadena}'")
        aceptantes = evaluador.obtener_automatas_aceptantes(cadena)
        if aceptantes:
            print(f"   ✓ Aceptada por: {', '.join(aceptantes)}")
        else:
            print(f"   ✗ No aceptada por ningún autómata")
    
    # Generar reporte detallado
    print("\n4. Reporte detallado para la cadena 'abab':")
    reporte = evaluador.generar_reporte("abab")
    print(reporte)


def ejemplo_crear_automata():
    """Ejemplo de cómo crear un autómata personalizado"""
    print("\n" + "="*60)
    print("EJEMPLO: CREAR AUTÓMATA PERSONALIZADO")
    print("="*60)
    
    entrenador = EntrenadorAutomata()
    
    # Crear un autómata que acepta cadenas con número impar de 'b'
    print("\nCreando autómata que acepta cadenas con número impar de 'b'...")
    
    automata = entrenador.crear_automata_manual(
        nombre="Impar_de_b",
        estados={"q0", "q1"},
        alfabeto={"a", "b"},
        estado_inicial="q0",
        estados_aceptacion={"q1"},
        transiciones=[
            ("q0", "a", "q0"),
            ("q0", "b", "q1"),
            ("q1", "a", "q1"),
            ("q1", "b", "q0"),
        ]
    )
    
    print(f"\n✓ Autómata creado:")
    print(automata)
    
    # Registrar ejemplos
    print("\nRegistrando ejemplos de entrenamiento...")
    entrenador.registrar_ejemplos(
        "Impar_de_b",
        cadenas_aceptadas=["b", "ab", "ba", "abb", "bab", "aab"],
        cadenas_rechazadas=["", "a", "aa", "bb", "abab", "baab"]
    )
    
    # Validar
    print("\nValidando autómata con ejemplos...")
    es_valido, errores = entrenador.validar_automata("Impar_de_b")
    
    if es_valido:
        print("✓ El autómata es válido según los ejemplos")
    else:
        print(f"✗ Errores encontrados: {errores}")
    
    # Probar algunas cadenas
    print("\nProbando algunas cadenas:")
    cadenas_prueba = ["b", "bb", "ab", "abb", "aab"]
    for cadena in cadenas_prueba:
        acepta = automata.acepta(cadena)
        estado = "✓ Acepta" if acepta else "✗ Rechaza"
        print(f"  '{cadena}': {estado}")


def ejemplo_persistencia():
    """Ejemplo de guardar y cargar autómatas"""
    print("\n" + "="*60)
    print("EJEMPLO: PERSISTENCIA DE AUTÓMATAS")
    print("="*60)
    
    entrenador1 = EntrenadorAutomata()
    entrenador2 = EntrenadorAutomata()
    
    # Crear algunos autómatas
    print("\n1. Creando autómatas en entrenador 1...")
    crear_automatas_ejemplo(entrenador1)
    print(f"   Autómatas creados: {len(entrenador1.listar_automatas())}")
    
    # Guardar
    print("\n2. Guardando autómatas en 'automatas_ejemplo.json'...")
    entrenador1.guardar_automatas("automatas_ejemplo.json")
    print("   ✓ Autómatas guardados")
    
    # Cargar en otro entrenador
    print("\n3. Cargando autómatas en entrenador 2...")
    entrenador2.cargar_automatas("automatas_ejemplo.json")
    print(f"   ✓ Autómatas cargados: {entrenador2.listar_automatas()}")
    
    # Verificar que funcionan igual
    print("\n4. Verificando que los autómatas funcionan igual...")
    evaluador1 = EvaluadorCadenas(entrenador1)
    evaluador2 = EvaluadorCadenas(entrenador2)
    
    cadena = "abab"
    resultado1 = evaluador1.evaluar_cadena(cadena)
    resultado2 = evaluador2.evaluar_cadena(cadena)
    
    if resultado1 == resultado2:
        print(f"   ✓ Los resultados coinciden para la cadena '{cadena}'")
        print(f"   Resultado: {resultado1}")
    else:
        print("   ✗ Los resultados no coinciden")


def main():
    """Ejecuta todos los ejemplos"""
    ejemplo_basico()
    ejemplo_crear_automata()
    ejemplo_persistencia()
    
    print("\n" + "="*60)
    print("EJEMPLOS COMPLETADOS")
    print("="*60)


if __name__ == "__main__":
    main()

