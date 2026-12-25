"""Contenido de las páginas satélite: calculadora de m³, guías, plantilla, comparativa y traducción.

En los textos, {REGISTRO}, {P}, {M}, {D}, {N}, {IDIOMAS} y {EJ_*} los rellena el generador.
Solo se dice lo que es cierto hoy: las frases que dependen de una función del panel se añaden en generar.py
según FUNCIONES (textos.py).
"""

# ---------------------------------------------------------------- Calculadora de metros cúbicos
# Volúmenes medios orientativos en m³ (mueble montado o embalado). Cada empresa puede ajustarlos.
CATALOGO = [
    ("Salón y comedor", [
        ("sofa3", "Sofá de 3 plazas", 2.0), ("sofa2", "Sofá de 2 plazas", 1.5), ("sillon", "Sillón", 0.8),
        ("mesa_comedor", "Mesa de comedor", 1.0), ("silla", "Silla", 0.2), ("aparador", "Aparador o mueble bajo", 1.2),
        ("mueble_tv", "Mueble de TV", 0.8), ("tv", "Televisor", 0.3), ("estanteria", "Estantería o librería", 1.0),
        ("mesa_centro", "Mesa de centro", 0.3), ("alfombra", "Alfombra enrollada", 0.2),
    ]),
    ("Dormitorios", [
        ("cama_doble", "Cama de matrimonio con colchón", 2.0), ("cama_indiv", "Cama individual con colchón", 1.2),
        ("armario2", "Armario de 2 puertas", 1.5), ("armario4", "Armario de 3 o 4 puertas", 2.5),
        ("comoda", "Cómoda", 0.8), ("mesita", "Mesita de noche", 0.2), ("escritorio", "Escritorio", 0.8),
        ("cuna", "Cuna", 0.6),
    ]),
    ("Cocina y baño", [
        ("frigorifico", "Frigorífico", 1.0), ("frigo_americano", "Frigorífico americano", 1.6), ("lavadora", "Lavadora", 0.5),
        ("secadora", "Secadora", 0.5), ("lavavajillas", "Lavavajillas", 0.5), ("microondas", "Microondas u horno pequeño", 0.1),
        ("mesa_cocina", "Mesa de cocina", 0.6), ("taburete", "Taburete o silla de cocina", 0.15),
    ]),
    ("Cajas y bultos", [
        ("caja", "Caja estándar (60 × 40 × 40 cm)", 0.1), ("caja_libros", "Caja de libros (40 × 30 × 30 cm)", 0.04),
        ("caja_armario", "Caja armario para ropa colgada", 0.4), ("maleta", "Maleta", 0.15),
    ]),
    ("Terraza, trastero y otros", [
        ("bicicleta", "Bicicleta", 0.5), ("mesa_terraza", "Mesa de terraza", 0.6), ("silla_terraza", "Silla de terraza", 0.15),
        ("barbacoa", "Barbacoa", 0.5), ("estanteria_metal", "Estantería metálica de trastero", 0.5),
        ("piano", "Piano vertical", 1.5),
    ]),
]
VEHICULOS = [
    (12, "Furgoneta grande (hasta unos 12 m³)"), (20, "Camión pequeño (unos 20 m³)"),
    (30, "Camión mediano (unos 30 m³)"), (45, "Camión grande (unos 45 m³)"),
    (99999, "Más de un camión, o un tráiler"),
]
PLANTILLAS = [
    ("Estudio", {"sofa2": 1, "mesa_comedor": 1, "silla": 2, "mueble_tv": 1, "tv": 1, "cama_doble": 1, "armario2": 1, "mesita": 1,
                 "frigorifico": 1, "lavadora": 1, "microondas": 1, "caja": 15, "maleta": 2}),
    ("Piso de 1 habitación", {"sofa3": 1, "mesa_comedor": 1, "silla": 4, "mueble_tv": 1, "tv": 1, "estanteria": 1, "cama_doble": 1,
                              "armario2": 1, "comoda": 1, "mesita": 2, "frigorifico": 1, "lavadora": 1, "microondas": 1, "caja": 25, "maleta": 2}),
    ("Piso de 2 habitaciones", {"sofa3": 1, "sillon": 1, "mesa_comedor": 1, "silla": 4, "aparador": 1, "mueble_tv": 1, "tv": 1, "estanteria": 1,
                                "cama_doble": 1, "cama_indiv": 1, "armario4": 1, "armario2": 1, "comoda": 1, "mesita": 3,
                                "frigorifico": 1, "lavadora": 1, "lavavajillas": 1, "microondas": 1, "caja": 35, "maleta": 3}),
    ("Piso de 3 habitaciones", {"sofa3": 1, "sofa2": 1, "mesa_comedor": 1, "silla": 6, "aparador": 1, "mueble_tv": 1, "tv": 2, "estanteria": 2,
                                "mesa_centro": 1, "cama_doble": 1, "cama_indiv": 2, "armario4": 2, "armario2": 1, "comoda": 2, "mesita": 4,
                                "escritorio": 1, "frigorifico": 1, "lavadora": 1, "secadora": 1, "lavavajillas": 1, "microondas": 1,
                                "mesa_cocina": 1, "caja": 45, "caja_libros": 10, "maleta": 4, "bicicleta": 1}),
    ("Casa de 4 habitaciones", {"sofa3": 2, "sillon": 2, "mesa_comedor": 1, "silla": 8, "aparador": 2, "mueble_tv": 1, "tv": 3, "estanteria": 3,
                                "mesa_centro": 1, "alfombra": 2, "cama_doble": 2, "cama_indiv": 2, "armario4": 3, "armario2": 1, "comoda": 2,
                                "mesita": 6, "escritorio": 2, "frigorifico": 1, "lavadora": 1, "secadora": 1, "lavavajillas": 1, "microondas": 1,
                                "mesa_cocina": 1, "taburete": 2, "caja": 65, "caja_libros": 15, "caja_armario": 3, "maleta": 5, "bicicleta": 2,
                                "mesa_terraza": 1, "silla_terraza": 4, "barbacoa": 1, "estanteria_metal": 2}),
]

