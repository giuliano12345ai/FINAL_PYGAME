# en general
respuestas = ("a", "b", "c", "d")

# en juego
respuestas_correctas = 0
puntaje_acumulado = 0.00   

# para el jugador
total_respuestas_correctas = 0
total_puntaje_acumulado = 0
total_de_veces_jugadas = 0
total_aciertos = 0
total_errores = 0
puntaje_max = 0
porcentaje_winrate = (total_aciertos * total_de_veces_jugadas) / 100 
ultimo_puntaje = 0

ruta_archivo = "Preguntas_y_Respuestas/Archivos/archivos.json"


preguntas_cultura_general = [
    {
        "enunciado": "el pais con mas habitantes del mundo es...",
        "opciones": ["Estados Unidos", "India", "China", "Brasil"],
        "respuesta_correcta": "India",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "el planeta conocido como el planeta rojo es...",
        "opciones": ["Venus", "Marte", "Jupiter", "Saturno"],
        "respuesta_correcta": "Marte",
        "categoria": "Cultura general",
        "puntos": 1
    },
    {
        "enunciado": "quien escribio Cien anos de soledad es...",
        "opciones": ["Mario Vargas Llosa", "Julio Cortazar", "Gabriel Garcia Marquez", "Isabel Allende"],
        "respuesta_correcta": "Gabriel Garcia Marquez",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "el continente en el que esta Egipto es...",
        "opciones": ["Asia", "Africa", "Europa", "Oceania"],
        "respuesta_correcta": "Africa",
        "categoria": "Cultura general",
        "puntos": 1
    },
    {
        "enunciado": "el rio mas largo del mundo es...",
        "opciones": ["Amazonas", "Nilo", "Yangtse", "Misisipi"],
        "respuesta_correcta": "Nilo",
        "categoria": "Cultura general",
        "puntos": 3
    },
    {
        "enunciado": "el idioma mas hablado en el mundo por numero de hablantes nativos es...",
        "opciones": ["Ingles", "Hindi", "Espanol", "Chino mandarin"],
        "respuesta_correcta": "Chino mandarin",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "el cientifico que desarrollo la teoria de la relatividad es...",
        "opciones": ["Isaac Newton", "Galileo Galilei", "Albert Einstein", "Nikola Tesla"],
        "respuesta_correcta": "Albert Einstein",
        "categoria": "Cultura general",
        "puntos": 1
    },
    {
        "enunciado": "el instrumento que mide los movimientos sismicos es...",
        "opciones": ["Barometro", "Telurometro", "Sismografo", "Anemometro"],
        "respuesta_correcta": "Sismografo",
        "categoria": "Cultura general",
        "puntos": 3
    },
    {
        "enunciado": "el oceano mas grande del planeta es...",
        "opciones": ["Atlantico", "Pacifico", "Indico", "Artico"],
        "respuesta_correcta": "Pacifico",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "el pais en el que nacio el filosofo Socrates es...",
        "opciones": ["Italia", "Turquia", "Grecia", "Egipto"],
        "respuesta_correcta": "Grecia",
        "categoria": "Cultura general",
        "puntos": 2
    },  
    {
        "enunciado": "¿En qué país se originaron los Juegos Olímpicos?",
        "opciones": ["Italia", "Grecia", "Egipto", "Francia"],
        "respuesta_correcta": "Grecia",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿Quién pintó “La última cena”?",
        "opciones": ["Miguel Ángel", "Rafael", "Leonardo da Vinci", "Caravaggio"],
        "respuesta_correcta": "Leonardo da Vinci",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿En qué año llegó el hombre a la Luna?",
        "opciones": ["1965", "1969", "1972", "1959"],
        "respuesta_correcta": "1969",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿Cuál es el país más grande del mundo en superficie?",
        "opciones": ["Canadá", "China", "Rusia", "Estados Unidos"],
        "respuesta_correcta": "Rusia",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿Cuál es la capital de Japón?",
        "opciones": ["Osaka", "Kioto", "Tokio", "Hiroshima"],
        "respuesta_correcta": "Tokio",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿Qué continente no tiene desiertos?",
        "opciones": ["Europa", "Oceanía", "América", "Asia"],
        "respuesta_correcta": "Europa",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿Cuántos planetas tiene el sistema solar?",
        "opciones": ["7", "8", "9", "10"],
        "respuesta_correcta": "8",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿Quién fue el primer presidente de los Estados Unidos?",
        "opciones": ["Abraham Lincoln", "George Washington", "Thomas Jefferson", "John Adams"],
        "respuesta_correcta": "George Washington",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿En qué ciudad se encuentra la Torre Eiffel?",
        "opciones": ["Londres", "Madrid", "París", "Roma"],
        "respuesta_correcta": "París",
        "categoria": "Cultura general",
        "puntos": 2
    },
    {
        "enunciado": "¿Cuál es la capital de Australia?",
        "opciones": ["Sídney", "Melbourne", "Canberra", "Brisbane"],
        "respuesta_correcta": "Canberra",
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
    },
    {
        "enunciado": "La famosa frase 'Yo no salgo a empatar un partido' fue dicha por...",
        "opciones": ["Carlos Bilardo", "Diego Maradona", "César Luis Menotti", "Lionel Scaloni"],
        "respuesta_correcta": "Carlos Bilardo",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "'El fútbol es la cosa más importante de las cosas menos importantes' es una frase de...",
        "opciones": ["Arrigo Sacchi", "Pep Guardiola", "Johan Cruyff", "José Mourinho"],
        "respuesta_correcta": "Arrigo Sacchi",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "'La pelota no se mancha' fue una frase célebre de...",
        "opciones": ["Pelé", "Lionel Messi", "Diego Maradona", "Ronaldinho"],
        "respuesta_correcta": "Diego Maradona",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "'Prefiero perder un partido por goleada y no por cobardía' fue dicho por...",
        "opciones": ["Marcelo Bielsa", "Pep Guardiola", "Carlo Ancelotti", "Luis Enrique"],
        "respuesta_correcta": "Marcelo Bielsa",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "'Ganar no es lo más importante, es lo único' es una frase atribuida a...",
        "opciones": ["Zinedine Zidane", "Vince Lombardi", "Sir Alex Ferguson", "Luis Aragonés"],
        "respuesta_correcta": "Vince Lombardi",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "'Jugamos como nunca, perdimos como siempre' se usa comúnmente para referirse a...",
        "opciones": ["Brasil", "Argentina", "México", "Colombia"],
        "respuesta_correcta": "México",
        "categoria": "Frases deportivas",
        "puntos": 1
    },
    {
        "enunciado": "'El fútbol es un deporte que inventaron los ingleses y en el que siempre ganan los alemanes' fue dicha por...",
        "opciones": ["Gary Lineker", "David Beckham", "Franz Beckenbauer", "Bobby Charlton"],
        "respuesta_correcta": "Gary Lineker",
        "categoria": "Frases deportivas",
        "puntos": 3
    },
    {
        "enunciado": "'No hay nada más lindo que la sonrisa de un hincha' fue dicha por...",
        "opciones": ["Lionel Messi", "Carlos Tévez", "Paulo Dybala", "Ángel Di María"],
        "respuesta_correcta": "Carlos Tévez",
        "categoria": "Frases deportivas",
        "puntos": 1
    },
    {
        "enunciado": "'Con trabajo y humildad se logran grandes cosas' fue una frase repetida por...",
        "opciones": ["Lionel Messi", "Marcelo Gallardo", "Lionel Scaloni", "Javier Mascherano"],
        "respuesta_correcta": "Lionel Scaloni",
        "categoria": "Frases deportivas",
        "puntos": 2
    },
    {
        "enunciado": "'El fútbol es dinámica de lo impensado' fue una frase de...",
        "opciones": ["Víctor Hugo Morales", "Osvaldo Zubeldía", "Dante Panzeri", "Ángel Labruna"],
        "respuesta_correcta": "Dante Panzeri",
        "categoria": "Frases deportivas",
        "puntos": 3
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
    },
    {
        "enunciado": "'No por mucho madrugar...' se completa con...",
        "opciones": ["se amanece más temprano", "alcanza el éxito", "sale el sol", "se duerme mejor"],
        "respuesta_correcta": "amanece más temprano",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "'Camarón que se duerme...' termina con...",
        "opciones": ["pierde el rumbo", "se lo come el tiburón", "se lo lleva la corriente", "no gana la marea"],
        "respuesta_correcta": "se lo lleva la corriente",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "'A enemigo que huye...' se completa con...",
        "opciones": ["puente de plata", "ni agua", "mala cara", "espalda firme"],
        "respuesta_correcta": "puente de plata",
        "categoria": "Frases populares",
        "puntos": 2
    },
    {
        "enunciado": "'El que ríe último...' se completa con...",
        "opciones": ["ríe mejor", "gana siempre", "llora menos", "pierde el miedo"],
        "respuesta_correcta": "ríe mejor",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "'Haz bien y...' se completa con...",
        "opciones": ["no mires a quién", "Dios te ayudará", "recibirás bien", "serás feliz"],
        "respuesta_correcta": "no mires a quién",
        "categoria": "Frases populares",
        "puntos": 1
    },
    {
        "enunciado": "'Cuando el río suena...' se completa con...",
        "opciones": ["es porque piedras trae", "es señal de tormenta", "alguien se ahoga", "corre el agua"],
        "respuesta_correcta": "es porque piedras trae",
        "categoria": "Frases populares",
        "puntos": 2
    },
    {
        "enunciado": "'Dime con quién andas y...' se completa con...",
        "opciones": ["te diré si te conviene", "te evitaré", "te juzgaré", "te diré quién eres"],
        "respuesta_correcta": "te diré quién eres",
        "categoria": "Frases populares",
        "puntos": 2
    },
    {
        "enunciado": "El que mucho abarca...",
        "opciones": ["nada aprieta", "todo lo consigue", "se cansa", "poco aprende"],
        "respuesta_correcta": "nada aprieta",
        "categoria": "Frases populares",
        "puntos": 2
    },
    {
        "enunciado": "A palabras necias...",
        "opciones": ["oídos sordos", "respuestas sabias", "paciencia", "buen juicio"],
        "respuesta_correcta": "oídos sordos",
        "categoria": "Frases populares",
        "puntos": 2
    },
    {
        "enunciado": "Perro que ladra...",
        "opciones": ["no muerde", "es molesto", "llama la atención", "anda suelto"],
        "respuesta_correcta": "no muerde",
        "categoria": "Frases populares",
        "puntos": 1
    }
]

