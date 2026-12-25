"""Ajustes de la web de Presupuesta Mudanzas: funciones activas, reseñas, medición, datos legales y páginas legales.

Cambia lo que necesites aquí y vuelve a ejecutar:  python3 _fuente/generar.py
"""

# ---------------------------------------------------------------- Funciones del panel
# La web SOLO anuncia lo que está a True. Pon a True cada función cuando esté funcionando de verdad
# en panel.presupuesta.net para usuarios de mudanzas (revisado en la app, no solo en el código).
# Así ni Google, ni ChatGPT, ni un cliente leen en la web algo que el panel no hace.
FUNCIONES = {
    # Ya existen hoy (revisión del código del 24/12/2026)
    "dictado": True,          # dictado por voz → partidas con IA
    "traduccion": True,       # traducir el presupuesto terminado (PDF y mensaje de WhatsApp) a 12 idiomas
    "pdf": True,              # PDF con logo, NIF, IBAN e IVA
    "mis_precios": True,      # «Mis precios»: aprende tus precios
    "editar_ia": True,        # editar el presupuesto pidiéndoselo a la IA
    "cobros": True,           # clientes, estados y control de cobros
    "facturas": True,         # borrador de factura desde el presupuesto o un cobro, y envío a la gestoría (no emite la oficial)
    # Pendientes de implementar en el panel (fase 2 del prompt de mudanzas)
    "inventario_m3": False,   # calculadora de m³ por inventario de muebles dentro del panel
    "distancia_km": False,    # origen, destino y km
    "plantas": False,         # plantas y ascensor con recargo
    "elevador": False,        # elevador o grúa exterior
    "embalaje": False,        # embalaje y materiales
    "montaje": False,         # desmontaje y montaje de muebles
    "guardamuebles": False,   # guardamuebles por m³ y tiempo
    "seguro": False,          # seguro de la mudanza
    "operarios": False,       # operarios, horas y camiones
    "ia_mudanzas": False,     # IA y dictado entrenados para mudanzas (rellena origen, destino, m³…)
}

# Idiomas a los que el panel traduce el presupuesto terminado (comprobado en el código).
IDIOMAS_TRADUCCION = ["catalán", "valenciano", "gallego", "euskera", "inglés", "alemán", "francés",
                      "italiano", "portugués", "neerlandés", "polaco", "rumano"]

# ---------------------------------------------------------------- Oferta
OFERTA = {
    "precio": 1.00,          # € + IVA al mes durante los primeros meses
    "meses": 6,
    "despues": 24.90,        # € + IVA al mes a partir del mes 7 (mismo precio que Presupuesta)
}

# ---------------------------------------------------------------- Reseñas de Google
# Copia aquí las reseñas reales del perfil de Google de Presupuesta, tal cual (sin retocar el texto).
# Si la lista está vacía, la sección de reseñas no aparece.
# No se marcan con datos estructurados a propósito: Google no permite marcar reseñas copiadas de otra web
# (su ficha) y puede penalizarlo. Se muestran con enlace al perfil, que es lo que da confianza.
RESENAS_GOOGLE = {
    "url": "https://www.google.com/maps?cid=11402745401333784484",  # ficha de Google de Presupuesta
    "nota": "",     # nota media tal cual la muestra Google, p. ej. "5,0". Vacía = no se enseña
    "total": 0,     # número total de reseñas de la ficha
    "resenas": [
        {"autor": "alex dediu", "estrellas": 5, "fecha": "diciembre de 2026", "texto": "Llevo tiempo usando Presupuesta para gestionar clientes y elaborar presupuestos de construcción y la experiencia está siendo muy positiva. Resulta práctica, clara y ayuda a tenerlo todo bien organizado."},
        {"autor": "Dennis Lp", "estrellas": 5, "fecha": "diciembre de 2026", "texto": "Excelente para la gestión de clientes y realización de presupuestos de obras, muy recomendable"},
        {"autor": "Marcos DG", "estrellas": 5, "fecha": "diciembre de 2026", "texto": "muy profesionales y me han ayudado a gestionar clientes y presupuestos 10/10"},
    ],
}