PREGUNTAS_CALCULADORA = [
    ("¿Cómo se calculan los metros cúbicos de una mudanza?",
     "Se suma el volumen de cada mueble, electrodoméstico y caja. Esta calculadora usa volúmenes medios orientativos de cada mueble montado o embalado y añade un margen del 10 % por los huecos que quedan al cargar el camión."),
    ("¿Cuántos metros cúbicos tiene un piso de 3 habitaciones?",
     "Con el inventario típico de esta calculadora, un piso de 3 habitaciones sale por unos {M3_3HAB} m³, pero varía mucho según los muebles y las cajas de cada casa. Lo fiable es hacer el inventario en la visita."),
    ("¿Qué camión necesito para mi mudanza?",
     "Como referencia: una furgoneta grande carga unos 12 m³, un camión pequeño unos 20 m³, uno mediano unos 30 m³ y uno grande unos 45 m³. La calculadora te sugiere el vehículo según el volumen con margen."),
    ("¿Los datos que pongo se guardan?",
     "No. El cálculo se hace en tu navegador y no se envía a ningún sitio. Si quieres guardarlo, usa «Copiar inventario» y pégalo en tu presupuesto o en un mensaje."),
    ("¿Puedo usar la calculadora para dar precio a un cliente?",
     "Te sirve para estimar el volumen y el vehículo. El precio depende además de la distancia, los operarios, las horas, las plantas y los extras: lo tienes explicado en la guía de cómo calcular el precio de una mudanza."),
]

