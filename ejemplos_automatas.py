"""
Ejemplos de autómatas predefinidos para entrenamiento
"""

from entrenador import EntrenadorAutomata


def crear_automatas_ejemplo(entrenador: EntrenadorAutomata):
    """
    Crea varios autómatas de ejemplo y los registra en el entrenador
    
    Args:
        entrenador: Instancia del entrenador donde registrar los autómatas
    """
    
    # Ejemplo 1: Autómata que acepta cadenas con número par de 'a'
    automata_par_a = entrenador.crear_automata_manual(
        nombre="Par_de_a",
        estados={"q0", "q1"},
        alfabeto={"a", "b"},
        estado_inicial="q0",
        estados_aceptacion={"q0"},
        transiciones=[
            ("q0", "a", "q1"),
            ("q0", "b", "q0"),
            ("q1", "a", "q0"),
            ("q1", "b", "q1"),
        ]
    )
    
    entrenador.registrar_ejemplos(
        "Par_de_a",
        cadenas_aceptadas=["", "aa", "bb", "abab", "aabb", "baab", "aaabbb"],
        cadenas_rechazadas=["a", "aaa", "aba", "aab", "baa"]
    )
    
    # Ejemplo 2: Autómata que acepta cadenas que terminan en "ab"
    automata_termina_ab = entrenador.crear_automata_manual(
        nombre="Termina_en_ab",
        estados={"q0", "q1", "q2"},
        alfabeto={"a", "b"},
        estado_inicial="q0",
        estados_aceptacion={"q2"},
        transiciones=[
            ("q0", "a", "q1"),
            ("q0", "b", "q0"),
            ("q1", "a", "q1"),
            ("q1", "b", "q2"),
            ("q2", "a", "q1"),
            ("q2", "b", "q0"),
        ]
    )
    
    entrenador.registrar_ejemplos(
        "Termina_en_ab",
        cadenas_aceptadas=["ab", "aab", "bab", "abab", "aaab", "bbab"],
        cadenas_rechazadas=["", "a", "b", "ba", "aba", "abb", "baa"]
    )
    
    # Ejemplo 3: Autómata que acepta cadenas con al menos una 'a'
    automata_contiene_a = entrenador.crear_automata_manual(
        nombre="Contiene_a",
        estados={"q0", "q1"},
        alfabeto={"a", "b"},
        estado_inicial="q0",
        estados_aceptacion={"q1"},
        transiciones=[
            ("q0", "a", "q1"),
            ("q0", "b", "q0"),
            ("q1", "a", "q1"),
            ("q1", "b", "q1"),
        ]
    )
    
    entrenador.registrar_ejemplos(
        "Contiene_a",
        cadenas_aceptadas=["a", "ab", "ba", "aba", "aab", "baa", "abab"],
        cadenas_rechazadas=["", "b", "bb", "bbb", "bbbb"]
    )
    
    # Ejemplo 4: Autómata que acepta cadenas con exactamente dos 'a'
    automata_exactamente_dos_a = entrenador.crear_automata_manual(
        nombre="Exactamente_dos_a",
        estados={"q0", "q1", "q2", "q3"},
        alfabeto={"a", "b"},
        estado_inicial="q0",
        estados_aceptacion={"q2"},
        transiciones=[
            ("q0", "a", "q1"),
            ("q0", "b", "q0"),
            ("q1", "a", "q2"),
            ("q1", "b", "q1"),
            ("q2", "a", "q3"),
            ("q2", "b", "q2"),
            ("q3", "a", "q3"),
            ("q3", "b", "q3"),
        ]
    )
    
    entrenador.registrar_ejemplos(
        "Exactamente_dos_a",
        cadenas_aceptadas=["aa", "aab", "aba", "baa", "aabb", "abab", "baab"],
        cadenas_rechazadas=["", "a", "aaa", "aaaa", "b", "ab", "ba"]
    )
    
    # Ejemplo 5: Autómata que acepta cadenas que empiezan con "ab"
    automata_empieza_ab = entrenador.crear_automata_manual(
        nombre="Empieza_con_ab",
        estados={"q0", "q1", "q2", "q3"},
        alfabeto={"a", "b"},
        estado_inicial="q0",
        estados_aceptacion={"q2"},
        transiciones=[
            ("q0", "a", "q1"),
            ("q0", "b", "q3"),
            ("q1", "a", "q3"),
            ("q1", "b", "q2"),
            ("q2", "a", "q2"),
            ("q2", "b", "q2"),
            ("q3", "a", "q3"),
            ("q3", "b", "q3"),
        ]
    )
    
    entrenador.registrar_ejemplos(
        "Empieza_con_ab",
        cadenas_aceptadas=["ab", "aba", "abb", "abab", "abba", "abaa"],
        cadenas_rechazadas=["", "a", "b", "ba", "aa", "bb", "baa", "bab"]
    )
    
    print("✓ Se han creado 5 autómatas de ejemplo:")
    print("  1. Par_de_a - Acepta cadenas con número par de 'a'")
    print("  2. Termina_en_ab - Acepta cadenas que terminan en 'ab'")
    print("  3. Contiene_a - Acepta cadenas que contienen al menos una 'a'")
    print("  4. Exactamente_dos_a - Acepta cadenas con exactamente dos 'a'")
    print("  5. Empieza_con_ab - Acepta cadenas que empiezan con 'ab'")

