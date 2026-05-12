import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# TEMA: Micromovilidad Eléctrica en Bogotá: Análisis Estadístico
# AUTOR: Generado para análisis en PyCharm
# =============================================================================

# Datos extraídos de la presentación (15 observaciones en Kilómetros)
# Cuidadosamente seleccionados para coincidir con Sumatoria=109.5, Media=7.3, Mediana=6.0
datos_distancia_km = [2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 6.0, 7.0, 10.0, 12.0, 12.0, 14.0, 18.0]


def parte1_datos_y_tablas():
    """
    PARTE 1: Muestra la temática, el conjunto de datos y calcula todas las
    medidas estadísticas y tablas de frecuencia requeridas.
    """
    print("=" * 70)
    print(" 🛴 MICROMOVILIDAD ELÉCTRICA EN BOGOTÁ: ANÁLISIS ESTADÍSTICO 🛴 ")
    print("=" * 70)
    print("Contexto: Análisis multimodal y factores impulsores de la micromovilidad")
    print("urbana. Estudio de distancias de trayectos de E-Scooters (Patinetes).\n")

    # 1. Mostrar datos originales
    print("--- DATOS DE LA MUESTRA (15 Observaciones en Km) ---")
    print(datos_distancia_km)
    print("-" * 70)

    # Convertir a una Serie de Pandas para facilitar los cálculos
    df = pd.Series(datos_distancia_km)

    # 2. Medidas de Tendencia Central
    print("\n[ Medidas de Tendencia Central ]")
    print(f"Suma total de trayectos : {df.sum():.2f} Km")
    print(f"Media (Promedio)        : {df.mean():.2f} Km")
    print(f"Mediana (Valor central) : {df.median():.2f} Km")
    print(f"Moda (Más frecuente)    : {df.mode().tolist()} Km")

    # 3. Medidas de Dispersión
    print("\n[ Medidas de Dispersión ]")
    print(f"Rango                   : {df.max() - df.min():.2f} Km")
    print(f"Varianza (Muestral)     : {df.var():.2f}")
    print(f"Desviación Estándar     : {df.std():.2f} Km")
    print(f"Coef. de Variación (CV) : {(df.std() / df.mean()) * 100:.2f} %")

    # 4. Estadísticos de Posición (Cuartiles)
    print("\n[ Estadísticos de Posición ]")
    print(f"Q1 (25%) : {df.quantile(0.25):.2f} Km")
    print(f"Q2 (50%) : {df.quantile(0.50):.2f} Km (Equivale a la Mediana)")
    print(f"Q3 (75%) : {df.quantile(0.75):.2f} Km")

    # 5. Medidas de Forma
    print("\n[ Medidas de Forma ]")
    print(f"Asimetría (Skewness)    : {df.skew():.2f} (Sesgo positivo a la derecha)")
    print(f"Curtosis                : {df.kurtosis():.2f}")

    # 6. Tabla de Frecuencias
    print("\n[ Tabla de Frecuencias Agrupadas ]")
    # Definir los límites de los intervalos como en la presentación: [2-6), [6-10), [10-14), [14-18]
    limites = [2, 6, 10, 14, 18.01]  # 18.01 para incluir el último valor
    etiquetas = ['[2.0 - 6.0)', '[6.0 - 10.0)', '[10.0 - 14.0)', '[14.0 - 18.0]']

    # Categorizar los datos en los intervalos
    intervalos = pd.cut(df, bins=limites, labels=etiquetas, right=False)

    # Construir el DataFrame de la tabla de frecuencias
    tabla_frec = pd.DataFrame()
    tabla_frec['Frec. Absoluta (f)'] = intervalos.value_counts().sort_index()
    tabla_frec['Frec. Acumulada (F)'] = tabla_frec['Frec. Absoluta (f)'].cumsum()
    tabla_frec['Frec. Relativa (%)'] = (tabla_frec['Frec. Absoluta (f)'] / len(df)) * 100

    print(tabla_frec.to_string())
    print("=" * 70)