# ---------------------------------------------------------------- Guía: cómo calcular el precio de una mudanza
GUIA_PRECIO = {
    "archivo": "como-calcular-precio-mudanza.html",
    "chip": "Guía",
    "title": "Cómo calcular el precio de una mudanza: guía para empresas",
    "description": "Cómo calcular el precio de una mudanza paso a paso: m³, distancia, operarios y horas, plantas, materiales, extras e IVA, con un ejemplo con números.",
    "h1": "Cómo calcular el precio de una mudanza, paso a paso",
    "entradilla": "Resumen rápido: precio de una mudanza = transporte + mano de obra (operarios × horas) + materiales + extras (elevador, guardamuebles, seguro, montaje) + IVA del 21 %. El volumen en m³ decide el camión; el acceso y la distancia deciden las horas.",
    "publicado": "2026-12-24",
    "cuerpo": """
<section class="tarjeta" aria-labelledby="g-formula">
  <h2 id="g-formula">La fórmula</h2>
  <p class="formula">Precio = <b>transporte</b> + <b>operarios × horas × precio/hora</b> + <b>materiales</b> + <b>extras</b> + <b>IVA</b></p>
  <p>Casi todas las empresas de mudanzas trabajan con una de estas tres formas de cobrar, o con una mezcla:</p>
  <div class="tabla-desliza" tabindex="0" role="region" aria-label="Formas de cobrar una mudanza">
    <table class="tabla-comparativa"><thead><tr><th scope="col">Forma de cobrar</th><th scope="col">Cuándo encaja</th><th scope="col">Riesgo</th></tr></thead><tbody>
      <tr><th scope="row">Por horas (operarios × horas + vehículo)</th><td>Mudanzas locales, dentro de la misma ciudad</td><td>El cliente no sabe el precio final hasta que se termina</td></tr>
      <tr><th scope="row">Por metros cúbicos</th><td>Mudanzas nacionales e internacionales, grupajes</td><td>Si el inventario está mal hecho, el volumen real es otro</td></tr>
      <tr><th scope="row">Precio cerrado</th><td>Cuando has visto la casa y lo tienes claro</td><td>Si te quedas corto con las horas, lo pagas tú</td></tr>
    </tbody></table>
  </div>
</section>

<section aria-labelledby="g-1">
  <h2 id="g-1">1. Calcula el volumen en metros cúbicos</h2>
  <p>El volumen decide el tamaño del camión y si hace falta más de un viaje. Se calcula sumando lo que ocupa cada mueble, electrodoméstico y caja, más un margen por los huecos que quedan al cargar.</p>
  <p>Hazlo en la visita, habitación por habitación, y no te olvides del trastero, la terraza y lo que hay dentro de los armarios (que se convierte en cajas). Puedes usar gratis la <a href="calculadora-metros-cubicos-mudanza.html">calculadora de metros cúbicos para mudanzas</a>.</p>
</section>

<section aria-labelledby="g-2">
  <h2 id="g-2">2. Calcula el transporte</h2>
  <p>En una mudanza local el transporte suele ir dentro de las horas. En una mudanza nacional se cobra por kilómetro, por metro cúbico o como un servicio cerrado, e incluye combustible, peajes, dietas del conductor si hay que dormir fuera y la vuelta en vacío del camión si no hay carga de retorno.</p>
  <p>En las mudanzas internacionales es habitual el grupaje: compartir camión con otras mudanzas y cobrar por m³, a cambio de un plazo de entrega más largo.</p>
</section>

<section aria-labelledby="g-3">
  <h2 id="g-3">3. Calcula la mano de obra: operarios × horas</h2>
  <p>Es la partida en la que más dinero se pierde. Las horas dependen de:</p>
  <ul class="lista-revisar">
    <li><span>El volumen y el número de bultos.</span></li>
    <li><span>Las plantas y el ascensor en origen y en destino (y si el ascensor admite muebles).</span></li>
    <li><span>La distancia del camión a la puerta: calles peatonales, sin aparcamiento o con permiso municipal.</span></li>
    <li><span>Los muebles que hay que desmontar y volver a montar.</span></li>
    <li><span>Si el cliente embala o embaláis vosotros.</span></li>
  </ul>
  <p>Si cobras un precio cerrado, pon el recargo por planta sin ascensor como partida propia: el cliente lo entiende y no parece un precio inflado.</p>
</section>

<section aria-labelledby="g-4">
  <h2 id="g-4">4. Suma los materiales</h2>
  <p>Cajas, cajas de libros, cajas armario, film, mantas, papel y protecciones. Pon por escrito cuántas cajas incluye el precio y cuánto cuesta cada caja extra: es la discusión más típica del día de la mudanza.</p>
</section>

<section aria-labelledby="g-5">
  <h2 id="g-5">5. Añade los extras</h2>
  <ul class="lista-revisar">
    <li><span><b>Elevador o grúa exterior</b>, cuando un mueble no cabe por la escalera o el ascensor.</span></li>
    <li><span><b>Guardamuebles</b>, mejor por m³ y por mes, para que el cliente vea cuánto cuesta cada mes extra.</span></li>
    <li><span><b>Seguro</b> por valor declarado, indicando qué cubre.</span></li>
    <li><span><b>Permiso de reserva de espacio</b> para el camión, si el ayuntamiento lo exige.</span></li>
    <li><span><b>Trabajo en fin de semana o festivo</b>, y piezas delicadas (pianos, obras de arte, cajas fuertes).</span></li>
  </ul>
</section>

<section aria-labelledby="g-6">
  <h2 id="g-6">6. No te olvides de tus costes fijos ni del IVA</h2>
  <p>El precio por hora tiene que cubrir sueldos y seguridad social, amortización y seguro de los vehículos, el local o el guardamuebles, la gestoría y tu margen. Si solo cuentas el combustible y el sueldo del día, estás trabajando a pérdidas sin saberlo.</p>
  <p>Por último, el IVA: por lo general, el 21 % sobre la base. En mudanzas internacionales puede haber casos distintos según el destino y el cliente, así que conviene confirmarlo con tu asesoría.</p>
</section>

<section class="tarjeta bloque-aviso" aria-labelledby="g-ejemplo">
  <h2 id="g-ejemplo">Un ejemplo con números</h2>
  <p>En el <a href="ejemplos/{EJ_SLUG}.html">ejemplo de mudanza de un piso de 3 habitaciones de Valencia a Madrid</a> (unos 30 m³, cuarto sin ascensor, 360 km), las partidas quedan así (si buscas rangos de mercado, mira <a href="/cuanto-cuesta-una-mudanza.html">cuánto cuesta una mudanza en España</a>):</p>
  {EJ_RESUMEN}
  <p class="aviso-ejemplo">Precios ilustrativos: cada empresa pone los suyos.</p>
</section>
""",
    "preguntas": [
        ("¿Cómo se calcula el precio de una mudanza?",
         "Se suman el transporte, la mano de obra (operarios por horas por precio por hora), los materiales de embalaje y los extras (elevador, guardamuebles, seguro, montaje), y se añade el IVA, normalmente del 21 %. El volumen en metros cúbicos decide el camión y el acceso a la vivienda decide buena parte de las horas."),
        ("¿Es mejor cobrar una mudanza por horas o por metros cúbicos?",
         "Por horas encaja en mudanzas locales; por metros cúbicos, en nacionales, internacionales y grupajes. Si has visto la casa, un precio cerrado con las partidas desglosadas suele ser lo que más tranquiliza al cliente."),
        ("¿Cuánto se cobra por planta sin ascensor?",
         "Cada empresa tiene su tarifa. Lo importante es ponerlo como partida propia, por planta y en origen y destino, para que el cliente entienda por qué cambia el precio."),
        ("¿Qué IVA lleva una mudanza?",
         "Por lo general, el 21 %. En mudanzas internacionales puede variar según el destino y el tipo de cliente: confírmalo con tu asesoría."),
        ("¿Cómo hago el presupuesto más rápido?",
         "Con Presupuesta dictas el servicio con el móvil al salir de la visita y la IA lo ordena en partidas con cantidades y precios; lo repasas, lo traduces si hace falta y envías el PDF. Las altas desde esta web pagan {P} + IVA al mes durante {M} meses."),
    ],
}


