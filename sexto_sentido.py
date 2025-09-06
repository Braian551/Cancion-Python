import time

# Colores ANSI
BLANCO = "\033[37m"
ROJO = "\033[91m"
VERDE = "\033[32m"
AMARILLO = "\033[93m"
AZUL = "\033[34m"
MAGENTA = "\033[95m"
CYAN = "\033[36m"
RESET = "\033[0m"
NEGRITA = "\033[1m"
NARANJA = "\033[38;5;208m"
ROSA = "\033[38;5;205m"
TURQUESA = "\033[38;5;45m"
LILA = "\033[38;5;141m"
VERDE_CLARO = "\033[38;5;120m"

def limpiar_pantalla():
    """Limpia la pantalla de la terminal"""
    print("\033[2J\033[H", end="")

def escribir_texto(texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final, efecto=None):
    """Escribe texto con animación y efectos especiales"""
    tiempo_de_espera_por_letra = tiempo_total_por_texto / len(texto)
    
    # Aplicar efecto si se especifica
    if efecto == "negrita":
        print(f"{NEGRITA}{color}", end="")
    elif efecto == "parpadeo":
        print(f"\033[5m{color}", end="")
    else:
        print(color, end="")
    
    # Escribir letra por letra
    for letra in texto:
        time.sleep(tiempo_de_espera_por_letra)
        print(letra, end="", flush=True)
    
    # Restablecer formato
    print(RESET, end="")
        
    if salto_de_linea:
        print()
        
    if tiempo_de_espera_final:
        time.sleep(tiempo_de_espera_final)

