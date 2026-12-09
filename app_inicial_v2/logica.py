# logica.py: los cálculos y los textos de tu app.
# La app muestra lo que guardes en las variables de este archivo.
# No necesitas cambiar app.py.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================
ARCHIVO = "netflix_top10.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================
nombre_app = "Radar Top 10 Netflix"
descripcion_app = "Análisis de tendencias globales y en México para decidir qué tipo de producción impulsar."

persona = "Sofía Méndez, productora ejecutiva"
quien_es = "Evalúa propuestas de series y películas originales para presentar un catálogo competitivo."
decision = "Definir el formato, idioma y género más convenientes para una nueva producción."


# ==============================================================
# PREGUNTA 1
# ==============================================================
pregunta_1 = "¿Qué tipo de producción logra más vistas promedio por semana: película o serie?"

# ---------- Funciones auxiliares ----------
def promedio_vistas_por_tipo(lista_filas, tipo_buscado):
    suma_vistas = 0
    total_registros = 0
    for fila in lista_filas:
        if fila["tipo"] == tipo_buscado and fila["vistas"] is not None:
            suma_vistas = suma_vistas + fila["vistas"]
            total_registros = total_registros + 1
    if total_registros == 0:
        return 0
    promedio_millones = (suma_vistas / total_registros) / 1000000
    return round(promedio_millones, 2)


# ---------- Respuesta ----------
def calcular_respuesta_1():
    prom_pelicula = promedio_vistas_por_tipo(filas, "Película")
    prom_serie = promedio_vistas_por_tipo(filas, "Serie")
    if prom_pelicula > prom_serie:
        return f"Película, con {prom_pelicula} millones de vistas promedio por semana (vs. {prom_serie} M de las series)"
    else:
        return f"Serie, con {prom_serie} millones de vistas promedio por semana (vs. {prom_pelicula} M de las películas)"

respuesta_1 = calcular_respuesta_1()

# ---------- Gráfica ----------
titulo_grafica_1 = "Promedio de vistas semanales en el Top 10 (en millones)"

opciones_grafica_1 = ["Película", "Serie"]

def calcular_valores_grafica_1(opciones):
    valores = []
    for opcion in opciones:
        valor = promedio_vistas_por_tipo(filas, opcion)
        valores.append(valor)
    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

# ---------- Cómo se calculó ----------
pasos_1 = [
    "Se recorrieron las 6,280 filas de la base de datos del Top 10 de Netflix.",
    "Se separaron los registros según la columna 'tipo' en dos grupos: Película y Serie.",
    "Para cada grupo, se sumaron los valores de 'vistas' y se dividieron entre su número de apariciones (expresado en millones).",
    "Se compararon ambos promedios para identificar el formato con mayor alcance semanal.",
]


# ==============================================================
# PREGUNTA 2
# ==============================================================
pregunta_2 = "¿Qué porcentaje de los éxitos globales entra también al Top 10 de México según el idioma?"

# ---------- Funciones auxiliares ----------
def porcentaje_en_mexico(lista_filas, idioma_buscado):
    total_idioma = 0
    total_en_mexico = 0
    for fila in lista_filas:
        if fila["idioma"] == idioma_buscado:
            total_idioma = total_idioma + 1
            if fila["en_top10_mexico"] == "Sí":
                total_en_mexico = total_en_mexico + 1
    if total_idioma == 0:
        return 0
    porcentaje = (total_en_mexico / total_idioma) * 100
    return round(porcentaje, 1)


# ---------- Respuesta ----------
def calcular_respuesta_2():
    pct_ingles = porcentaje_en_mexico(filas, "Inglés")
    pct_otro = porcentaje_en_mexico(filas, "Otro idioma")
    if pct_ingles > pct_otro:
        return f"En inglés el {pct_ingles}% entra al Top 10 de México, frente al {pct_otro}% en otro idioma"
    else:
        return f"En otro idioma el {pct_otro}% entra al Top 10 de México, frente al {pct_ingles}% en inglés"

respuesta_2 = calcular_respuesta_2()

# ---------- Gráfica ----------
titulo_grafica_2 = "Porcentaje de apariciones globales que entran al Top 10 de México, por idioma"

opciones_grafica_2 = ["Inglés", "Otro idioma"]

def calcular_valores_grafica_2(opciones):
    valores = []
    for opcion in opciones:
        valor = porcentaje_en_mexico(filas, opcion)
        valores.append(valor)
    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

# ---------- Cómo se calculó ----------
pasos_2 = [
    "Se clasificaron todos los registros según la columna 'idioma' ('Inglés' y 'Otro idioma').",
    "Dentro de cada idioma, se contaron cuántas filas tienen 'Sí' en la columna 'en_top10_mexico'.",
    "Se dividió ese conteo entre el total de apariciones de ese idioma y se multiplicó por 100 para obtener el porcentaje.",
]


# ==============================================================
# PREGUNTA 3
# ==============================================================
pregunta_3 = "¿Cuál de los cinco géneros principales tiene mejor calificación promedio en IMDb?"

# ---------- Funciones auxiliares ----------
def promedio_imdb_por_genero(lista_filas, genero_buscado):
    suma_calificaciones = 0
    total_con_calificacion = 0
    for fila in lista_filas:
        if fila["genero_1"] == genero_buscado and fila["calificacion_imdb"] is not None:
            suma_calificaciones = suma_calificaciones + fila["calificacion_imdb"]
            total_con_calificacion = total_con_calificacion + 1
    if total_con_calificacion == 0:
        return 0
    promedio = suma_calificaciones / total_con_calificacion
    return round(promedio, 2)


# ---------- Respuesta ----------
def calcular_respuesta_3():
    generos = ["Acción", "Comedia", "Drama", "Crimen", "Animación"]
    mejor_genero = ""
    mejor_promedio = 0
    for genero in generos:
        promedio = promedio_imdb_por_genero(filas, genero)
        if promedio > mejor_promedio:
            mejor_promedio = promedio
            mejor_genero = genero
    return f"{mejor_genero}, con una calificación promedio de {mejor_promedio} sobre 10 en IMDb"

respuesta_3 = calcular_respuesta_3()

# ---------- Gráfica ----------
titulo_grafica_3 = "Calificación promedio en IMDb por género principal"

opciones_grafica_3 = ["Acción", "Comedia", "Drama", "Crimen", "Animación"]

def calcular_valores_grafica_3(opciones):
    valores = []
    for opcion in opciones:
        valor = promedio_imdb_por_genero(filas, opcion)
        valores.append(valor)
    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

# ---------- Cómo se calculó ----------
pasos_3 = [
    "Se seleccionaron los cinco géneros principales de la columna 'genero_1': Acción, Comedia, Drama, Crimen y Animación.",
    "Se filtraron los registros que sí cuentan con calificación en 'calificacion_imdb' (ignorando celdas vacías).",
    "Se calculó el promedio de calificación en IMDb para cada género y se seleccionó el más alto.",
]