# ---------------------------------------------------------------- Guía: cuánto cuesta una mudanza (intención de cliente final)
# Rangos ORIENTATIVOS con IVA. Revísalos con precios reales del sector antes de publicar y actualiza HOY en generar.py.
PRECIOS_RANGOS = [
    # (vivienda, local, nacional ~500 km)
    ("Estudio", "250 – 450 €", "600 – 1.000 €"),
    ("Piso de 1 habitación", "350 – 600 €", "800 – 1.300 €"),
    ("Piso de 2 habitaciones", "500 – 900 €", "1.100 – 1.900 €"),
    ("Piso de 3 habitaciones", "700 – 1.300 €", "1.500 – 2.600 €"),
    ("Casa de 4 habitaciones", "1.100 – 2.000 €", "2.300 – 3.800 €"),
]

CUANTO_CUESTA = {
    "archivo": "cuanto-cuesta-una-mudanza.html",
    "chip": "Precios",
    "title": "¿Cuánto cuesta una mudanza en España? Precios orientativos",
    "description": "Cuánto cuesta una mudanza en España según la vivienda y la distancia: precios orientativos con IVA, precio por hora, extras y qué sube el precio.",
    "h1": "¿Cuánto cuesta una mudanza en España?",
    "entradilla": "Resumen rápido: una mudanza local de un piso de 2 habitaciones suele costar entre 500 y 900 € con IVA, y una de 3 habitaciones a unos 500 km, entre 1.500 y 2.600 €. Lo que más cambia el precio es el volumen (m³), la distancia, las plantas sin ascensor y los extras como embalaje, montaje o guardamuebles.",
    "publicado": "2026-12-24",
    "cuerpo": """
<section class="tarjeta" aria-labelledby="c-tabla">
  <h2 id="c-tabla">Precio de una mudanza según la vivienda</h2>
  <p>Precios orientativos con IVA del 21 %, con carga, transporte y descarga, para un acceso normal (ascensor o primera planta) y sin extras:</p>
  <div class="tabla-desliza" tabindex="0" role="region" aria-labelledby="c-tabla">
    <table class="tabla-comparativa"><thead><tr><th scope="col">Vivienda</th><th scope="col">Volumen aproximado</th><th scope="col">Mudanza local</th><th scope="col">Nacional (unos 500 km)</th></tr></thead><tbody>{FILAS_PRECIOS}</tbody></table>
  </div>
  <p class="aviso-ejemplo">Rangos orientativos elaborados por Presupuesta para que te hagas una idea; no son una tarifa. Cada empresa tiene sus precios y cada casa es distinta: pide siempre un presupuesto cerrado y por escrito.</p>
</section>

<section aria-labelledby="c-hora">
  <h2 id="c-hora">Precio por hora de una mudanza</h2>
  <p>En las mudanzas dentro de la misma ciudad es habitual cobrar por horas, con un mínimo de 2 o 3 horas:</p>
  <div class="tabla-desliza" tabindex="0" role="region" aria-labelledby="c-hora">
    <table class="tabla-comparativa"><thead><tr><th scope="col">Equipo</th><th scope="col">Precio orientativo por hora (con IVA)</th></tr></thead><tbody>
      <tr><td>Furgoneta grande y 2 operarios</td><td>50 – 80 €/h</td></tr>
      <tr><td>Camión mediano y 3 operarios</td><td>80 – 120 €/h</td></tr>
      <tr><td>Operario extra</td><td>20 – 35 €/h</td></tr>
    </tbody></table>
  </div>
</section>

<section aria-labelledby="c-extras">
  <h2 id="c-extras">Cuánto cuestan los extras</h2>
  <div class="tabla-desliza" tabindex="0" role="region" aria-labelledby="c-extras">
    <table class="tabla-comparativa"><thead><tr><th scope="col">Extra</th><th scope="col">Precio orientativo (con IVA)</th></tr></thead><tbody>
      <tr><td>Embalaje completo (cajas, film, mantas y mano de obra)</td><td>150 – 500 €, según la casa</td></tr>
      <tr><td>Desmontaje y montaje de un armario</td><td>30 – 70 € por armario</td></tr>
      <tr><td>Planta sin ascensor</td><td>Recargo de 20 – 60 € por planta</td></tr>
      <tr><td>Elevador o grúa exterior</td><td>150 – 400 € por servicio</td></tr>
      <tr><td>Guardamuebles</td><td>15 – 35 € por m³ al mes</td></tr>
      <tr><td>Piano vertical</td><td>150 – 400 €</td></tr>
    </tbody></table>
  </div>
</section>

<section aria-labelledby="c-sube">
  <h2 id="c-sube">Qué hace que una mudanza cueste más</h2>
  <ul class="lista-revisar">
    <li><span><b>El volumen.</b> Más metros cúbicos significan un camión más grande, más operarios o más de un viaje. Calcúlalo gratis con la <a href="/calculadora-metros-cubicos-mudanza.html">calculadora de metros cúbicos</a>.</span></li>
    <li><span><b>La distancia.</b> En las nacionales cuentan los kilómetros, los peajes, las dietas del conductor y la vuelta del camión.</span></li>
    <li><span><b>El acceso.</b> Plantas sin ascensor, calles estrechas o sin aparcamiento y permisos municipales para reservar el espacio.</span></li>
    <li><span><b>La fecha.</b> Fines de semana, final de mes y verano son más caros porque hay más demanda.</span></li>
    <li><span><b>Los servicios.</b> Embalar, desmontar y montar muebles, guardamuebles, seguro o piezas delicadas.</span></li>
  </ul>
  <p>Para ahorrar: embala tú lo que puedas, deja los muebles desmontados, elige un día entre semana a mitad de mes y pide presupuesto a varias empresas con el mismo inventario.</p>
</section>

<section aria-labelledby="c-ejemplo">
  <h2 id="c-ejemplo">Un ejemplo real, partida a partida</h2>
  <p>Mira el <a href="/ejemplos/presupuesto-mudanza-piso-valencia-madrid.html">presupuesto de mudanza de un piso de 3 habitaciones de Valencia a Madrid</a>, con transporte, operarios, planta sin ascensor, embalaje y montaje, o el resto de <a href="/ejemplos/">ejemplos de presupuestos de mudanza</a>.</p>
</section>

<section aria-labelledby="c-pedir">
  <h2 id="c-pedir">Qué debe incluir el presupuesto que te den</h2>
  <p>Fecha y direcciones de origen y destino, inventario o volumen, partidas con su precio, IVA, qué cubre el seguro, forma de pago, validez y condiciones de cancelación. Desconfía del precio que te dan por teléfono sin ver la casa ni saber qué hay que mover. Tienes la lista completa en la <a href="/plantilla-presupuesto-mudanza.html">plantilla de presupuesto de mudanza</a>.</p>
</section>

<section class="tarjeta bloque-aviso" aria-labelledby="c-empresa">
  <h2 id="c-empresa">¿Tienes una empresa de mudanzas?</h2>
  <p>Mira <a href="/como-calcular-precio-mudanza.html">cómo calcular el precio de una mudanza</a> paso a paso. Con Presupuesta dictas el servicio al salir de la visita y en un minuto tienes el presupuesto por partidas en PDF, traducido al idioma del cliente si hace falta.</p>
</section>
""",
    "preguntas": [
        ("¿Cuánto cuesta una mudanza de un piso de 2 habitaciones?",
         "Como orientación, entre 500 y 900 € con IVA si es dentro de la misma ciudad y entre 1.100 y 1.900 € si son unos 500 km. Depende del volumen, del acceso y de los extras."),
        ("¿Cuánto cuesta una mudanza de un piso de 3 habitaciones?",
         "Como orientación, entre 700 y 1.300 € con IVA en local y entre 1.500 y 2.600 € a unos 500 km, con un volumen de unos 30 a 35 m³."),
        ("¿Cuánto cobra una empresa de mudanzas por hora?",
         "Como orientación, entre 50 y 80 € la hora una furgoneta con 2 operarios y entre 80 y 120 € un camión con 3 operarios, con IVA y normalmente con un mínimo de horas."),
        ("¿Qué IVA lleva una mudanza?",
         "Por lo general, el 21 %. Comprueba si el precio que te dan lo incluye o es más IVA."),
        ("¿Cuándo es más barato hacer una mudanza?",
         "Entre semana, a mitad de mes y fuera del verano, porque hay menos demanda. Embalar tú mismo y dejar los muebles desmontados también baja el precio."),
    ],
}

