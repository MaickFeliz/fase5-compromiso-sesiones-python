#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Curso: Fundamentos de Programación (Código: 213022 - Grupo: 213022_802)
Fase 5 - Evaluación Final POA (Resultados de aprendizaje 1, 2 y 3)
Tutora: Ing. Solanlly Sánchez Melo
Estudiante: Maick Shannon Campos Arévalo (CC 1013120394)
Centro: UDR La Plata Huila / CCAV Neiva
Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
Problema Seleccionado (Anexo 4): Problema 1 - Nivel de compromiso de sesiones
===============================================================================
Descripción de la solución en Python:
Una matriz bidimensional almacena sesiones de clientes en una plataforma digital
con el formato por fila:
    [ID del Cliente, Duración de la sesión (segundos), Número de clics]

Reglas de negocio para clasificar el nivel de compromiso:
  - "Alto"  : si Duración > 180 segundos Y Clics > 8.
  - "Bajo"  : si Duración < 60 segundos O Clics < 3.
  - "Medio" : en cualquier otro caso.

Nota de precedencia lógica:
  La regla de "Alto" exige simultáneamente Duración > 180 y Clics > 8 (lo cual
  garantiza que no se traslapa con Duración < 60 ni con Clics < 3).
  La regla de "Bajo" aplica cuando al menos uno de los dos indicadores cae por
  debajo del mínimo (Duración < 60 o Clics < 3). Cualquier combinación restante
  (incluidos los valores frontera: duración en [60, 180] y clics >= 3, o
  duración > 180 con clics entre 3 y 8, o duración >= 60 con clics > 8) se
  clasifica como "Medio".
