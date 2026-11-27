# Fase 5 - Evaluación Final POA: Nivel de Compromiso de Sesiones Digitales

**Universidad Nacional Abierta y a Distancia (UNAD)**  
**Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)**  
**Curso:** Fundamentos de Programación (`213022`) — **Grupo:** `213022_802`  
**Programa:** Ingeniería en Inteligencia Artificial y Ciencia de Datos  
**Centro:** UDR La Plata Huila / CCAV Neiva  
**Estudiante:** Maick Shannon Campos Arévalo  
**Tutora:** Ing. Solanlly Sánchez Melo  

---

## Descripción del Problema (Anexo 4 — Problema 1)

Una matriz bidimensional almacena datos de sesiones de clientes en una plataforma digital con el formato por fila:

```text
[ID del Cliente, Duración de la sesión (en segundos), Número de clics]
```

El programa evalúa el nivel de compromiso de cada sesión mediante la función modular `clasificar_compromiso(duracion_seg, clics)` bajo las siguientes reglas de negocio:

| Clasificación | Condición lógica |
| :--- | :--- |
| **Alto** | `duracion_seg > 180` **y** `clics > 8` |
| **Bajo** | `duracion_seg < 60` **o** `clics < 3` |
| **Medio** | Cualquier otro caso |

## Estructura del Repositorio

- `Problema1_CompromisoSesiones_MaickCampos.py`: Código fuente completo en Python 3 con creación de matriz (`>= 5` sesiones), validación de entradas, cálculo de clasificación, informe tabulado y batería de pruebas automatizadas.
- `README.md`: Documentación del repositorio.

## Ejecución

Modo interactivo (menú en consola):

```bash
python Problema1_CompromisoSesiones_MaickCampos.py
```

Modo de pruebas automatizadas (casos normales, valores frontera y control de errores):

```bash
python Problema1_CompromisoSesiones_MaickCampos.py --test
```