# ---------------------------------------------------------------- Plantilla de presupuesto de mudanza
PLANTILLA = {
    "archivo": "plantilla-presupuesto-mudanza.html",
    "chip": "Plantilla",
    "title": "Plantilla de presupuesto de mudanza en Excel y PDF, gratis",
    "description": "Descarga gratis la plantilla de presupuesto de mudanza en Excel: inventario con m³, partidas, IVA y señal calculados. También para guardar en PDF.",
    "h1": "Plantilla de presupuesto de mudanza en Excel y PDF",
    "entradilla": "Un buen presupuesto de mudanza responde a todo lo que el cliente va a preguntar: qué se mueve, de dónde a dónde, cuándo, qué incluye el precio y qué no. Descarga la plantilla en Excel, con los m³, el IVA y la señal ya calculados, o rellena la versión en PDF. Sin registro.",
    "publicado": "2026-12-24",
    "cuerpo": """
<section class="tarjeta bloque-aviso" aria-labelledby="p-excel">
  <h2 id="p-excel">Descargar la plantilla en Excel</h2>
  <p>Tiene dos hojas. En «Inventario m³» pones cuántos muebles y cajas hay y sale el volumen con un 10 % de margen. En «Presupuesto» pones cantidades y precios, y calcula la base, el IVA, el total y la señal.</p>
  <p style="margin-top:18px"><a href="/descargas/plantilla-presupuesto-mudanza.xlsx" class="btn btn-principal" download>Descargar Excel gratis</a></p>
  <p style="margin-top:12px">Sin registro. Sirve para Excel, Google Sheets y Numbers.</p>
</section>

<section class="tarjeta" aria-labelledby="p-lista">
  <h2 id="p-lista">Lo que debe llevar un presupuesto de mudanza</h2>
  <ul class="lista-revisar">
    <li><span><b>Tus datos:</b> nombre o razón social, NIF, dirección, teléfono, email y logo.</span></li>
    <li><span><b>Datos del cliente</b> y forma de contacto.</span></li>
    <li><span><b>Origen y destino:</b> dirección, planta, si hay ascensor y si el camión puede aparcar cerca.</span></li>
    <li><span><b>Fecha</b> y franja horaria de carga y de entrega.</span></li>
    <li><span><b>Inventario o volumen</b> en m³, y qué muebles se desmontan y montan.</span></li>
    <li><span><b>Partidas con precio:</b> transporte, operarios y horas, materiales, extras (elevador, guardamuebles, permisos).</span></li>
    <li><span><b>Qué no incluye</b> el precio (por ejemplo, embalar el contenido de los armarios, o cajas extra).</span></li>
    <li><span><b>Seguro:</b> valor declarado y qué cubre.</span></li>
    <li><span><b>Base imponible, IVA</b> (normalmente 21 %) y total.</span></li>
    <li><span><b>Forma de pago</b> (señal y resto), IBAN y <b>validez</b> de la oferta.</span></li>
    <li><span><b>Condiciones</b>: cancelación o cambio de fecha, objetos excluidos (dinero, joyas, documentos) y plazo para reclamar daños.</span></li>
    <li><span>Espacio para el <b>conforme del cliente</b>, con firma y fecha.</span></li>
  </ul>
  <p>En España, el contrato de mudanza está regulado en la Ley 15/2009, del contrato de transporte terrestre de mercancías, que le dedica un capítulo propio. Revisa con tu asesoría las condiciones que te afectan.</p>
</section>

<section aria-labelledby="p-plantilla">
  <h2 id="p-plantilla">Plantilla para imprimir o guardar en PDF</h2>
  <p style="margin-bottom:18px">Pulsa «Imprimir o guardar en PDF», rellénala a mano o escríbela en el ordenador antes de imprimir: los campos se pueden editar.</p>
  <div class="pdf-maqueta plantilla-editable" id="plantilla" style="--pdf-color:#C2410C" contenteditable="true" spellcheck="false" aria-label="Plantilla de presupuesto de mudanza editable">
    <div class="pdf-cab">
      <div class="pdf-emisor"><span class="pdf-logo" style="display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800">LOGO</span><div><strong>Nombre de tu empresa</strong><small>NIF · Dirección<br>Teléfono · Email</small></div></div>
      <div class="pdf-num"><small>PRESUPUESTO DE MUDANZA</small><b>Nº 2027-0001</b><small>Fecha __/__/____ · Válido hasta __/__/____</small></div>
    </div>
    <h4>Cliente</h4>
    <p>Nombre · Teléfono · Email</p>
    <h4>Servicio</h4>
    <p>Origen: dirección · planta __ · ascensor sí / no<br>Destino: dirección · planta __ · ascensor sí / no<br>Fecha de carga: __/__/____ · Fecha de entrega: __/__/____ · Volumen aproximado: ___ m³</p>
    <h4>Partidas</h4>
    <div class="pdf-lin"><span>1. Transporte (vehículo, km, peajes)</span><span>____ €</span></div>
    <div class="pdf-lin"><span>2. Carga y descarga (__ operarios × __ h)</span><span>____ €</span></div>
    <div class="pdf-lin"><span>3. Recargo por plantas sin ascensor</span><span>____ €</span></div>
    <div class="pdf-lin"><span>4. Embalaje y materiales (__ cajas, film, mantas)</span><span>____ €</span></div>
    <div class="pdf-lin"><span>5. Desmontaje y montaje de muebles</span><span>____ €</span></div>
    <div class="pdf-lin"><span>6. Extras (elevador, guardamuebles, permisos)</span><span>____ €</span></div>
    <div class="pdf-lin"><span>7. Seguro por valor declarado de ____ €</span><span>____ €</span></div>
    <div class="pdf-lin"><span>Base imponible</span><span>____ €</span></div>
    <div class="pdf-lin"><span>IVA 21 %</span><span>____ €</span></div>
    <div class="pdf-tot"><span>TOTAL</span><span>____ €</span></div>
    <div class="pdf-pago"><small>FORMA DE PAGO · Transferencia a ES__ ____ ____ ____ ____ ____</small>Señal al aceptar (__ %) y resto el día de la entrega.</div>
    <h4>No incluye</h4>
    <p>Embalaje del contenido de armarios y cajones (salvo que se indique), cajas extra a ___ € la unidad, permisos no indicados.</p>
    <h4>Condiciones</h4>
    <p>Cambios de fecha y cancelación: ____. No se transportan dinero, joyas ni documentos. Plazo para comunicar daños: ____.</p>
    <div class="pdf-firma"><div>Conforme del cliente · firma y fecha</div><div>Nombre de tu empresa</div></div>
  </div>
  <p style="margin-top:16px"><button type="button" class="btn btn-secundario" onclick="window.print()">Imprimir o guardar en PDF</button></p>
</section>

<section class="tarjeta bloque-aviso" aria-labelledby="p-rapido">
  <h2 id="p-rapido">Sin plantilla: dictado y listo</h2>
  <p>Con Presupuesta no rellenas plantillas: dictas el servicio con el móvil al salir de la visita, la IA lo ordena en partidas, lo repasas y descargas el PDF con tu logo, NIF, IBAN, IVA y numeración automática. Si el cliente es extranjero, lo traduces con un botón a {N} idiomas.</p>
  <p style="margin-top:18px"><a href="{REGISTRO}" class="btn btn-principal">Empezar por {P} al mes</a></p>
</section>
""",
    "preguntas": [
        ("¿Qué debe incluir un presupuesto de mudanza?",
         "Tus datos y los del cliente, el origen y el destino con planta y ascensor, la fecha, el inventario o el volumen, las partidas con precio (transporte, operarios y horas, materiales y extras), lo que no incluye, el seguro, la base, el IVA y el total, la forma de pago, la validez y las condiciones de cancelación y reclamación."),
        ("¿Hay una plantilla de presupuesto de mudanza gratis?",
         "Sí. En esta página puedes descargarla en Excel, con el inventario en m³ y el IVA calculados, o rellenarla en el navegador y guardarla en PDF. No hace falta registrarse."),
        ("¿Qué ley regula el contrato de mudanza en España?",
         "La Ley 15/2009, del contrato de transporte terrestre de mercancías, dedica un capítulo propio al contrato de mudanza. Para casos concretos, consulta con tu asesoría."),
        ("¿Cuánto tiempo debe ser válido un presupuesto de mudanza?",
         "Lo decides tú; lo habitual es entre 15 y 30 días. Ponlo siempre por escrito, sobre todo si los precios del combustible o la temporada pueden cambiarlo."),
    ],
}