===============================================================================
"""

import sys

UMBRAL_ALTO_DURACION = 180
UMBRAL_ALTO_CLICS = 8
UMBRAL_BAJO_DURACION = 60
UMBRAL_BAJO_CLICS = 3


def crear_sesiones_iniciales() -> list:
    """
    Crea y retorna la matriz inicial de sesiones (al menos 5 registros).
    Cada fila sigue el formato: [id_cliente: str, duracion_seg: int, clics: int].
    Incluye casos representativos de niveles Alto, Medio y Bajo, además de
    valores exactos de frontera (60 s, 180 s, 3 clics, 8 clics).
    """
    return [
        ["CLI-101", 245, 14],  # Alto  (> 180 y > 8)
        ["CLI-102", 45, 10],   # Bajo  (< 60 aunque tenga 10 clics)
        ["CLI-103", 120, 6],   # Medio (60..180 y 3..8)
        ["CLI-104", 310, 2],   # Bajo  (< 3 clics aunque dure 310 s)
        ["CLI-105", 180, 8],   # Medio (frontera exacta: no supera 180 ni 8)
        ["CLI-106", 181, 9],   # Alto  (supera ambos umbrales por 1 unidad)
        ["CLI-107", 60, 3],    # Medio (frontera inferior mínima válida)
        ["CLI-108", 220, 5],   # Medio (duración > 180, pero clics <= 8)
    ]


def clasificar_compromiso(duracion_seg: int, clics: int) -> str:
    """
    Calcula la clasificación de compromiso de una sesión a partir de su
    duración en segundos y su número de clics.

    Parámetros:
        duracion_seg (int): Duración de la sesión en segundos (>= 0).
        clics (int): Número total de clics realizados en la sesión (>= 0).

    Retorna:
        str: "Alto", "Bajo" o "Medio".
    """
    if duracion_seg < 0 or clics < 0:
        raise ValueError(
            f"Los valores deben ser no negativos (duración={duracion_seg}, clics={clics})."
        )

    if duracion_seg > UMBRAL_ALTO_DURACION and clics > UMBRAL_ALTO_CLICS:
        return "Alto"
    elif duracion_seg < UMBRAL_BAJO_DURACION or clics < UMBRAL_BAJO_CLICS:
        return "Bajo"
    else:
        return "Medio"


def validar_sesion(id_cliente: str, duracion_seg: int, clics: int) -> tuple:
    """Valida que los datos de una sesión cumplan las restricciones de dominio."""
    id_limpio = str(id_cliente).strip()
    if not id_limpio:
        return False, "Error: El ID del cliente no puede estar vacío."
    if duracion_seg < 0:
        return False, "Error: La duración de la sesión no puede ser negativa."
    if clics < 0:
        return False, "Error: El número de clics no puede ser negativo."
    return True, "Datos de sesión válidos."


def registrar_sesion(
    matriz_sesiones: list, id_cliente: str, duracion_seg: int, clics: int
) -> tuple:
    """
    Valida y agrega una nueva sesión a la matriz si no existe un ID duplicado.
    Retorna (exito: bool, mensaje: str, clasificacion: str | None).
    """
    valido, msg = validar_sesion(id_cliente, duracion_seg, clics)
    if not valido:
        return False, msg, None

    id_limpio = str(id_cliente).strip().upper()
    for fila in matriz_sesiones:
        if str(fila[0]).strip().upper() == id_limpio:
            return False, f"Error: El cliente '{id_limpio}' ya se encuentra registrado.", None

    matriz_sesiones.append([id_limpio, int(duracion_seg), int(clics)])
    nivel = clasificar_compromiso(int(duracion_seg), int(clics))
    return True, f"Sesión registrada: {id_limpio} -> Compromiso {nivel}.", nivel


def generar_informe_compromiso(matriz_sesiones: list) -> dict:
    """
    Recorre la matriz de sesiones, clasifica cada fila mediante
    clasificar_compromiso() e imprime el informe con ID del cliente,
    métricas de entrada, clasificación final y resumen estadístico.
    """
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}
    resultados = []

    print("\n" + "=" * 72)
    print("       INFORME DE NIVEL DE COMPROMISO DE SESIONES DIGITALES")
    print("=" * 72)
    print(f"{'ID Cliente':<14} | {'Duración (s)':>12} | {'Clics':>8} | {'Clasificación':<14}")
    print("-" * 72)

    for fila in matriz_sesiones:
        id_cliente, duracion_seg, clics = fila[0], int(fila[1]), int(fila[2])
        nivel = clasificar_compromiso(duracion_seg, clics)
        conteo[nivel] += 1
        resultados.append((id_cliente, nivel))
        print(f"{id_cliente:<14} | {duracion_seg:>12d} | {clics:>8d} | {nivel:<14}")

    total = len(matriz_sesiones)
    print("-" * 72)
    print(f"Total de sesiones analizadas : {total}")
    for categoria in ("Alto", "Medio", "Bajo"):
        porcentaje = (conteo[categoria] / total * 100.0) if total > 0 else 0.0
        print(f"  • Compromiso {categoria:<6}        : {conteo[categoria]:>2d} ({porcentaje:5.1f}%)")
    print("=" * 72)

    return {"total": total, "conteo": conteo, "resultados": resultados}


def ejecutar_pruebas_automatizadas() -> None:
    """
    Ejecuta la batería de pruebas unitarias (casos normales, valores límite
    y validaciones de error) y muestra el informe sobre la matriz inicial.
    """
    print("\n>>> INICIANDO BATERÍA DE PRUEBAS AUTOMATIZADAS - FASE 5 POA <<<")

    casos_clasificacion = [
        ("Caso normal Alto (245 s, 14 clics)", 245, 14, "Alto"),
        ("Caso frontera Alto mínimo (181 s, 9 clics)", 181, 9, "Alto"),
        ("Caso frontera Medio superior (180 s, 8 clics)", 180, 8, "Medio"),
        ("Caso frontera Medio por duración alta y clics medios (220 s, 5 clics)", 220, 5, "Medio"),
        ("Caso frontera Medio por duración media y clics altos (100 s, 15 clics)", 100, 15, "Medio"),
        ("Caso frontera Medio mínimo (60 s, 3 clics)", 60, 3, "Medio"),
        ("Caso normal Bajo por duración (45 s, 10 clics)", 45, 10, "Bajo"),
        ("Caso frontera Bajo duración (59 s, 9 clics)", 59, 9, "Bajo"),
        ("Caso normal Bajo por clics (310 s, 2 clics)", 310, 2, "Bajo"),
        ("Caso extremo cero (0 s, 0 clics)", 0, 0, "Bajo"),
    ]

    for descripcion, duracion, clics, esperado in casos_clasificacion:
        obtenido = clasificar_compromiso(duracion, clics)
        assert obtenido == esperado, (
            f"Fallo en {descripcion}: esperado={esperado}, obtenido={obtenido}"
        )
        print(f"[OK] {descripcion} -> {obtenido}")

    sesiones = crear_sesiones_iniciales()
    assert len(sesiones) >= 5, "La matriz inicial debe contener al menos 5 sesiones."

    exito_dup, msg_dup, _ = registrar_sesion(sesiones, "CLI-101", 100, 5)
    assert not exito_dup
    print(f"[CONTROLADO] Registro duplicado CLI-101 -> {msg_dup}")

    exito_neg, msg_neg, _ = registrar_sesion(sesiones, "CLI-999", -10, 5)
    assert not exito_neg
    print(f"[CONTROLADO] Duración negativa (-10) -> {msg_neg}")

    resumen = generar_informe_compromiso(sesiones)
    assert resumen["conteo"] == {"Alto": 2, "Medio": 4, "Bajo": 2}
    print("[OK] Todas las aserciones de la batería de pruebas finalizaron con éxito.")


def menu_principal() -> None:
    """Menú interactivo en consola con manejo de excepciones para entrada de usuario."""
    matriz_sesiones = crear_sesiones_iniciales()

    while True:
        print("\n--- SISTEMA DE EVALUACIÓN DE COMPROMISO DE SESIONES (PROBLEMA 1) ---")
        print("1. Mostrar informe de compromiso (matriz actual)")
        print("2. Agregar nueva sesión a la matriz")
        print("3. Consultar clasificación individual (prueba rápida)")
        print("4. Ejecutar batería de pruebas automatizadas")
        print("5. Salir")

        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            generar_informe_compromiso(matriz_sesiones)
        elif opcion == "2":
            id_cliente = input("Ingrese el ID del cliente (ej. CLI-109): ").strip()
            try:
                duracion = int(input("Ingrese duración de la sesión (segundos): "))
                clics = int(input("Ingrese número de clics: "))
                _, msg, _ = registrar_sesion(matriz_sesiones, id_cliente, duracion, clics)
                print(msg)
            except ValueError:
                print("Error de entrada: Duración y clics deben ser números enteros.")
        elif opcion == "3":
            try:
                duracion = int(input("Ingrese duración de la sesión (segundos): "))
                clics = int(input("Ingrese número de clics: "))
                nivel = clasificar_compromiso(duracion, clics)
                print(f"Resultado de clasificación -> Compromiso: {nivel}")
            except ValueError as err:
                print(f"Error de entrada: {err}")
        elif opcion == "4":
            ejecutar_pruebas_automatizadas()
        elif opcion == "5":
            print("Programa finalizado. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Seleccione un número entre 1 y 5.")


if __name__ == "__main__":
    if "--test" in sys.argv or not sys.stdin.isatty():
        ejecutar_pruebas_automatizadas()
    else:
        menu_principal()