# Letra de la canción "Sexto Sentido" con tiempos y colores
letra_sexto_sentido = [
    ("Ey", 0.5, AMARILLO, True, 0.3),
    ("Yo, yo", 0.7, AMARILLO, True, 0.2),
    ("Yo, yo, ja, ja", 1.0, AMARILLO, True, 0.5),
    ("No tengo que mencionar tu nombre para que sepas quién eres", 3.5, VERDE, True, 0.4),
    ("The motherfucking RACCA en el micro, ja", 2.8, ROJO, True, 0.3),
    ("La última generación", 1.5, AZUL, True, 0.4),
    ("Yo", 0.5, AMARILLO, True, 0.5),
    ("Nena, me siento perdido", 2.0, ROSA, True, 0.3),
    ("Tengo una brújula que me lleva directo a encontrarte", 3.5, TURQUESA, True, 0.4),
    ("En tu voz un arrullo sonido", 2.5, LILA, True, 0.3),
    ("Cora-corazón, te lo pido, ¿me dejarás amarte?", 3.5, MAGENTA, True, 0.5),
    ("Tu nombre, mi sexto sentido", 2.5, NARANJA, True, 0.4),
    ("Mujer, ¿qué has hecho? Me dejaste viendo todo nublao", 3.5, ROJO, True, 0.3),
    ("Hasta ahora creo que nunca he querido", 2.8, VERDE_CLARO, True, 0.3),
    ("Contigo me di cuenta en verdad qué es estar enamorao (yo, yo, yo)", 4.5, CYAN, True, 0.6),
    ("El karma me estaba jodiendo y, de repente, llegaste", 3.5, AMARILLO, True, 0.3),
    ("Te miré y solo pensé en cómo podría acercarme", 3.5, BLANCO, True, 0.3),
    ("Al final, no soy muy bueno en esto como pa enamorarte", 3.5, ROSA, True, 0.3),
    ("Pero quiero saber tu nombre y dónde puedo encontrarte", 3.5, TURQUESA, True, 0.4),
    ("Vivo muy cerca y es raro no haberte visto por aquí", 3.5, VERDE, True, 0.3),
    ("Dime, ¿qué estás haciendo? Nena, cuéntame de ti", 3.5, LILA, True, 0.3),
    ("¿Cuáles son tus pasatiempos? Dime, ¿qué te hace feliz?", 3.5, MAGENTA, True, 0.3),
    ("Entendí tu humor cuando un chiste mío te hizo reír", 3.5, NARANJA, True, 0.4),
    ("De mí no hay mucho que hablar, tengo sueños y un rumbo fijo", 3.5, AZUL, True, 0.3),
    ("Algunas cicatrices y un criterio no muy prolijo", 3.5, ROJO, True, 0.3),
    ("Me gusta salir de noche y trabajar pa mi disco", 3.5, VERDE_CLARO, True, 0.3),
    ("Me gané todo lo que tengo, aunque nunca fui muy listo", 3.5, CYAN, True, 0.4),
    ("Pero no hablemos de mí, quiero saber si estás libre", 3.5, AMARILLO, True, 0.3),
    ("Podríamos salir un día a platicar, si te sirve", 3.5, ROSA, True, 0.3),
    ("Salir a patinar y caminar en el parque", 3.0, TURQUESA, True, 0.3),
    ("No soy muy bueno en casi nada, pero puedo enseñarte (ja, ja)", 4.0, VERDE, True, 0.5),
    ("Nena, me siento perdido", 2.0, MAGENTA, True, 0.3),
    ("Tengo una brújula que me lleva directo a encontrarte", 3.5, LILA, True, 0.3),
    ("En tu voz un arrullo sonido", 2.5, NARANJA, True, 0.3),
    ("Cora-corazón, te lo pido, ¿me dejarás amarte?", 3.5, ROJO, True, 0.4),
    ("Tu nombre, mi sexto sentido", 2.5, VERDE_CLARO, True, 0.3),
    ("Mujer, ¿qué has hecho? Me dejaste viendo todo nublao", 3.5, AZUL, True, 0.3),
    ("Hasta ahora creo que nunca he querido", 2.8, CYAN, True, 0.3),
    ("Contigo me di cuenta en verdad qué es estar enamorao", 3.5, AMARILLO, True, 0.5),
    ("Corro a ver mi celular cuando escucho un mensaje", 3.5, ROSA, True, 0.3),
    ("Pensando que será uno tuyo", 2.5, TURQUESA, True, 0.3),
    ("Cuento los días en ocho para verte", 3.0, VERDE, True, 0.3),
    ("No me importa si es tan solo un segundo", 3.0, MAGENTA, True, 0.3),
    ("Puede que pasen los días, los meses, los años", 3.5, LILA, True, 0.3),
    ("Pero en esa fila me incluyo", 2.5, NARANJA, True, 0.3),
    ("No puedo evitar sonrojarme", 2.5, ROJO, True, 0.3),
    ("Si pienso en que tan cerca estamos de coincidir tú y yo", 4.0, VERDE_CLARO, True, 0.4),
    ("Eres tan linda como un suspiro del mar", 3.5, AZUL, True, 0.3),
    ("En tus ojos se halla la luz de mi oscuridad", 3.5, CYAN, True, 0.3),
    ("Tú eres el lado opuesto de mi imán", 3.0, AMARILLO, True, 0.3),
    ("¿Dónde estabas, girl? ¿Dónde estabas, girl?", 3.5, ROSA, True, 0.4),
    ("Eres tan linda como un suspiro de mar", 3.5, TURQUESA, True, 0.3),
    ("En tus ojos se halla la luz de mi oscuridad", 3.5, VERDE, True, 0.3),
    ("Eres el lado opuesto de mi imán", 3.0, MAGENTA, True, 0.3),
    ("¿Dónde estabas, girl? ¿Dónde estabas, girl?", 3.5, LILA, True, 0.4),
    ("Dame tu mano y corramos tan rápido", 3.5, NARANJA, True, 0.3),
    ("Que los problemas jamás nos alcancen", 3.0, ROJO, True, 0.3),
    ("Y que si uno nos toma por sorpresa", 3.5, VERDE_CLARO, True, 0.3),
    ("Vayamo a la pieza y no le demos chance", 3.5, AZUL, True, 0.3),
    ("Quiero recorrer el mundo a tu lado", 3.5, CYAN, True, 0.3),
    ("Y explorar cada fondo hasta nuestro alcance", 3.5, AMARILLO, True, 0.3),
    ("Quiero decir que te quiero", 2.5, ROSA, True, 0.3),
    ("Y lo único que quiero en este momento es besarte", 4.0, TURQUESA, True, 0.5),
    ("Nena, me siento perdido", 2.0, VERDE, True, 0.3),
    ("Tengo una brújula que me lleva directo a encontrarte", 3.5, MAGENTA, True, 0.3),
    ("En tu voz un arrullo sonido", 2.5, LILA, True, 0.3),
    ("Cora-corazón, te lo pido, ¿me dejarás amarte?", 3.5, NARANJA, True, 0.4),
    ("Tu nombre, mi sexto sentido", 2.5, ROJO, True, 0.3),
    ("Mujer, ¿qué has hecho? Me dejaste viendo todo nublao", 3.5, VERDE_CLARO, True, 0.3),
    ("Hasta ahora creo que nunca he querido", 2.8, AZUL, True, 0.3),
    ("Contigo me di cuenta en verdad qué es estar enamorao", 3.5, CYAN, True, 1.0),
]

def main():
    """Función principal del programa"""
    limpiar_pantalla()
    
    # Mostrar título de la canción
    print(f"{NEGRITA}{ROSA}🎵 Sexto Sentido - RACCA 🎵{RESET}\n")
    time.sleep(1)
    
    # Reproducir la canción
    for texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final in letra_sexto_sentido:
        escribir_texto(texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final)
    
    # Mensaje final
    print(f"\n{NEGRITA}{VERDE}¡Canción completada! 🎶{RESET}\n")

if __name__ == "__main__":
    main()