# ---------------------------------------------------------------- Comparativa de programas
COMPARATIVA = {
    "archivo": "programas-presupuestos-mudanzas.html",
    "chip": "Comparativa",
    "title": "Software para empresas de mudanzas: precios y comparativa",
    "description": "Programas para empresas de mudanzas comparados: MoveSuite, Movanta, FastMove, ANCASA y Presupuesta. Precios, m³, presupuestos y para quién es cada uno.",
    "h1": "Software para empresas de mudanzas: precios y comparativa 2027",
    "entradilla": "Hay programas desde 0 € al mes. Si presupuestas por m³ y llevas calendario y equipos, elige uno específico de mudanzas. Si quieres dictar el presupuesto y mandarlo en el idioma del cliente, mira Presupuesta. Aquí tienes los precios de cada uno.",
    "publicado": "2026-12-24",
    "preguntas": [
        ("¿Cuánto cuesta un programa para empresas de mudanzas?",
         "Desde 0 € con límites. A 25 de diciembre de 2026, MoveSuite publica un plan gratis de 300 presupuestos al año y uno de 49 € + IVA al mes; Movanta, 34,99 € al mes con IVA; FastMove, desde 49 € + IVA al mes pagando 12 meses. Presupuesta Mudanzas cuesta {P} + IVA al mes durante {M} meses y luego {D} + IVA."),
        ("¿Hay algún programa de mudanzas gratis?",
         "Sí. MoveSuite tiene un plan gratis con 300 presupuestos al año y Movanta uno para probar con 7 mudanzas en total. También puedes descargar gratis nuestra plantilla de Excel."),
        ("¿Cuál es el mejor programa para hacer presupuestos de mudanzas?",
         "Depende de lo que necesites. Para sacar el presupuesto rápido, desde el móvil y en el idioma del cliente, una herramienta con IA y dictado por voz como Presupuesta. Para gestionar flota, rutas y almacén, un programa de gestión específico para mudanzas. Para facturar y llevar la contabilidad, un programa de facturación."),
        ("¿Hay alguna app para hacer presupuestos de mudanzas desde el móvil?",
         "Sí. Presupuesta funciona en el navegador del móvil (iPhone y Android) sin instalar nada: dictas el servicio, la IA lo ordena en partidas y descargas el PDF para mandarlo por WhatsApp. Las altas desde mudanzas.presupuesta.net pagan {P} + IVA al mes durante {M} meses."),
        ("¿Se pueden hacer presupuestos de mudanzas con inteligencia artificial?",
         "Sí. La IA puede convertir la descripción del servicio en partidas con cantidades y precios orientativos. Lo importante es repasarlas: en Presupuesta los precios son una base que ajustas tú, Presupuesta aprende tus precios y los importes e IVA los calcula la aplicación al céntimo."),
        ("¿Puedo enviar el presupuesto de mudanza en inglés o en alemán?",
         "Con Presupuesta, sí: traduces el presupuesto terminado con un botón a {IDIOMAS}. Se traducen el PDF y el mensaje de WhatsApp."),
        ("¿Presupuesta hace facturas?",
         "Te las deja preparadas en borrador: sale del presupuesto aceptado en un clic y se lo mandas a tu gestoría por email. La factura oficial la emite tu gestoría o tu programa de facturación."),
    ],
}

