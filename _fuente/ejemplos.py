"""
Presupuestos de mudanza de ejemplo (mudanzas.presupuesta.net/ejemplos/...).

Los importes NO se escriben a mano: el generador calcula cada partida (cantidad × precio), la base, el IVA,
el total y los pagos. Partida: (descripción, cantidad, unidad, precio unitario sin IVA).
Empresas, clientes, NIF e IBAN son ficticios y los precios son ilustrativos (cada empresa pone los suyos).
En las respuestas, {BASE} y {TOTAL} se sustituyen por los importes calculados.
"""

EJEMPLOS = [
    {
        "slug": "presupuesto-mudanza-piso-valencia-madrid",
        "corto": "Mudanza nacional de piso",
        "tipo": "Mudanza nacional",
        "title": "Presupuesto de mudanza de un piso de 3 habitaciones: ejemplo",
        "description": "Presupuesto de mudanza de un piso de 3 habitaciones de Valencia a Madrid: transporte, operarios, planta sin ascensor, embalaje, montaje, seguro e IVA.",
        "h1": "Presupuesto de mudanza de un piso de 3 habitaciones, de Valencia a Madrid",
        "entradilla": "Unos 30 m³, un cuarto sin ascensor en origen y 360 km: desde lo que dicta el comercial al salir de la visita hasta el PDF que recibe el cliente.",
        "ruta": "Valencia → Madrid", "volumen": "≈ 30 m³", "iva": 21,
        "problema": [
            "En una mudanza el margen casi nunca se pierde en el camión: se pierde en la hora y media extra por un cuarto sin ascensor, en las cajas que «ya traía el cliente» y no eran suficientes o en el armario que nadie dijo que había que desmontar.",
            "Separar el servicio en partidas deja claro qué incluye el precio y qué no, y evita discutir en la puerta de la casa el día de la mudanza.",
        ],
        "dictado": "Cliente Laura Martín, calle Colón 20, cuarto sin ascensor, Valencia, a calle Alcalá 150, segundo con ascensor, Madrid. Piso de tres habitaciones, unos 30 metros cúbicos. Tres operarios. Desmontar y montar dos armarios y la cama de matrimonio. Cuarenta cajas y material de embalaje. Seguro por valor declarado de 15.000 euros. Para el 14 de marzo.",
        "nota_ia": "La IA ordena el servicio en partidas y te enseña lo que ha supuesto (por ejemplo, las horas de carga por el cuarto sin ascensor) para que lo confirmes o lo cambies.",
        "capitulos": [
            {"titulo": "Transporte", "partidas": [
                ("Camión de 30 m³ con conductor, Valencia – Madrid (360 km), peajes y combustible incluidos.", 1, "servicio", 690),
            ]},
            {"titulo": "Carga y descarga", "partidas": [
                ("Carga en origen y descarga en destino con 3 operarios.", 18, "h", 28),
                ("Recargo por 4.ª planta sin ascensor en origen.", 1, "ud", 120),
            ]},
            {"titulo": "Embalaje y montaje", "partidas": [
                ("Cajas de cartón doble canal de 60 × 40 × 40 cm.", 40, "ud", 2.5),
                ("Film, mantas, papel y protección de muebles.", 1, "lote", 60),
                ("Desmontaje y montaje de armarios y cama de matrimonio.", 3, "ud", 50),
            ]},
            {"titulo": "Seguro", "partidas": [
                ("Seguro de la mudanza por valor declarado de 15.000 €.", 1, "ud", 75),
            ]},
        ],
        "pagos": [("Señal al aceptar", 30), ("El día de la entrega", 70)],
        "empresa": {"nombre": "Mudanzas Ejemplo Levante", "datos": "NIF B00000011 · C/ Ejemplo 1, Valencia", "contacto": "960 000 000 · hola@ejemplo.es", "color": "#1d4ed8", "iniciales": "ML"},
        "numero": "2026-0131", "cliente": "Laura Martín", "servicio": "C/ Colón 20, Valencia → C/ Alcalá 150, Madrid · 14/03",
        "cobrado_pct": 30,
        "revisar": [
            "La planta sin ascensor va como partida propia, no escondida en las horas.",
            "Queda escrito cuántas cajas incluye el precio y cuánto cuesta cada caja extra.",
            "El seguro indica el valor declarado y qué cubre.",
            "La fecha y la franja horaria de carga están en el presupuesto.",
            "Forma de pago (señal y resto) y validez de la oferta, por escrito.",
        ],
        "preguntas": [
            ("¿Cuánto cuesta una mudanza de un piso de 3 habitaciones de Valencia a Madrid?",
             "En este ejemplo sale por {BASE} sin IVA ({TOTAL} con IVA). El precio real depende del volumen, las plantas y el ascensor, los extras y las tarifas de cada empresa: es un ejemplo ilustrativo, no un precio de mercado."),
            ("¿Qué partidas se suelen olvidar en una mudanza?",
             "El recargo por planta sin ascensor, el desmontaje y montaje de muebles, las cajas extra, el permiso para aparcar el camión y el seguro. Ponerlas desde el principio evita discutir el día de la mudanza."),
            ("¿Qué IVA lleva una mudanza nacional?",
             "Por lo general, el 21 % sobre la base. Presupuesta lo desglosa en el PDF."),
        ],
    },
    {
        "slug": "presupuesto-mudanza-local-guardamuebles",
        "corto": "Mudanza local con guardamuebles",
        "tipo": "Mudanza local",
        "title": "Presupuesto de mudanza local con guardamuebles: ejemplo",
        "description": "Ejemplo de presupuesto de mudanza local de un piso de 2 habitaciones en Barcelona con dos meses de guardamuebles, elevador exterior, embalaje y IVA.",
        "h1": "Presupuesto de mudanza local con guardamuebles, partida a partida",
        "entradilla": "Un piso de dos habitaciones en Barcelona que se vacía por obras: guardamuebles durante dos meses, elevador para el sofá y entrega en el mismo piso.",
        "ruta": "Barcelona → guardamuebles → Barcelona", "volumen": "≈ 20 m³", "iva": 21,
        "problema": [
            "En las mudanzas con guardamuebles el error típico es presupuestar solo la ida. Hay dos cargas, dos descargas y unos meses de almacenaje, y si la obra se alarga, el cliente querrá saber cuánto cuesta cada mes extra.",
            "Poner el almacenaje por m³ y por meses, y la vuelta como partida propia, hace el presupuesto fácil de entender y de ampliar.",
        ],
        "dictado": "Cliente Jordi Soler, calle Mallorca 300, Barcelona. Piso de dos habitaciones, unos 20 metros cúbicos. Se vacía por obras: llevar todo a guardamuebles dos meses y devolverlo al mismo piso. El sofá no cabe por la escalera, hace falta elevador. Embalar la cocina y la ropa.",
        "nota_ia": "La IA separa la ida, el almacenaje y la vuelta, y te deja claro el precio por cada mes extra de guardamuebles.",
        "capitulos": [
            {"titulo": "Ida al guardamuebles", "partidas": [
                ("Carga, transporte y descarga en guardamuebles con 2 operarios y furgón de 20 m³.", 6, "h", 55),
                ("Elevador exterior para el sofá.", 1, "servicio", 180),
                ("Embalaje de cocina y ropa: cajas, papel y cajas armario.", 1, "lote", 140),
            ]},
            {"titulo": "Guardamuebles", "partidas": [
                ("Almacenaje en guardamuebles vigilado, por m³ y mes.", 40, "m³·mes", 4),
            ]},
            {"titulo": "Vuelta al piso", "partidas": [
                ("Carga en guardamuebles, transporte y entrega en el piso con 2 operarios.", 6, "h", 55),
                ("Elevador exterior para el sofá.", 1, "servicio", 180),
            ]},
        ],
        "pagos": [("Al aceptar", 50), ("A la entrega en el piso", 50)],
        "empresa": {"nombre": "Trasllats Exemple", "datos": "NIF B00000012 · C/ Exemple 2, Barcelona", "contacto": "930 000 000 · hola@exemple.cat", "color": "#0f766e", "iniciales": "TE"},
        "numero": "2026-0217", "cliente": "Jordi Soler", "servicio": "C/ Mallorca 300, Barcelona · ida, 2 meses de guardamuebles y vuelta",
        "cobrado_pct": 50,
        "revisar": [
            "El guardamuebles va por m³ y por meses: el cliente ve cuánto cuesta cada mes extra.",
            "La ida y la vuelta son partidas separadas.",
            "El elevador está en las dos direcciones, si hace falta en las dos.",
            "Si el cliente prefiere el presupuesto en catalán, tradúcelo antes de enviarlo.",
        ],
        "preguntas": [
            ("¿Cuánto cuesta una mudanza local con dos meses de guardamuebles?",
             "En este ejemplo, {BASE} sin IVA ({TOTAL} con IVA). Es un ejemplo ilustrativo: el precio depende del volumen, del acceso y de las tarifas de cada empresa."),
            ("¿Cómo se presupuesta el guardamuebles?",
             "Lo más claro es por metros cúbicos y por mes, más la carga y descarga de entrada y de salida. Así el cliente entiende cuánto paga si la estancia se alarga."),
            ("¿Puedo enviar este presupuesto en catalán?",
             "Sí. Con Presupuesta traduces el presupuesto terminado al catalán, al valenciano o a otros diez idiomas con un botón: el PDF y el mensaje de WhatsApp."),
        ],
    },
    {
        "slug": "presupuesto-mudanza-oficina",
        "corto": "Mudanza de oficina",
        "tipo": "Mudanza de oficina",
        "title": "Presupuesto de mudanza de oficina: ejemplo con partidas",
        "description": "Ejemplo de presupuesto de mudanza de una oficina de 15 puestos en Bilbao en fin de semana: embalaje de archivo, equipos informáticos, mobiliario y montaje.",
        "h1": "Presupuesto de mudanza de oficina de 15 puestos, en fin de semana",
        "entradilla": "Una oficina que no puede parar: se embala el viernes, se mueve el sábado y el lunes cada persona tiene su puesto montado.",
        "ruta": "Bilbao → Bilbao", "volumen": "15 puestos", "iva": 21,
        "problema": [
            "En una mudanza de oficina el cliente no compra camiones: compra que el lunes todo funcione. Si el presupuesto no separa el embalaje del archivo, los equipos y el montaje de puestos, es fácil quedarse corto.",
            "Presupuestar por puestos y por partidas permite comparar con otras ofertas y ajustar si la empresa cambia el número de puestos.",
        ],
        "dictado": "Empresa Ejemplo Consultores, de Gran Vía 50 a Alameda Urquijo 30, Bilbao. Quince puestos con mesa, silla y cajonera, dos armarios de archivo, una sala de reuniones y los equipos informáticos. Embalaje el viernes por la tarde, mudanza el sábado. Etiquetado por puesto y montaje.",
        "nota_ia": "La IA ordena el trabajo por fases (embalaje, traslado, montaje) y te enseña las horas que ha supuesto para cada una.",
        "capitulos": [
            {"titulo": "Embalaje", "partidas": [
                ("Embalaje del archivo en cajas archivadoras con etiquetado por puesto.", 60, "caja", 3.5),
                ("Embalaje y protección de equipos informáticos (pantallas y torres).", 15, "puesto", 12),
            ]},
            {"titulo": "Traslado", "partidas": [
                ("Desmontaje, carga, transporte y descarga del mobiliario con 4 operarios y camión de 40 m³.", 32, "h", 30),
                ("Recargo por trabajo en sábado.", 1, "ud", 150),
            ]},
            {"titulo": "Montaje", "partidas": [
                ("Montaje de puestos de trabajo y colocación según plano.", 15, "puesto", 25),
                ("Montaje de la sala de reuniones y de los armarios de archivo.", 1, "ud", 120),
            ]},
        ],
        "pagos": [("Al aceptar", 40), ("Al terminar el montaje", 60)],
        "empresa": {"nombre": "Mudanzas Ejemplo Norte", "datos": "NIF B00000013 · C/ Ejemplo 3, Bilbao", "contacto": "944 000 000 · hola@ejemplo.eus", "color": "#b45309", "iniciales": "MN"},
        "numero": "2026-0305", "cliente": "Ejemplo Consultores, S. L.", "servicio": "Gran Vía 50 → Alameda Urquijo 30, Bilbao · sábado",
        "cobrado_pct": 40,
        "revisar": [
            "El embalaje, el traslado y el montaje van en capítulos separados.",
            "El recargo por fin de semana está a la vista.",
            "El etiquetado por puesto está incluido y explicado.",
            "Indica si la desconexión y conexión de los equipos la hace el cliente o vosotros.",
        ],
        "preguntas": [
            ("¿Cuánto cuesta una mudanza de oficina de 15 puestos?",
             "En este ejemplo, {BASE} sin IVA ({TOTAL} con IVA). Es ilustrativo: depende del archivo, del mobiliario, del acceso y de si se trabaja en fin de semana."),
            ("¿Cómo se presupuesta una mudanza de oficina?",
             "Por fases (embalaje, traslado y montaje) y, cuando se puede, por puesto de trabajo. Así la empresa compara ofertas y ajusta si cambia el número de puestos."),
            ("¿Qué IVA lleva una mudanza de oficina?",
             "El 21 %, y la empresa cliente normalmente pedirá factura a su nombre con su CIF."),
        ],
    },
    {
        "slug": "presupuesto-mudanza-internacional-aleman",
        "corto": "Mudanza internacional en alemán",
        "tipo": "Mudanza internacional",
        "title": "Presupuesto de mudanza internacional traducido al alemán: ejemplo",
        "description": "Ejemplo de presupuesto de mudanza internacional de Málaga a Múnich para un cliente alemán: grupaje, embalaje, seguro y PDF traducido al alemán.",
        "h1": "Presupuesto de mudanza internacional de Málaga a Múnich, traducido al alemán",
        "entradilla": "Un cliente alemán que vuelve a su país: unos 15 m³ en grupaje y un presupuesto que entiende a la primera porque le llega en alemán.",
        "ruta": "Málaga → Múnich", "volumen": "≈ 15 m³", "iva": 21,
        "problema": [
            "Con clientes extranjeros, muchas veces el presupuesto que gana no es el más barato: es el que el cliente entiende. Un PDF en un idioma que no domina genera dudas, preguntas y retrasos, y otra empresa se adelanta.",
            "Hacer el presupuesto en castellano, como siempre, y traducirlo con un botón al idioma del cliente es la forma más rápida de que lo acepte.",
        ],
        "dictado": "Cliente Thomas Müller, urbanización Ejemplo, Marbella, a Múnich. Unos quince metros cúbicos, en grupaje. Embalaje completo, cajas y protección de muebles. Seguro por 20.000 euros. Entrega en tres o cuatro semanas. Traducir al alemán.",
        "nota_ia": "El presupuesto se hace en castellano y, cuando está repasado, se traduce al alemán con un botón: el PDF y el mensaje de WhatsApp. Los precios no cambian.",
        "idioma_cliente": "alemán",
        "capitulos": [
            {"titulo": "Embalaje y carga", "partidas": [
                ("Embalaje completo con cajas, papel, film y mantas.", 1, "lote", 380),
                ("Carga en origen con 2 operarios.", 8, "h", 28),
            ]},
            {"titulo": "Transporte internacional", "partidas": [
                ("Transporte en grupaje Málaga – Múnich, por m³.", 15, "m³", 95),
                ("Descarga y entrega en domicilio en Múnich.", 1, "servicio", 320),
            ]},
            {"titulo": "Seguro", "partidas": [
                ("Seguro de transporte por valor declarado de 20.000 €.", 1, "ud", 160),
            ]},
        ],
        "pagos": [("Señal al aceptar", 40), ("Antes de la carga", 60)],
        "empresa": {"nombre": "Mudanzas Ejemplo Costa del Sol", "datos": "NIF B00000014 · C/ Ejemplo 4, Málaga", "contacto": "951 000 000 · hello@ejemplo.es", "color": "#7c3aed", "iniciales": "MC"},
        "numero": "2026-0412", "cliente": "Thomas Müller", "servicio": "Marbella (Málaga) → München (Deutschland)",
        "cobrado_pct": 40,
        "revisar": [
            "El plazo de entrega del grupaje está por escrito.",
            "El seguro indica el valor declarado.",
            "Repasa el presupuesto en castellano antes de traducirlo: la traducción respeta tus precios y cantidades.",
            "Consulta con tu asesoría el IVA de las mudanzas internacionales si tienes dudas.",
        ],
        "preguntas": [
            ("¿Cuánto cuesta una mudanza de Málaga a Alemania?",
             "En este ejemplo, {BASE} sin IVA ({TOTAL} con IVA) para unos 15 m³ en grupaje. Es ilustrativo: depende del volumen, del plazo y de las tarifas de cada empresa."),
            ("¿Cómo envío un presupuesto de mudanza en alemán o en inglés?",
             "Con Presupuesta haces el presupuesto en castellano y, cuando está terminado, lo traduces con un botón al alemán, al inglés o a otros diez idiomas. Se traducen el PDF y el mensaje de WhatsApp."),
            ("¿Qué IVA lleva una mudanza internacional?",
             "Depende del destino y del tipo de cliente, así que conviene confirmarlo con tu asesoría. En el ejemplo se aplica el 21 %."),
        ],
    },
]