# ---------------------------------------------------------------- Persona y datos legales
FUNDADOR = {"nombre": "Javier", "completo": "Javier Merlín Benito", "linkedin": "https://www.linkedin.com/in/javiermerlinbenito/", "foto": ""}
DESDE, PROFESIONALES = "2025", "más de 100"

TITULAR = {
    "nombre": "PENDIENTE: nombre y apellidos o razón social",
    "nif": "PENDIENTE: NIF/CIF",
    "domicilio": "PENDIENTE: dirección completa, 48260 Ermua (Bizkaia)",
    "email": "asistente@presupuesta.net",
    "email_privacidad": "privacidad@presupuesta.net",
    "telefono": "+34 623 81 09 68",
}

REDES: list[str] = [
    "https://www.instagram.com/presupuesta.app/",
    "https://www.facebook.com/presupuesta.app",
    "https://www.tiktok.com/@presupuesta.app1",
]

# ---------------------------------------------------------------- Medición y anuncios
# Se cargan SOLO si el visitante acepta las cookies (Consent Mode v2 de Google, en site.js).
# google_tag: uno o varios ID separados por espacios, p. ej. "G-XXXXXXX AW-123456789".
# conversion_*: etiqueta de conversión de Google Ads ("AW-123456789/AbCdEf"); vacío = no se envía.
# meta_pixel: ID del píxel de Meta (solo números); vacío = no se carga.
MEDICION = {
    "google_tag": "",
    "conversion_registro": "",
    "conversion_whatsapp": "",
    "meta_pixel": "",
}
CON_ANUNCIOS = bool(MEDICION["google_tag"].strip() or MEDICION["meta_pixel"].strip())


def _dato(valor: str) -> str:
    return f'<span class="pendiente">{valor}</span>' if valor.startswith("PENDIENTE") else valor


T = {k: _dato(v) for k, v in TITULAR.items()}


def _euros(n):
    return f"{n:.2f}".replace(".", ",") + " €"


_P, _M, _D = _euros(OFERTA["precio"]), OFERTA["meses"], _euros(OFERTA["despues"])

_lista_cookies, _proveedores = [], []
if MEDICION["google_tag"].strip():
    _lista_cookies.append('<tr><td>_ga, _ga_*, _gcl_au, _gcl_aw</td><td>Google</td><td>Medición de visitas y de la eficacia de los anuncios</td><td>De 90 días a 2 años</td></tr>')
    _proveedores.append('<li><strong>Google</strong> (Analytics y Ads): medición de visitas y anuncios, solo si lo aceptas.</li>')
if MEDICION["meta_pixel"].strip():
    _lista_cookies.append('<tr><td>_fbp, _fbc</td><td>Meta</td><td>Medición de la eficacia de los anuncios en Facebook e Instagram</td><td>90 días</td></tr>')
    _proveedores.append('<li><strong>Meta</strong> (píxel de Facebook e Instagram): medición de anuncios, solo si lo aceptas.</li>')
_COOKIES_EXTRA = "".join("\n  " + c for c in _lista_cookies)
_PROVEEDORES_EXTRA = "".join("\n  " + p for p in _proveedores)
_COOKIES_INTRO = (
    '<p>Si lo aceptas, usamos <strong>Microsoft Clarity</strong> para ver de forma agregada cómo se navega y mejorar los textos'
    + (', y herramientas de medición de anuncios (ver la tabla) para saber qué campañas traen registros' if CON_ANUNCIOS else '')
    + '. Si las rechazas, no se carga ninguna.')