# ---------------------------------------------------------------- Traducir el presupuesto
TRADUCIR = {
    "archivo": "presupuesto-mudanza-en-ingles-aleman-idiomas.html",
    "chip": "Clientes extranjeros",
    "title": "Presupuesto de mudanza en inglés, alemán y otros idiomas",
    "description": "Cómo enviar un presupuesto de mudanza en inglés, alemán, francés, polaco, catalán o valenciano: tradúcelo con un botón, en PDF y por WhatsApp.",
    "h1": "Presupuesto de mudanza en inglés, alemán y otros {N} idiomas",
    "entradilla": "Haz el presupuesto en castellano, como siempre, y cuando esté repasado tradúcelo con un botón al idioma de tu cliente: el PDF y el mensaje de WhatsApp. Tus precios y cantidades no cambian.",
    "publicado": "2026-12-24",
    "cuerpo": """
<section class="tarjeta bloque-aviso" aria-labelledby="t-por-que">
  <h2 id="t-por-que">Por qué importa el idioma</h2>
  <p>En la costa, en las islas y en las mudanzas internacionales, muchos clientes no leen bien el castellano. Si recibe tres presupuestos y solo entiende uno, lo normal es que se quede con ese. Y en Cataluña, la Comunitat Valenciana y las Illes Balears hay clientes, empresas y administraciones que prefieren el presupuesto en catalán o en valenciano.</p>
</section>

<section aria-labelledby="t-como">
  <h2 id="t-como">Cómo se hace con Presupuesta</h2>
  <ol class="pasos-lista">
    <li><b>Haz el presupuesto</b> en castellano: dictándolo o escribiéndolo.</li>
    <li><b>Repásalo</b>: partidas, cantidades, precios e IVA.</li>
    <li><b>Pulsa traducir</b> y elige el idioma del cliente.</li>
    <li><b>Envíalo</b>: descarga el PDF traducido o mándalo por WhatsApp con el mensaje también traducido.</li>
  </ol>
  <p>La traducción no se hace sola: la pides tú cuando el presupuesto está terminado, para que nunca traduzcas un borrador.</p>
</section>

<section aria-labelledby="t-idiomas">
  <h2 id="t-idiomas">Idiomas disponibles</h2>
  <ul class="idiomas-lista">{IDIOMAS_CHIPS}</ul>
</section>

<section aria-labelledby="t-vocabulario">
  <h2 id="t-vocabulario">Vocabulario básico de mudanzas en otros idiomas</h2>
  <p style="margin-bottom:14px">Para que reconozcas las palabras clave cuando el cliente te escriba:</p>
  <div class="tabla-desliza" tabindex="0" role="region" aria-labelledby="t-vocabulario">
    <table class="tabla-comparativa"><thead><tr><th scope="col">Castellano</th><th scope="col">Mudanza</th><th scope="col">Presupuesto</th><th scope="col">Guardamuebles</th><th scope="col">Embalaje</th></tr></thead><tbody>
      <tr><th scope="row">Inglés</th><td>removal / move</td><td>quote</td><td>storage</td><td>packing</td></tr>
      <tr><th scope="row">Alemán</th><td>Umzug</td><td>Kostenvoranschlag / Angebot</td><td>Möbellager</td><td>Verpackung</td></tr>
      <tr><th scope="row">Francés</th><td>déménagement</td><td>devis</td><td>garde-meubles</td><td>emballage</td></tr>
      <tr><th scope="row">Neerlandés</th><td>verhuizing</td><td>offerte</td><td>opslag</td><td>verpakking</td></tr>
      <tr><th scope="row">Polaco</th><td>przeprowadzka</td><td>wycena</td><td>przechowalnia mebli</td><td>pakowanie</td></tr>
      <tr><th scope="row">Rumano</th><td>mutare</td><td>ofertă de preț</td><td>depozitare</td><td>ambalare</td></tr>
      <tr><th scope="row">Italiano</th><td>trasloco</td><td>preventivo</td><td>deposito mobili</td><td>imballaggio</td></tr>
      <tr><th scope="row">Portugués</th><td>mudança</td><td>orçamento</td><td>guarda-móveis</td><td>embalagem</td></tr>
      <tr><th scope="row">Catalán y valenciano</th><td>mudança</td><td>pressupost</td><td>guardamobles</td><td>embalatge</td></tr>
    </tbody></table>
  </div>
</section>

<section class="tarjeta" aria-labelledby="t-ejemplo">
  <h2 id="t-ejemplo">Un ejemplo real de presupuesto</h2>
  <p>Mira el <a href="ejemplos/presupuesto-mudanza-internacional-aleman.html">ejemplo de mudanza internacional de Málaga a Múnich para un cliente alemán</a>, con sus partidas, el IVA y la forma de pago.</p>
  <p style="margin-top:18px"><a href="{REGISTRO}" class="btn btn-principal">Empezar por {P} al mes</a></p>
</section>
""",
    "preguntas": [
        ("¿Cómo envío un presupuesto de mudanza en inglés?",
         "Con Presupuesta haces el presupuesto en castellano y, cuando está terminado, pulsas traducir y eliges inglés. Se traducen el PDF y el mensaje de WhatsApp; tus precios y cantidades no cambian."),
        ("¿A qué idiomas se puede traducir el presupuesto?",
         "A {IDIOMAS}."),
        ("¿Se puede hacer el presupuesto de mudanza en catalán o en valenciano?",
         "Sí. Son dos opciones distintas: puedes traducir el presupuesto al catalán o al valenciano. El panel de Presupuesta, de momento, está en castellano."),
        ("¿La traducción cambia los precios?",
         "No. Se traducen los textos del presupuesto; las cantidades, los precios, el IVA y los totales son los mismos."),
        ("¿Se traduce el email?",
         "Presupuesta no envía presupuestos por email: se traducen el PDF (que puedes adjuntar en tu correo) y el mensaje de WhatsApp."),
    ],
}
