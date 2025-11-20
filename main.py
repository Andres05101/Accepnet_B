"""
Interfaz principal del sistema de entrenamiento y evaluación de autómatas finitos deterministas
"""

from entrenador import EntrenadorAutomata
from evaluador import EvaluadorCadenas
from ejemplos_automatas import crear_automatas_ejemplo
from cargador_automatas import CargadorAutomatas
from entrenamiento_modelo import EntrenadorModelo
import os


def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*60)
    print("SISTEMA DE AUTÓMATAS FINITOS DETERMINISTAS")
    print("="*60)
    print("1. Cargar autómatas de ejemplo")
    print("2. Crear nuevo autómata")
    print("3. Registrar ejemplos de entrenamiento")
    print("4. Validar autómata con ejemplos")
    print("5. Evaluar cadena en todos los autómatas")
    print("6. Listar autómatas disponibles")
    print("7. Ver detalles de un autómata")
    print("8. Guardar autómatas en archivo")
    print("9. Cargar autómatas desde archivo")
    print("10. Cargar autómata desde archivo con formato completo (regex + ejemplos)")
    print("11. Cargar autómata desde CSV (dataset3000.csv)")
    print("12. Cargar múltiples autómatas desde CSV")
    print("13. Entrenar modelo con división train/validation/test")
    print("0. Salir")
    print("="*60)