LEGAL = {
    "sobre": {
        "archivo": "sobre-nosotros.html",
        "title": "Sobre nosotros",
        "h1": "Sobre nosotros",
        "description": "Quién hace Presupuesta Mudanzas, la herramienta web de presupuestos de mudanzas con IA hecha en Ermua (Bizkaia).",
        "cuerpo": f"""
<p>Presupuesta Mudanzas es la versión para empresas y autónomos de mudanzas de <a href="https://presupuesta.net">Presupuesta</a>, una herramienta web española para hacer presupuestos con inteligencia artificial desde el móvil.</p>
<h2>Quién hay detrás</h2>
<p>Soy {FUNDADOR['nombre']} (<a href="{FUNDADOR['linkedin']}" target="_blank" rel="noopener me">{FUNDADOR['completo']} en LinkedIn</a>). Desde Ermua (Bizkaia) hago webs para empresas de servicios con <a href="https://estudios.presupuesta.net">Presupuesta Estudios</a>, y veía siempre lo mismo: presupuestos que salían tarde o no salían. En las mudanzas pasa igual: el cliente pide precio a tres empresas y suele quedarse con la primera que le contesta bien.</p>
<h2>Presupuesta en cifras</h2>
<p>Presupuesta existe desde {DESDE} y ya ha ayudado a {PROFESIONALES} profesionales a hacer sus presupuestos.</p>
<h2>Cómo trabajamos</h2>
<ul>
  <li>Atención por WhatsApp las 24 horas con una persona, no con un bot.</li>
  <li>Sin permanencia: te das de baja cuando quieras.</li>
  <li>Tus datos son tuyos: no los vendemos y los pagos los gestiona Stripe.</li>
</ul>
<p>¿Quieres hablar con nosotros? Mira la página de <a href="/contacto.html">contacto</a>.</p>
""",
    },
    "contacto": {
        "archivo": "contacto.html",
        "title": "Contacto",
        "h1": "Contacto",
        "description": "Contacta con Presupuesta Mudanzas por WhatsApp (atención 24 h), teléfono o email. Te responde una persona.",
        "cuerpo": f"""
<p>¿Tienes una duda sobre Presupuesta Mudanzas, quieres ver cómo funciona o necesitas ayuda con tu cuenta? Escríbenos y te responde una persona.</p>
<ul>
  <li><strong>WhatsApp, atención 24 h:</strong> <a href="https://wa.me/34623810968" target="_blank" rel="noopener" data-evento="whatsapp">{TITULAR['telefono']}</a></li>
  <li><strong>Teléfono:</strong> <a href="tel:+34623810968">{TITULAR['telefono']}</a></li>
  <li><strong>Email:</strong> <a href="mailto:{TITULAR['email']}">{TITULAR['email']}</a></li>
  <li><strong>Privacidad y datos:</strong> <a href="mailto:{TITULAR['email_privacidad']}">{TITULAR['email_privacidad']}</a></li>
  <li><strong>Dónde estamos:</strong> Ermua (Bizkaia), España</li>
</ul>
<p>Si sois una empresa de mudanzas con varias personas o mucho volumen, cuéntanos vuestro caso por WhatsApp y os preparamos una propuesta a medida.</p>
""",
    },
    "aviso": {
        "archivo": "aviso-legal.html",
        "title": "Aviso legal",
        "h1": "Aviso legal",
        "description": "Datos identificativos del titular de mudanzas.presupuesta.net y condiciones de uso de la web.",
        "cuerpo": f"""
<h2>1. Titular de la web</h2>
<p>En cumplimiento de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), estos son los datos del titular de mudanzas.presupuesta.net, presupuesta.net y la aplicación panel.presupuesta.net:</p>
<ul>
  <li><strong>Titular:</strong> {T['nombre']}</li>
  <li><strong>NIF:</strong> {T['nif']}</li>
  <li><strong>Domicilio:</strong> {T['domicilio']}</li>
  <li><strong>Email:</strong> <a href="mailto:{TITULAR['email']}">{TITULAR['email']}</a></li>
  <li><strong>Teléfono y WhatsApp:</strong> {TITULAR['telefono']}</li>
</ul>
<p>Presupuesta es una marca comercial vinculada a Presupuesta Estudios (estudios.presupuesta.net). Presupuesta Mudanzas es la versión de Presupuesta para empresas y autónomos de mudanzas.</p>

<h2>2. Objeto</h2>
<p>Esta web informa sobre Presupuesta Mudanzas, una aplicación para hacer presupuestos de mudanzas con inteligencia artificial, ofrece herramientas y guías gratuitas (como la calculadora de metros cúbicos) y permite acceder a su registro. El uso de la aplicación se rige además por las <a href="condiciones.html">condiciones de uso</a>.</p>

<h2>3. Uso de la web</h2>
<p>Te comprometes a usar la web de forma lícita y a no dañar sus sistemas ni los de terceros. Los contenidos (textos, diseño, código, logotipos, calculadoras y ejemplos) son de Presupuesta o de sus autores y no se pueden reproducir con fines comerciales sin permiso.</p>

<h2>4. Ejemplos, calculadora y precios orientativos</h2>
<p>Los presupuestos de ejemplo usan empresas, clientes, NIF e IBAN ficticios, y sus precios son ilustrativos. Los volúmenes de la calculadora de metros cúbicos son medias orientativas. Los precios que propone la aplicación son estimaciones de referencia: el profesional debe revisarlos y es responsable del presupuesto que envía a su cliente.</p>

<h2>5. Responsabilidad</h2>
<p>Ponemos los medios razonables para que la web funcione y su información sea correcta, pero no podemos garantizar la ausencia total de errores o interrupciones. No nos hacemos responsables de los contenidos de webs de terceros enlazadas.</p>

<h2>6. Legislación aplicable</h2>
<p>Se aplica la legislación española. Para cualquier conflicto, las partes se someten a los juzgados y tribunales que correspondan según la ley; si eres consumidor, los de tu domicilio.</p>
""",
    },
    "privacidad": {
        "archivo": "politica-privacidad.html",
        "title": "Política de privacidad y cookies",
        "h1": "Privacidad y cookies",
        "description": "Cómo trata Presupuesta Mudanzas tus datos personales en la web y en la aplicación, con qué proveedores, durante cuánto tiempo y cómo ejercer tus derechos.",
        "cuerpo": f"""
<p>Te explicamos de forma clara qué datos tratamos, para qué y con quién, según el Reglamento General de Protección de Datos (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD). Esta política se aplica a mudanzas.presupuesta.net y a la aplicación panel.presupuesta.net.</p>

<h2>1. Responsable</h2>
<p>{T['nombre']} · NIF {T['nif']} · {T['domicilio']} · <a href="mailto:{TITULAR['email_privacidad']}">{TITULAR['email_privacidad']}</a></p>

<h2>2. Qué datos tratamos y para qué</h2>
<table>
  <tr><th>Cuándo</th><th>Datos</th><th>Para qué</th><th>Base legal</th></tr>
  <tr><td>Te registras y usas Presupuesta</td><td>Nombre, email, contraseña (cifrada), datos de tu empresa (NIF, dirección, logo, IBAN, condiciones) y lo que introduces: clientes, servicios, presupuestos, precios y cobros</td><td>Prestarte el servicio</td><td>Contrato</td></tr>
  <tr><td>Dictas o generas un presupuesto</td><td>El audio y el texto del trabajo; si lo traduces, los textos del presupuesto</td><td>Pasar el audio a texto, generar las partidas y traducirlas</td><td>Contrato</td></tr>
  <tr><td>Traduces un presupuesto</td><td>El texto del presupuesto</td><td>Traducirlo al idioma de tu cliente</td><td>Contrato</td></tr>
  <tr><td>Te suscribes</td><td>Datos de facturación (la tarjeta la gestiona Stripe; nunca la vemos)</td><td>Cobrar la suscripción y emitir facturas</td><td>Contrato y obligación legal</td></tr>
  <tr><td>Llegas desde un anuncio</td><td>Identificadores de campaña (utm, gclid, fbclid) asociados a tu registro</td><td>Saber qué campañas funcionan</td><td>Consentimiento e interés legítimo</td></tr>
  <tr><td>Nos escribes</td><td>Lo que nos cuentes por WhatsApp o email</td><td>Responderte</td><td>Interés legítimo</td></tr>
  <tr><td>Usas la calculadora de m³</td><td>Nada: el cálculo se hace en tu navegador y no se envía a ningún sitio</td><td>—</td><td>—</td></tr>
  <tr><td>Visitas la web y aceptas cookies</td><td>Datos de navegación (ver cookies)</td><td>Entender cómo se usa la web y mejorarla</td><td>Consentimiento</td></tr>
</table>
<p>Los datos de tus clientes que metes en la aplicación son tuyos: los tratamos solo por cuenta tuya y para darte el servicio (actuamos como encargado del tratamiento).</p>

<h2>3. Proveedores que nos ayudan</h2>
<ul>
  <li><strong>Supabase</strong>: base de datos, cuentas y almacenamiento de archivos.</li>
  <li><strong>Vercel</strong>: alojamiento de la aplicación.</li>
  <li><strong>Hostinger</strong>: alojamiento de esta web.</li>
  <li><strong>Anthropic</strong>: IA que genera, edita y traduce las partidas a partir de tu descripción.</li>
  <li><strong>OpenAI</strong>: transcripción del audio del dictado.</li>
  <li><strong>Stripe</strong>: cobros y facturas de la suscripción.</li>
  <li><strong>Resend</strong>: envío de los correos de la aplicación, como los avisos y los borradores que mandas a tu gestoría.</li>
  <li><strong>Microsoft Clarity</strong>: medición del uso de la web, solo si lo aceptas.</li>{_PROVEEDORES_EXTRA}
</ul>
<p>Algunos están fuera del Espacio Económico Europeo (principalmente en EE. UU.). Las transferencias se amparan en el Marco de Privacidad de Datos UE-EE. UU. o en cláusulas contractuales tipo de la Comisión Europea. No vendemos tus datos.</p>

<h2>4. Cuánto tiempo los guardamos</h2>
<p>Mientras tengas la cuenta. Si la borras, eliminamos tus datos salvo los que la ley nos obligue a conservar (por ejemplo, las facturas, durante los plazos fiscales). Los mensajes de contacto, el tiempo necesario para atenderte.</p>

<h2>5. Tus derechos</h2>
<p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad de tus datos, y retirar tu consentimiento, escribiendo a <a href="mailto:{TITULAR['email_privacidad']}">{TITULAR['email_privacidad']}</a>. Si crees que no lo hemos hecho bien, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>

<h2 id="cookies">6. Cookies</h2>
{_COOKIES_INTRO} Guardamos tu elección en tu navegador. Puedes cambiarla en cualquier momento en <a href="#" data-abrir-cookies>Configurar cookies</a>.</p>
<table>
  <tr><th>Cookie</th><th>Proveedor</th><th>Finalidad</th><th>Duración</th></tr>
  <tr><td>_clck, _clsk, CLID, MUID</td><td>Microsoft Clarity</td><td>Medición y análisis del uso de la web</td><td>De 1 día a 1 año</td></tr>{_COOKIES_EXTRA}
</table>
<p>La aplicación (panel.presupuesta.net) usa solo las cookies técnicas necesarias para mantener tu sesión iniciada y recordar desde qué web llegaste.</p>
""",
    },
    "condiciones": {
        "archivo": "condiciones.html",
        "title": "Condiciones de uso de Presupuesta Mudanzas",
        "h1": "Condiciones de uso",
        "description": f"Condiciones de Presupuesta Mudanzas: oferta de {_P} + IVA al mes durante {_M} meses, precio posterior, pago, baja, uso de la IA y responsabilidades.",
        "cuerpo": f"""
<p>Estas condiciones regulan el uso de Presupuesta (panel.presupuesta.net) por las cuentas dadas de alta desde mudanzas.presupuesta.net, servicio prestado por {T['nombre']} (NIF {T['nif']}). Al crear una cuenta las aceptas.</p>

<h2>1. El servicio</h2>
<p>Presupuesta es una aplicación web para profesionales y empresas que permite crear presupuestos con ayuda de inteligencia artificial, traducirlos, guardarlos, editarlos, descargarlos en PDF y llevar el control de clientes, servicios y cobros.</p>

<h2>2. Cuenta</h2>
<p>Necesitas una cuenta con un email válido. Eres responsable de guardar tu contraseña y de que los datos de tu empresa sean correctos. El servicio está dirigido a profesionales: al registrarte declaras que lo usas para tu actividad.</p>

<h2>3. Oferta de alta para mudanzas</h2>
<ul>
  <li>Las cuentas nuevas dadas de alta desde mudanzas.presupuesta.net pagan <strong>{_P} + IVA al mes durante los {_M} primeros meses</strong>.</li>
  <li>A partir del mes {_M + 1}, la suscripción se renueva automáticamente a <strong>{_D} + IVA al mes</strong>, salvo que te des de baja antes. Te avisaremos por email antes de que termine la oferta.</li>
  <li>Para darte de alta hace falta una tarjeta. El primer pago de {_P} + IVA se cobra el día del alta: esta oferta sustituye a la prueba gratis y no se acumula con otras ofertas o cupones.</li>
  <li>La oferta es una sola vez por empresa o profesional.</li>
</ul>

<h2>4. Precio y pago</h2>
<ul>
  <li>El cobro es por adelantado al inicio de cada mes, con tarjeta, a través de Stripe, que emite la factura con IVA y tu NIF o CIF.</li>
  <li>El plan incluye presupuestos con IA ilimitados dentro de un uso normal por parte de un profesional. Para evitar abusos hay topes técnicos altos; si alguna vez los alcanzas, escríbenos y lo revisamos.</li>
  <li>Si cambiamos el precio, te avisaremos con al menos 30 días de antelación y podrás darte de baja antes.</li>
</ul>

<h2>5. Baja</h2>
<p>No hay permanencia, tampoco durante la oferta. Puedes darte de baja cuando quieras desde «Mi suscripción»; la baja tiene efecto al final del mes ya pagado y no se devuelven periodos parciales. Sin suscripción activa se desactivan las funciones de IA; tus datos y PDF siguen disponibles. Puedes pedir que borremos tu cuenta y tus datos escribiendo a <a href="mailto:{TITULAR['email']}">{TITULAR['email']}</a>.</p>

<h2>6. Uso de la inteligencia artificial</h2>
<p>Las partidas, volúmenes, precios y traducciones que propone la IA son estimaciones orientativas y pueden contener errores. Debes revisarlos antes de enviar un presupuesto: tú eres el responsable de su contenido, de los precios, del IVA que aplicas y de las condiciones que ofreces a tu cliente.</p>

<h2>7. Tus datos y tus contenidos</h2>
<p>Lo que introduces es tuyo. Lo tratamos para darte el servicio, según la <a href="politica-privacidad.html">política de privacidad</a>. Puedes descargar tus presupuestos en PDF en cualquier momento.</p>

<h2>8. Disponibilidad y responsabilidad</h2>
<p>Trabajamos para que el servicio funcione siempre, pero puede haber interrupciones por mantenimiento o causas ajenas. En la medida en que lo permita la ley, nuestra responsabilidad se limita al importe pagado en los últimos 12 meses.</p>

<h2>9. Cambios y ley aplicable</h2>
<p>Podemos actualizar estas condiciones; si el cambio es importante, te avisaremos por email. Se aplica la ley española.</p>
""",
    },
}
