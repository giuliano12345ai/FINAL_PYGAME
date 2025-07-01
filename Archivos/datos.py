respuestas = ("a", "b", "c", "d")
respuestas_correctas = 0
puntaje_acumulado = 0.00   

preguntas_cultura_general = [ 
    {
        "enunciado": "El país con más habitantes del mundo es...",
        "opciones": ["Estados Unidos", "India", "China", "Brasil"],
        "respuesta_correcta": "India",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El planeta conocido como el planeta rojo es...",
        "opciones": ["Venus", "Marte", "Júpiter", "Saturno"],
        "respuesta_correcta": "Marte",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El autor de *Cien años de soledad* es...",
        "opciones": ["Mario Vargas Llosa", "Julio Cortázar", "Gabriel García Márquez", "Isabel Allende"],
        "respuesta_correcta": "Gabriel García Márquez",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El continente en el que se encuentra Egipto es...",
        "opciones": ["Asia", "África", "Europa", "Oceanía"],
        "respuesta_correcta": "África",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El río más largo del mundo es...",
        "opciones": ["Amazonas", "Nilo", "Yangtsé", "Misisipi"],
        "respuesta_correcta": "Amazonas",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El idioma más hablado en el mundo por número de hablantes nativos es...",
        "opciones": ["Inglés", "Hindi", "Español", "Chino mandarín"],
        "respuesta_correcta": "Chino mandarín",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El científico que desarrolló la teoría de la relatividad es...",
        "opciones": ["Isaac Newton", "Galileo Galilei", "Albert Einstein", "Nikola Tesla"],
        "respuesta_correcta": "Albert Einstein",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El instrumento que mide los movimientos sísmicos se llama...",
        "opciones": ["Barómetro", "Telurometro", "Sismógrafo", "Anemómetro"],
        "respuesta_correcta": "Sismógrafo",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El océano más grande del planeta es...",
        "opciones": ["Atlántico", "Pacífico", "Índico", "Ártico"],
        "respuesta_correcta": "Pacífico",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "El país en el que nació el filósofo Sócrates es...",
        "opciones": ["Italia", "Turquía", "Grecia", "Egipto"],
        "respuesta_correcta": "Grecia",
        "categoria": "Cultura general",
        "puntos": 2
    }
]

preguntas_frases_deportivas = [
    {
        "enunciado": "El futbol es la cosa mas importante...",
        "opciones": ["para los hinchas", "de las cosas menos importantes", "en la vida", "despues del amor"],
        "respuesta_correcta": "de las cosas menos importantes",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "Un equipo es tan fuerte como...",
        "opciones": ["su delantero estrella", "su ultimo partido", "su eslabon mas debil", "su motivacion"],
        "respuesta_correcta": "su eslabon mas debil",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "La presion no existe, es solo...",
        "opciones": ["mental", "para los que no entrenan", "fuerza externa", "falta de preparacion"],
        "respuesta_correcta": "falta de preparacion",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "No se gana por ser el mejor, sino por ser...",
        "opciones": ["constante", "disciplinado", "el que nunca se rinde", "el mas inteligente"],
        "respuesta_correcta": "el que nunca se rinde",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "Un campeon se entrena cuando...",
        "opciones": ["todos descansan", "hay motivacion", "el cuerpo no da mas", "es temporada"],
        "respuesta_correcta": "todos descansan",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "La diferencia entre ganar y perder esta en...",
        "opciones": ["el ultimo minuto", "una decision", "los detalles", "el arbitro"],
        "respuesta_correcta": "los detalles",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "El miedo a perder es...",
        "opciones": ["el peor rival", "necesario para competir", "inevitable", "fuerza motivadora"],
        "respuesta_correcta": "el peor rival",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "El talento te da victorias, la actitud te da...",
        "opciones": ["constancia", "campeonatos", "respeto", "disciplina"],
        "respuesta_correcta": "campeonatos",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "Cuando estas cansado, ahi es cuando...",
        "opciones": ["hay que rendirse", "empieza el entrenamiento", "sos mas vulnerable", "el cuerpo te protege"],
        "respuesta_correcta": "empieza el entrenamiento",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "La gloria no se consigue en el estadio, sino en...",
        "opciones": ["el vestuario", "la cancha", "los entrenamientos", "la mente"],
        "respuesta_correcta": "los entrenamientos",
        "categoria": "Frases deportivas",
        "puntos": 2
    }
]

preguntas_frases_populares = [
    {
        "enunciado": "Mas vale pajaro en mano que...",
        "opciones": ["cien en la casa", "dos volando", "uno en el cielo", "ninguno en el aire"],
        "respuesta_correcta": "dos volando",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "El que madruga...",
        "opciones": ["duerme mas", "encuentra oro", "Dios lo ayuda", "trabaja doble"],
        "respuesta_correcta": "Dios lo ayuda",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "A caballo regalado...",
        "opciones": ["se le agradece", "no se le ve el diente", "no se le mira el precio", "se le cuida"],
        "respuesta_correcta": "no se le ve el diente",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "Mas vale tarde que...",
        "opciones": ["nunca", "siempre", "temprano", "mal"],
        "respuesta_correcta": "nunca",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "En casa de herrero...",
        "opciones": ["cuchillo de palo", "martillo de oro", "todo brilla", "falta el fuego"],
        "respuesta_correcta": "cuchillo de palo",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "Al mal tiempo...",
        "opciones": ["buena cara", "mejor quedarse", "paraguas nuevo", "no salir"],
        "respuesta_correcta": "buena cara",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "Ojos que no ven...",
        "opciones": ["corazon que se engana", "mente que inventa", "corazon que no siente", "todo lo imagina"],
        "respuesta_correcta": "corazon que no siente",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "No hay mal que por bien...",
        "opciones": ["se esconda", "te duela", "venga", "no venga"],
        "respuesta_correcta": "no venga",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "Mas sabe el diablo por viejo que por...",
        "opciones": ["sabio", "malo", "mentiroso", "diablo"],
        "respuesta_correcta": "diablo",
        "categoria": "Frases populares",
        "puntos": 2
    },
    {
        "enunciado": "Cria cuervos y te...",
        "opciones": ["cantaran", "alabaran", "sacaran los ojos", "abandonaran"],
        "respuesta_correcta": "sacaran los ojos",
        "categoria": "Frases populares",
        "puntos": 2
    }
]