def crear_automata_interactivo(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para crear un autómata"""
    print("\n--- CREAR NUEVO AUTÓMATA ---")
    
    nombre = input("Nombre del autómata: ").strip()
    if not nombre:
        print("❌ El nombre no puede estar vacío")
        return
    
    if nombre in entrenador.listar_automatas():
        print(f"❌ Ya existe un autómata con el nombre '{nombre}'")
        return
    
    # Estados
    print("\nIngrese los estados (separados por comas):")
    estados_input = input("Estados: ").strip()
    estados = {s.strip() for s in estados_input.split(",") if s.strip()}
    
    if not estados:
        print("❌ Debe ingresar al menos un estado")
        return
    
    # Alfabeto
    print("\nIngrese el alfabeto (símbolos separados por comas):")
    alfabeto_input = input("Alfabeto: ").strip()
    alfabeto = {s.strip() for s in alfabeto_input.split(",") if s.strip()}
    
    if not alfabeto:
        print("❌ Debe ingresar al menos un símbolo en el alfabeto")
        return
    
    # Estado inicial
    print("\nIngrese el estado inicial:")
    estado_inicial = input("Estado inicial: ").strip()
    
    if estado_inicial not in estados:
        print(f"❌ El estado inicial '{estado_inicial}' no está en los estados")
        return
    
    # Estados de aceptación
    print("\nIngrese los estados de aceptación (separados por comas):")
    aceptacion_input = input("Estados de aceptación: ").strip()
    estados_aceptacion = {s.strip() for s in aceptacion_input.split(",") if s.strip()}
    
    if not estados_aceptacion.issubset(estados):
        print("❌ Los estados de aceptación deben ser subconjunto de los estados")
        return
    
    # Transiciones
    print("\n--- TRANSICIONES ---")
    print("Formato: estado_origen,símbolo,estado_destino")
    print("Ejemplo: q0,a,q1")
    print("Ingrese 'fin' para terminar")
    
    transiciones = []
    while True:
        trans_input = input("Transición: ").strip()
        if trans_input.lower() == 'fin':
            break
        
        partes = [p.strip() for p in trans_input.split(",")]
        if len(partes) != 3:
            print("❌ Formato incorrecto. Use: estado_origen,símbolo,estado_destino")
            continue
        
        origen, simbolo, destino = partes
        transiciones.append((origen, simbolo, destino))
    
    try:
        automata = entrenador.crear_automata_manual(
            nombre, estados, alfabeto, estado_inicial, estados_aceptacion, transiciones
        )
        print(f"\n✓ Autómata '{nombre}' creado exitosamente")
        print(automata)
    except Exception as e:
        print(f"❌ Error al crear el autómata: {e}")


def registrar_ejemplos_interactivo(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para registrar ejemplos"""
    print("\n--- REGISTRAR EJEMPLOS DE ENTRENAMIENTO ---")
    
    nombre = input("Nombre del autómata: ").strip()
    if nombre not in entrenador.listar_automatas():
        print(f"❌ El autómata '{nombre}' no existe")
        return
    
    print("\nIngrese cadenas aceptadas (separadas por comas):")
    aceptadas_input = input("Cadenas aceptadas: ").strip()
    cadenas_aceptadas = [s.strip() for s in aceptadas_input.split(",") if s.strip()]
    
    print("\nIngrese cadenas rechazadas (separadas por comas):")
    rechazadas_input = input("Cadenas rechazadas: ").strip()
    cadenas_rechazadas = [s.strip() for s in rechazadas_input.split(",") if s.strip()]
    
    try:
        entrenador.registrar_ejemplos(nombre, cadenas_aceptadas, cadenas_rechazadas)
        print(f"\n✓ Ejemplos registrados para '{nombre}'")
    except Exception as e:
        print(f"❌ Error: {e}")


def validar_automata_interactivo(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para validar un autómata"""
    print("\n--- VALIDAR AUTÓMATA ---")
    
    nombre = input("Nombre del autómata: ").strip()
    if nombre not in entrenador.listar_automatas():
        print(f"❌ El autómata '{nombre}' no existe")
        return
    
    es_valido, errores = entrenador.validar_automata(nombre)
    
    if es_valido:
        print(f"\n✓ El autómata '{nombre}' es válido según los ejemplos de entrenamiento")
    else:
        print(f"\n❌ El autómata '{nombre}' tiene {len(errores)} error(es):")
        for error in errores:
            print(f"  • {error}")


def evaluar_cadena_interactivo(evaluador: EvaluadorCadenas):
    """Interfaz interactiva para evaluar una cadena"""
    print("\n--- EVALUAR CADENA ---")
    
    cadena = input("Ingrese la cadena a evaluar: ").strip()
    
    if not cadena:
        print("⚠️  Cadena vacía (ε)")
    
    reporte = evaluador.generar_reporte(cadena)
    print(reporte)


def listar_automatas(entrenador: EntrenadorAutomata):
    """Lista todos los autómatas disponibles"""
    print("\n--- AUTÓMATAS DISPONIBLES ---")
    automatas = entrenador.listar_automatas()
    
    if not automatas:
        print("No hay autómatas disponibles")
        return
    
    for i, nombre in enumerate(automatas, 1):
        automata = entrenador.obtener_automata(nombre)
        print(f"{i}. {nombre} ({len(automata.estados)} estados, alfabeto: {sorted(automata.alfabeto)})")


def ver_detalles_automata(entrenador: EntrenadorAutomata):
    """Muestra los detalles de un autómata"""
    print("\n--- DETALLES DE AUTÓMATA ---")
    
    nombre = input("Nombre del autómata: ").strip()
    if nombre not in entrenador.listar_automatas():
        print(f"❌ El autómata '{nombre}' no existe")
        return
    
    automata = entrenador.obtener_automata(nombre)
    print(f"\n{automata}")
    
    # Mostrar ejemplos si existen
    if nombre in entrenador.ejemplos_entrenamiento:
        ejemplos = entrenador.ejemplos_entrenamiento[nombre]
        print("\nEjemplos de entrenamiento:")
        print(f"  Aceptadas: {ejemplos['aceptadas']}")
        print(f"  Rechazadas: {ejemplos['rechazadas']}")


def guardar_automatas_interactivo(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para guardar autómatas"""
    print("\n--- GUARDAR AUTÓMATAS ---")
    
    archivo = input("Nombre del archivo (default: automatas.json): ").strip()
    if not archivo:
        archivo = "automatas.json"
    
    try:
        entrenador.guardar_automatas(archivo)
        print(f"✓ Autómatas guardados en '{archivo}'")
    except Exception as e:
        print(f"❌ Error al guardar: {e}")


def cargar_automatas_interactivo(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para cargar autómatas"""
    print("\n--- CARGAR AUTÓMATAS ---")
    
    archivo = input("Nombre del archivo: ").strip()
    
    if not os.path.exists(archivo):
        print(f"❌ El archivo '{archivo}' no existe")
        return
    
    try:
        entrenador.cargar_automatas(archivo)
        print(f"✓ Autómatas cargados desde '{archivo}'")
        print(f"  Autómatas disponibles: {', '.join(entrenador.listar_automatas())}")
    except Exception as e:
        print(f"❌ Error al cargar: {e}")


def cargar_automata_formato_completo(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para cargar autómata desde archivo con formato completo"""
    print("\n--- CARGAR AUTÓMATA DESDE ARCHIVO (FORMATO COMPLETO) ---")
    
    archivo = input("Nombre del archivo JSON: ").strip()
    
    if not os.path.exists(archivo):
        print(f"❌ El archivo '{archivo}' no existe")
        return
    
    try:
        cargador = CargadorAutomatas(entrenador)
        automata = cargador.cargar_desde_json(archivo)
        
        # Validar el autómata con los ejemplos
        print("\nValidando autómata con ejemplos de entrenamiento...")
        es_valido, errores = entrenador.validar_automata(automata.nombre)
        
        if es_valido:
            print(f"✓ El autómata '{automata.nombre}' es válido según los ejemplos")
        else:
            print(f"⚠️  El autómata tiene {len(errores)} error(es) de validación:")
            for error in errores[:5]:  # Mostrar máximo 5 errores
                print(f"  • {error}")
            if len(errores) > 5:
                print(f"  ... y {len(errores) - 5} error(es) más")
    except Exception as e:
        print(f"❌ Error al cargar el archivo: {e}")


def cargar_automata_csv(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para cargar un autómata desde CSV"""
    print("\n--- CARGAR AUTÓMATA DESDE CSV ---")
    
    archivo = input("Nombre del archivo CSV (default: dataset3000.csv): ").strip()
    if not archivo:
        archivo = "dataset3000.csv"
    
    if not os.path.exists(archivo):
        print(f"❌ El archivo '{archivo}' no existe")
        return
    
    try:
        indice_input = input("Índice de la fila a cargar (1 = primera fila de datos): ").strip()
        indice_fila = int(indice_input) if indice_input else 1
        
        nombre = input("Nombre del autómata (Enter para usar regex): ").strip()
        nombre = nombre if nombre else None
        
        cargador = CargadorAutomatas(entrenador)
        automata = cargador.cargar_desde_csv(archivo, indice_fila=indice_fila, nombre=nombre)
        
        # Validar el autómata con los ejemplos
        print("\nValidando autómata con ejemplos de entrenamiento...")
        es_valido, errores = entrenador.validar_automata(automata.nombre)
        
        if es_valido:
            print(f"✓ El autómata '{automata.nombre}' es válido según los ejemplos")
        else:
            print(f"⚠️  El autómata tiene {len(errores)} error(es) de validación:")
            for error in errores[:5]:
                print(f"  • {error}")
            if len(errores) > 5:
                print(f"  ... y {len(errores) - 5} error(es) más")
    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Error al cargar el archivo: {e}")


def cargar_multiples_csv(entrenador: EntrenadorAutomata):
    """Interfaz interactiva para cargar múltiples autómatas desde CSV"""
    print("\n--- CARGAR MÚLTIPLES AUTÓMATAS DESDE CSV ---")
    
    archivo = input("Nombre del archivo CSV (default: dataset3000.csv): ").strip()
    if not archivo:
        archivo = "dataset3000.csv"
    
    if not os.path.exists(archivo):
        print(f"❌ El archivo '{archivo}' no existe")
        return
    
    try:
        limite_input = input("Número máximo de autómatas a cargar (Enter para todos): ").strip()
        limite = int(limite_input) if limite_input else None
        
        cargador = CargadorAutomatas(entrenador)
        automatas = cargador.cargar_todos_desde_csv(archivo, limite=limite)
        
        print(f"\n✓ Se cargaron {len(automatas)} autómatas exitosamente")
        print(f"  Total de autómatas disponibles: {len(entrenador.listar_automatas())}")
    except Exception as e:
        print(f"❌ Error al cargar el archivo: {e}")


def entrenar_modelo_completo():
    """Interfaz interactiva para entrenar el modelo con división de datos"""
    print("\n--- ENTRENAR MODELO CON DIVISIÓN DE DATOS ---")
    print("\nEste proceso dividirá el dataset en:")
    print("  - 80% para entrenamiento (que se divide en 70% train, 30% validación)")
    print("  - 20% para test")
    
    archivo = input("\nNombre del archivo CSV (default: dataset3000.csv): ").strip()
    if not archivo:
        archivo = "dataset3000.csv"
    
    if not os.path.exists(archivo):
        print(f"❌ El archivo '{archivo}' no existe")
        return
    
    try:
        # Opciones de división
        print("\nOpciones de división (Enter para usar valores por defecto):")
        test_input = input("Porcentaje para test (default: 0.2 = 20%): ").strip()
        porcentaje_test = float(test_input) if test_input else 0.2
        
        validacion_input = input("Porcentaje de validación del conjunto de entrenamiento (default: 0.3 = 30%): ").strip()
        porcentaje_validacion = float(validacion_input) if validacion_input else 0.3
        
        semilla_input = input("Semilla para reproducibilidad (Enter para aleatorio): ").strip()
        semilla = int(semilla_input) if semilla_input else None
        
        # Crear entrenador del modelo
        entrenador_modelo = EntrenadorModelo(archivo, semilla=semilla)
        
        # Entrenar
        entrenador_modelo.entrenar(
            porcentaje_test=porcentaje_test,
            porcentaje_validacion=porcentaje_validacion
        )
        
        # Opción de guardar
        guardar = input("\n¿Guardar el modelo entrenado? (s/n): ").strip().lower()
        if guardar == 's':
            archivo_modelo = input("Nombre del archivo (default: modelo_entrenado.json): ").strip()
            if not archivo_modelo:
                archivo_modelo = "modelo_entrenado.json"
            entrenador_modelo.guardar_modelo(archivo_modelo)
        
        # Opción de guardar división
        guardar_division = input("\n¿Guardar la división de datos para reproducibilidad? (s/n): ").strip().lower()
        if guardar_division == 's':
            archivo_division = input("Nombre del archivo (default: division_datos.json): ").strip()
            if not archivo_division:
                archivo_division = "division_datos.json"
            entrenador_modelo.division.guardar_division(archivo_division)
        
    except ValueError as e:
        print(f"❌ Error en los valores ingresados: {e}")
    except Exception as e:
        print(f"❌ Error durante el entrenamiento: {e}")


def main():
    """Función principal"""
    entrenador = EntrenadorAutomata()
    evaluador = EvaluadorCadenas(entrenador)
    
    print("\n¡Bienvenido al Sistema de Autómatas Finitos Deterministas!")
    print("Este sistema permite entrenar autómatas y evaluar cadenas en múltiples autómatas.")
    
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            crear_automatas_ejemplo(entrenador)
        elif opcion == "2":
            crear_automata_interactivo(entrenador)
        elif opcion == "3":
            registrar_ejemplos_interactivo(entrenador)
        elif opcion == "4":
            validar_automata_interactivo(entrenador)
        elif opcion == "5":
            evaluar_cadena_interactivo(evaluador)
        elif opcion == "6":
            listar_automatas(entrenador)
        elif opcion == "7":
            ver_detalles_automata(entrenador)
        elif opcion == "8":
            guardar_automatas_interactivo(entrenador)
        elif opcion == "9":
            cargar_automatas_interactivo(entrenador)
        elif opcion == "10":
            cargar_automata_formato_completo(entrenador)
        elif opcion == "11":
            cargar_automata_csv(entrenador)
        elif opcion == "12":
            cargar_multiples_csv(entrenador)
        elif opcion == "13":
            entrenar_modelo_completo()
        elif opcion == "0":
            print("\n¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida")
        
        input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    main()