def parte2_graficas():
    """
    PARTE 2: Genera y despliega las 4 gráficas en una sola ventana (Dashboard)
    usando la librería Matplotlib.
    """
    print("\nGenerando gráficas en una nueva ventana...")

    # Crear la figura (dashboard) con 4 subgráficos (2x2)
    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    fig.canvas.manager.set_window_title('Análisis Estadístico - Micromovilidad')
    fig.suptitle('Representaciones Gráficas: E-Scooters en Bogotá', fontsize=16, fontweight='bold',
                 color='darkslategray')

    # Limites para el histograma, polígono y ojiva
    bins = [2, 6, 10, 14, 18]

    # ==========================================
    # 1. Histograma (Arriba Izquierda)
    # ==========================================
    counts, edges, patches = ax[0, 0].hist(datos_distancia_km, bins=bins, color='#10b981', edgecolor='black', alpha=0.8)
    ax[0, 0].set_title('Histograma de Frecuencias')
    ax[0, 0].set_xlabel('Distancia (Km)')
    ax[0, 0].set_ylabel('Frecuencia Absoluta')
    ax[0, 0].set_xticks(bins)

    # ==========================================
    # 2. Polígono de Frecuencias (Arriba Derecha)
    # ==========================================
    # Para el polígono necesitamos los puntos medios de cada intervalo (Marca de clase)
    marcas_clase = 0.5 * (edges[1:] + edges[:-1])

    # Agregamos ceros a los extremos para que el polígono inicie y termine en el eje X
    mc_extendido = np.insert(marcas_clase, 0, edges[0] - 2)
    mc_extendido = np.append(mc_extendido, edges[-1] + 2)
    frec_extendida = np.insert(counts, 0, 0)
    frec_extendida = np.append(frec_extendida, 0)

    ax[0, 1].plot(mc_extendido, frec_extendida, marker='o', color='#047857', linestyle='-', linewidth=2, markersize=8)
    ax[0, 1].fill_between(mc_extendido, frec_extendida, color='#10b981', alpha=0.2)
    ax[0, 1].set_title('Polígono de Frecuencias')
    ax[0, 1].set_xlabel('Marca de Clase (Km)')
    ax[0, 1].set_ylabel('Frecuencia Absoluta')

    # ==========================================
    # 3. Ojiva / Frecuencia Acumulada (Abajo Izquierda)
    # ==========================================
    # La ojiva se grafica en el límite superior de cada intervalo vs la frecuencia acumulada
    frec_acumulada = np.insert(np.cumsum(counts), 0, 0)  # Inicia en 0 en el primer límite (2)

    ax[1, 0].plot(edges, frec_acumulada, marker='D', color='#0f766e', linestyle='--', linewidth=2)
    ax[1, 0].set_title('Curva Ojiva (Frecuencia Acumulada)')
    ax[1, 0].set_xlabel('Distancia (Km)')
    ax[1, 0].set_ylabel('Frecuencia Acumulada')
    ax[1, 0].set_xticks(bins)
    ax[1, 0].grid(axis='y', linestyle='--', alpha=0.7)

    # ==========================================
    # 4. Diagrama de Caja y Bigotes (Abajo Derecha)
    # ==========================================
    caja = ax[1, 1].boxplot(datos_distancia_km, vert=False, patch_artist=True)

    # Dar color a la caja
    for patch in caja['boxes']:
        patch.set_facecolor('lightblue')
        patch.set_edgecolor('black')
    for median in caja['medians']:
        median.set(color='red', linewidth=2)

    ax[1, 1].set_title('Diagrama de Caja y Bigotes (Boxplot)')
    ax[1, 1].set_xlabel('Distancia (Km)')
    ax[1, 1].set_yticks([1])
    ax[1, 1].set_yticklabels(['Trayectos'])

    # Ajustar el espacio entre gráficas para que no se superpongan los textos
    plt.tight_layout()

    # Mostrar la ventana en PyCharm
    plt.show()


# =============================================================================
# BLOQUE PRINCIPAL (Aquí se divide la ejecución en 2 partes)
# =============================================================================
if __name__ == '__main__':
    # Ejecuta la primera parte y muestra resultados en la consola
    parte1_datos_y_tablas()

    # Pausa intencional: El programa esperará a que el usuario presione Enter
    input("\n⏸️  PARTE 1 COMPLETADA. Presiona ENTER para desplegar todas las GRÁFICAS... ")

    # Ejecuta la segunda parte (Levanta la ventana de Matplotlib)
    parte2_graficas()