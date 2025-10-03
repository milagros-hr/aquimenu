from flask import Flask, render_template, request, send_file, jsonify, redirect
from datetime import datetime
import pytz
import csv
import os
import math
import io
import networkx as nx
import matplotlib.pyplot as plt
import secrets
from flask import Response
from collections import Counter


# Crear la aplicación Flask
app = Flask(__name__)


#Diccionario de menus:
menus_semanales = {
        0: [  # Lunes
            {"name": "Lunes Opción 1", "description": "Seco con Frejoles", "precio": 11, "image": "lunes1.png"},
            {"name": "Lunes Opción 2", "description": "Tallarines verdes con pollo a la olla", "precio": 11, "image": "lunes2.png"}
        ],
        1: [  # Martes
            {"name": "Martes Opción 1", "description": "Chicharron de pollo con papas y arroz", "precio": 11, "image": "martes1.png"},
            {"name": "Martes Opción 2", "description": "Ensalada rusa con milanesa", "precio": 11, "image": "martes2.png"}
        ],
        2: [  # Miércoles
            {"name": "Miércoles Opción 1", "description": "Arroz Chaufa con cecina", "precio": 11, "image": "miercoles1.png"},
            {"name": "Miércoles Opción 2", "description": "Macarrones con Pollo", "precio": 11, "image": "miercoles2.png"}
        ],
        3: [  # Jueves
            {"name": "Jueves Opción 1", "description": "Tallarines a la Bolognesa", "precio": 11, "image": "jueves1.png"},
            {"name": "Jueves Opción 2", "description": "Pachamanca a la Olla", "precio": 11, "image": "jueves2.png"}
        ],
        4: [  # Viernes
            {"name": "Viernes Opción 1", "description": "Pure con lomo saltado", "precio": 11, "image": "viernes1.png"},
            {"name": "Viernes Opción 2", "description": "Tallarines verdes con pollo al horno y huancaina", "precio": 11, "image": "viernes2.png"}
        ]
    }
# Obtener el día de la semana (0 = Lunes, 6 = Domingo)
lima = pytz.timezone('America/Lima')
dia_actual = datetime.now(lima).weekday()
# Si es fin de semana (5=Sábado, 6=Domingo), no hay servicio

# Función para obtener los platos más pedidos
def obtener_platos_mas_pedidos(top_n=3):
    archivo = 'reservas.csv'
    if not os.path.exists(archivo):
        return []
    platos = []
    with open(archivo, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            platos.append(row['Plato'])
    conteo = Counter(platos)
    mas_pedidos = conteo.most_common(top_n)
    # Devuelve una lista de nombres de platos
    return [plato for plato, _ in mas_pedidos]
# Función para gestionar el control de reservas
def obtener_estado_reservas():
    """Obtener si las reservas están habilitadas o deshabilitadas"""
    archivo_control = 'control_reservas.csv'
    if not os.path.exists(archivo_control):
        # Crear archivo con estado por defecto (habilitadas)
        with open(archivo_control, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['habilitadas', 'fecha_actualizacion'])
            writer.writerow(['true', datetime.now(pytz.timezone('America/Lima')).strftime('%Y-%m-%d %H:%M:%S')])

    with open(archivo_control, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            return row.get('habilitadas', 'true') == 'true'
    return True

def actualizar_estado_reservas(habilitadas):
    """Actualizar el estado de habilitación de reservas"""
    archivo_control = 'control_reservas.csv'
    lima = pytz.timezone('America/Lima')
    fecha_actualizacion = datetime.now(lima).strftime('%Y-%m-%d %H:%M:%S')

    with open(archivo_control, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['habilitadas', 'fecha_actualizacion'])
        writer.writerow(['true' if habilitadas else 'false', fecha_actualizacion])

# Función para gestionar el estado de las reservas
def obtener_estado_actual():
    """Obtener el estado actual del servicio"""
    archivo_estado = 'estado_servicio.csv'
    if not os.path.exists(archivo_estado):
        # Crear archivo con estado por defecto
        with open(archivo_estado, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['estado', 'descripcion', 'fecha_actualizacion'])
            writer.writerow(['cerrado', 'Aún no abrimos', datetime.now(pytz.timezone('America/Lima')).strftime('%Y-%m-%d %H:%M:%S')])

    with open(archivo_estado, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            return row
    return {'estado': 'cerrado', 'descripcion': 'Aún no abrimos'}

def actualizar_estado_servicio(nuevo_estado, nueva_descripcion):
    """Actualizar el estado del servicio"""
    archivo_estado = 'estado_servicio.csv'
    lima = pytz.timezone('America/Lima')
    fecha_actualizacion = datetime.now(lima).strftime('%Y-%m-%d %H:%M:%S')

    with open(archivo_estado, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['estado', 'descripcion', 'fecha_actualizacion'])
        writer.writerow([nuevo_estado, nueva_descripcion, fecha_actualizacion])

# Función para gestionar el estado de las reservas
def obtener_estado_actual():
    """Obtener el estado actual del servicio"""
    archivo_estado = 'estado_servicio.csv'
    if not os.path.exists(archivo_estado):
        # Crear archivo con estado por defecto
        with open(archivo_estado, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['estado', 'descripcion', 'fecha_actualizacion'])
            writer.writerow(['cerrado', 'Aún no abrimos', datetime.now(pytz.timezone('America/Lima')).strftime('%Y-%m-%d %H:%M:%S')])

    with open(archivo_estado, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            return row
    return {'estado': 'cerrado', 'descripcion': 'Aún no abrimos'}

def actualizar_estado_servicio(nuevo_estado, nueva_descripcion):
    """Actualizar el estado del servicio"""
    archivo_estado = 'estado_servicio.csv'
    lima = pytz.timezone('America/Lima')
    fecha_actualizacion = datetime.now(lima).strftime('%Y-%m-%d %H:%M:%S')

    with open(archivo_estado, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['estado', 'descripcion', 'fecha_actualizacion'])
        writer.writerow([nuevo_estado, nueva_descripcion, fecha_actualizacion])



# Ruta principal - Página de inicio
@app.route('/')
def home():
    preguntas = [
        "¿Dónde encuentro el menú?",
        "¿Cómo hago una reserva?",
        "¿Cuáles son los horarios de atención?",
        "¿Cuál es su biografía?",
        "¿Cómo puedo contactarlos?"
    ]
    respuestas = [
        "En la opción <b>MENÚ SEMANAL</b> encontrarás nuestra variedad de platillos exquisitos.",
        "Haz clic en <b>RESERVAR</b>, elige tu plato favorito y completa el formulario.",
        "Atendemos de lunes a viernes, de 12:00 p.m. a 3:00 p.m.",
        "Puedes conocer nuestra historia y propósito en la sección <a href='/nosotros'><b>Nosotros</b></a>.",
        "Puedes contactarnos desde la sección <a href='/contacto'><b>Contacto</b></a> por  WhatsApp y correo electrónico."
    ]
    q = request.args.get('q')
    pregunta = respuesta = None
    if q is not None and q.isdigit():
        idx = int(q)
        if 0 <= idx < len(preguntas):
            pregunta = preguntas[idx]
            respuesta = respuestas[idx]

    # Obtener estado actual del servicio
    estado_actual = obtener_estado_actual()

    return render_template('code.html', pregunta=pregunta, respuesta=respuesta, estado_servicio=estado_actual)

# Ruta para reservar
@app.route('/reservar', methods=['GET', 'POST'])
def reservar():
    # Verificar si las reservas están habilitadas
    if not obtener_estado_reservas():
            return render_template('reservar.html', menu_items=None,
                                 mensaje="📢 Ya no recibimos más reservas para hoy. Recuerda que para reservar debes hacerlo entre las 6:00 AM hasta las 11:30 AM. Te invitamos a acercarte a alguno de nuestros puntos de recojo (Puerta 2 o Puerta 7) y consulta por nuestros platos adicionales disponibles. ¡Te esperamos! 🍽️")


    if dia_actual >= 5:
        return render_template('reservar.html', menu_items=None,
                             mensaje="Lo sentimos, solo atendemos de lunes a viernes.")
    # Obtener el menú del día actual
    menu_items = menus_semanales[dia_actual]
    return render_template('reservar.html', menu_items=menu_items)


#Ruta para la observación de los menus
@app.route('/menu')
def menu_semanal():
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    platos_recomendados = obtener_platos_mas_pedidos()
    recomendados = []
    for plato_nombre in platos_recomendados:
        for dia_items in menus_semanales.values():
            for item in dia_items:
                # Comparar ignorando mayúsculas y espacios
                if item["description"].strip().lower() == plato_nombre.strip().lower():
                    recomendados.append(item)
    return render_template('menu.html', menus_semanales=menus_semanales, dias=dias, recomendados=recomendados)


# Ruta para procesar la reserva de un plato específico
@app.route('/hacer-reserva/<plato>', methods=['GET', 'POST'])
def hacer_reserva(plato):
    # Para sacar el nombre del plato
    plato_nombre = None
    for item in menus_semanales[dia_actual]:
        if item["name"] == plato:  
            plato_nombre = item["description"]
            break

    # Si no se encuentra el plato, manejar el error
    if not plato_nombre:
        return "Plato no encontrado", 404

    # Si el usuario envía el formulario (método POST)
    if request.method == 'POST':
        # Obtener los datos del formulario y eliminar espacios en blanco
        nombre = request.form.get('nombre', '').strip()
        correo = request.form.get('correo', '').strip()
        telefono = request.form.get('telefono', '').strip()
        hora_recojo = request.form.get('hora_recojo', '').strip()
        punto_recojo = request.form.get('punto_recojo', '').strip()

        # Validación simple: verificar que todos los campos estén llenos
        if not nombre or not correo or not telefono or not hora_recojo or not punto_recojo:
            return render_template(
                'formulario-reserva.html',
                plato=plato,
                plato_nombre=plato_nombre,
                error="Por favor, completa todos los campos")

        # Obtener la fecha y hora actual para la reserva
        lima = pytz.timezone('America/Lima')
        fecha_hora = datetime.now(lima).strftime('%Y-%m-%d %H:%M:%S')

        # Generar ticket único y seguro
        ticket = secrets.token_urlsafe(8)

        # Nombre del archivo CSV donde se guardan las reservas
        archivo = 'reservas.csv'
        existe = os.path.isfile(archivo)

        # Abrir el archivo en modo "agregar" para no sobrescribir datos existentes
        with open(archivo, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Si es la primera reserva, crear la cabecera del CSV
            if not existe:
                writer.writerow([
                    'Nombre', 'Correo', 'Teléfono', 'Plato', 'Hora de Recojo',
                    'Punto de Recojo', 'Fecha y Hora', 'Ticket'
                ])
            # Agregar la nueva reserva al archivo, incluyendo el ticket
            writer.writerow([
                nombre, correo, telefono, plato_nombre, hora_recojo, punto_recojo,
                fecha_hora, ticket
            ])

        # Mostrar página de confirmación con los datos de la reserva y el ticket
        return render_template('confirmacion.html',
                               plato=plato_nombre,
                               nombre=nombre,
                               correo=correo,
                               telefono=telefono,
                               hora_recojo=hora_recojo,
                               punto_recojo=punto_recojo,
                               fecha_hora=fecha_hora,
                               ticket=ticket)

    # Si es una petición GET, mostrar el formulario de reserva
    return render_template('formulario-reserva.html', plato=plato, plato_nombre=plato_nombre)


# Ruta para descargar el archivo de reservas (para administradores)
@app.route('/exportar-reservas')
def exportar_reservas():
    archivo = 'reservas.csv'
    # Verificar si existe el archivo de reservas
    if os.path.exists(archivo):
        # Enviar el archivo como descarga
        return send_file(archivo, as_attachment=True)
    # Si no hay reservas, mostrar mensaje
    return '<h3>No hay reservas registradas aún. <a href="/">Volver al inicio</a></h3>'


# Ruta para el panel de administración
@app.route('/admin', methods=['GET', 'POST'])
def admin_panel():
    if request.method == 'POST':
        # Verificar credenciales
        usuario = request.form.get('usuario', '').strip()
        password = request.form.get('password', '').strip()

        # Lista de usuarios autorizados y contraseña común
        USUARIOS_AUTORIZADOS = [
            '24200178', '24200183', '24200185', '24200152', '24200165'
        ]
        ADMIN_PASSWORD = 'aquimenu2025'

        if usuario in USUARIOS_AUTORIZADOS and password == ADMIN_PASSWORD:
            # Login exitoso, mostrar panel de admin
            return render_template('admin.html', admin_name=usuario)
        else:
            # Login fallido, mostrar error
            return render_template('admin-login.html',
                                   error="Usuario o contraseña incorrectos")

    # Si es GET, mostrar formulario de login
    return render_template('admin-login.html')


# Ruta para borrar todas las reservas (para administradores)
@app.route('/borrar-reservas')
def borrar_reservas():
    archivo = 'reservas.csv'
    # Verificar si existe el archivo
    if os.path.exists(archivo):
        # Eliminar el archivo de reservas
        os.remove(archivo)
        mensaje = "borrado"
    else:
        mensaje = "no_existe"
    # Volver al panel de admin con un mensaje de confirmación
    return render_template('admin.html', mensaje=mensaje)
    # Ruta para controlar las reservas (habilitar/deshabilitar)
@app.route('/admin-control-reservas', methods=['GET', 'POST'])
def admin_control_reservas():
        if request.method == 'POST':
            accion = request.form.get('accion')
            if accion == 'habilitar':
                actualizar_estado_reservas(True)
            elif accion == 'deshabilitar':
                actualizar_estado_reservas(False)
            return redirect('/admin-control-reservas')

        # Obtener estado actual de las reservas
        reservas_habilitadas = obtener_estado_reservas()
        return render_template('admin-control-reservas.html', reservas_habilitadas=reservas_habilitadas)

# Ruta para la página "Ubicanos"
@app.route('/ubicanos')
def ubicanos():
    return render_template('ubicanos.html')


# Ruta para calcular el punto de recojo más cercano
@app.route('/calcular-cercano', methods=['POST'])
def calcular_cercano():
    data = request.get_json()
    user_lat = float(data['lat'])
    user_lng = float(data['lng'])

    # Coordenadas de los puntos de recojo
    puntos = [{
        "nombre": "Puerta 2",
        "lat": -12.0595106,
        "lng": -77.0793451,
        "direccion": "Prta 2, Lima 15081"
    }, {
        "nombre": "Puerta 7",
        "lat": -12.0537644,
        "lng": -77.0842592,
        "direccion": "Frente de la puerta 7 - UNMSM"
    }]



    # Función para calcular distancia usando fórmula Haversine
    def calcular_distancia(lat1, lng1, lat2, lng2):
        # Radio de la Tierra en km
        R = 6371

        # Convertir grados a radianes
        lat1_rad = math.radians(lat1)
        lng1_rad = math.radians(lng1)
        lat2_rad = math.radians(lat2)
        lng2_rad = math.radians(lng2)

        # Diferencias
        dlat = lat2_rad - lat1_rad
        dlng = lng2_rad - lng1_rad

        # Fórmula Haversine
        a = math.sin(
            dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(
                dlng / 2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        distancia = R * c

        return distancia

    # Calcular distancias y encontrar el más cercano
    punto_cercano = None
    distancia_minima = float('inf')

    for punto in puntos:
        distancia = calcular_distancia(user_lat, user_lng, punto['lat'],
                                       punto['lng'])
        if distancia < distancia_minima:
            distancia_minima = distancia
            punto_cercano = punto
            punto_cercano['distancia'] = round(distancia, 2)

    return jsonify(punto_cercano)


# Ruta para la página "Nosotros"
@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')

@app.route('/ver-arbol')
def ver_arbol():   
    # Simplemente renderiza una plantilla que solo muestra el grafo '''  
    return  ''' 
    <html>
    <head>
        <title>Árbol de Jerarquía - Aquímenu</title>
        <link rel="stylesheet" href="/static/style.css">
    </head>
    <body style="background:#f9f9f9;">
        <div style="text-align:center; margin:2rem 0;">
            <h2>Árbol de Jerarquía</h2>
            <img src="/grafo-jerarquia.png" alt="Jerarquía Aquímenu" style="max-width:100%; height:auto; background:#fff; border-radius:10px; box-shadow:0 2px 8px #0001;">
        </div>
        <div style="text-align:center;">
            <a href="/nosotros" class="btn-principal">Volver</a>
        </div>
    </body>
    </html> '''


@app.route('/grafo-jerarquia.png')
def grafo_jerarquia():
    # Crear el árbol jerárquico
    G = nx.DiGraph()

    # Definir la estructura jerárquica con más detalle
    hierarchy = {
        "Equipo Aquímenu": ["Administración", "Cocina"],
        "Administración": ["Gestión de Reservas", "Atención al Cliente", "Contabilidad"],
        "Cocina": ["Chef Principal", "Ayudantes de Cocina"],
        "Chef Principal": ["Comisión de Almuerzo", "Comisión de Entrada y Refresco"],
        "Gestión de Reservas": ["Reservas Online", "Sistema de Horarios"],
        "Atención al Cliente": ["Repartidores Puerta 2", "Repartidores PT7", "Coordinación de Entregas"],
        "Contabilidad": ["Registro de Ganancias", "Marketing Digital"]
    }

    # Agregar nodos y aristas basados en la jerarquía
    for parent, children in hierarchy.items():
        for child in children:
            G.add_edge(parent, child)

    # Crear layout jerárquico personalizado
    def create_hierarchical_layout(G, root="Equipo Aquímenu"):
        pos = {}
        levels = {root: 0}

        # Calcular niveles usando BFS
        from collections import deque
        queue = deque([root])

        while queue:
            node = queue.popleft()
            current_level = levels[node]

            children = list(G.successors(node))
            for child in children:
                if child not in levels:
                    levels[child] = current_level + 1
                    queue.append(child)

        # Organizar nodos por nivel
        level_nodes = {}
        for node, level in levels.items():
            if level not in level_nodes:
                level_nodes[level] = []
            level_nodes[level].append(node)

        # Calcular posiciones
        max_width = max(len(nodes) for nodes in level_nodes.values())

        for level, nodes in level_nodes.items():
            width = len(nodes)
            start_x = -(width - 1) / 2

            for i, node in enumerate(nodes):
                x = start_x + i
                y = -level * 2  # Espaciado vertical
                pos[node] = (x, y)

        return pos

    # Intentar diferentes layouts
    try:
        # Probar Graphviz primero
        pos = nx.nx_agraph.graphviz_layout(G, prog="dot")
    except:
        try:
            # Usar pygraphviz si está disponible
            pos = nx.drawing.nx_agraph.graphviz_layout(G, prog="dot")
        except:
            # Usar layout personalizado
            pos = create_hierarchical_layout(G)

    # Configurar la figura con mejor resolución
    plt.figure(figsize=(16, 12), dpi=300)
    plt.gca().set_facecolor("#f8f9fa")

    # Definir colores por nivel jerárquico
    def get_node_color(node):
        if node == "Equipo Aquímenu":
            return "#ff6b6b"  # Rojo para Dirección del Proyecto
        elif node in ["Administración", "Cocina"]:
            return "#4ecdc4"  # Turquesa para departamentos principales
        elif node in ["Chef Principal", "Gestión de Reservas", "Atención al Cliente", "Contabilidad"]:
            return "#45b7d1"  # Azul para coordinadores
        elif node in ["Comisión de Almuerzo", "Comisión de Entrada y Refresco", "Reservas Online", "Sistema de Horarios", "Repartidores Puerta 2", "Repartidores PT7", "Coordinación de Entregas", "Registro de Ganancias", "Marketing Digital"]:
            return "#96ceb4"  # Verde para equipos especializados
        else:
            return "#ffd93d"  # Amarillo para personal operativo

    # Definir tamaños de nodos por nivel
    def get_node_size(node):
        if node == "Equipo Aquímenu":
            return 4000
        elif node in ["Administración", "Cocina"]:
            return 3200
        elif node in ["Chef Principal", "Gestión de Reservas", "Atención al Cliente", "Contabilidad"]:
            return 2800
        elif node in ["Comisión de Almuerzo", "Comisión de Entrada y Refresco", "Reservas Online", "Sistema de Horarios", "Repartidores Puerta 2", "Repartidores PT7", "Coordinación de Entregas", "Registro de Ganancias", "Marketing Digital"]:
            return 2400
        else:
            return 2000

    # Crear listas de colores y tamaños
    node_colors = [get_node_color(node) for node in G.nodes()]
    node_sizes = [get_node_size(node) for node in G.nodes()]

    # Dibujar el árbol con mejor estilo
    nx.draw_networkx_nodes(
        G, pos,
        node_color=node_colors,
        node_size=node_sizes,
        alpha=0.9,
        edgecolors='white',
        linewidths=3
    )

    # Dibujar las aristas con mejor estilo
    nx.draw_networkx_edges(
        G, pos,
        edge_color='#6c757d',
        arrows=True,
        arrowsize=25,
        arrowstyle='->',
        width=2.5,
        alpha=0.8,
        connectionstyle="arc3,rad=0.1"
    )

    # Dibujar etiquetas con mejor formato
    labels = {}
    for node in G.nodes():
        # Dividir nombres largos en múltiples líneas
        if len(node) > 15:
            words = node.split()
            if len(words) >= 2:
                mid = len(words) // 2
                line1 = ' '.join(words[:mid])
                line2 = ' '.join(words[mid:])
                labels[node] = f"{line1}\n{line2}"
            else:
                labels[node] = node
        else:
            labels[node] = node

    nx.draw_networkx_labels(
        G, pos,
        labels=labels,
        font_size=10,
        font_weight='bold',
        font_color='white',
        font_family='sans-serif'
    )

    # Agregar título mejorado
    plt.title(
        "Organigrama - Plataforma Aquímenu UNMSM",
        fontsize=24,
        fontweight='bold',
        color='#2c3e50',
        pad=30
    )

    # Agregar subtítulo
    plt.figtext(
        0.5, 0.02,
        "Sistema de Reservas y Entregas Puerta 2 & Puerta 7 - AQUIMENU",
        ha='center',
        fontsize=12,
        style='italic',
        color='#7f8c8d'
    )

    # Mejorar el diseño
    plt.axis('off')
    plt.tight_layout()

    # Agregar leyenda de colores
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#ff6b6b', 
                  markersize=15, label='Dirección del Proyecto'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#4ecdc4', 
                  markersize=13, label='Departamentos'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#45b7d1', 
                  markersize=11, label='Coordinaciones'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#96ceb4', 
                  markersize=9, label='Equipos Especializados'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#ffd93d', 
                  markersize=7, label='Personal Operativo')
    ]

    plt.legend(
        handles=legend_elements,
        loc='upper right',
        bbox_to_anchor=(0.98, 0.98),
        frameon=True,
        fancybox=True,
        shadow=True,
        fontsize=10
    )

    # Guardar con mejor calidad
    buf = io.BytesIO()
    plt.savefig(
        buf,
        format='png',
        bbox_inches='tight',
        dpi=300,
        facecolor='white',
        edgecolor='none',
        transparent=False,
        pad_inches=0.5
    )
    plt.close()

    # Retornar la imagen
    buf.seek(0)
    return Response(buf.getvalue(), mimetype='image/png')



@app.route('/escribir-resena/<nombre>/<correo>/<plato>')
def escribir_resena(nombre, correo, plato):
    """Formulario para escribir una reseña"""
    return render_template('formulario-resena.html', 
                         nombre=nombre, 
                         correo=correo, 
                         plato=plato)


@app.route('/guardar-resena', methods=['POST'])
def guardar_resena():
    """Procesar y guardar la reseña enviada"""
    nombre = request.form.get('nombre', '').strip()
    correo = request.form.get('correo', '').strip()
    plato = request.form.get('plato', '').strip()
    calificacion = request.form.get('calificacion', '').strip()
    comentario = request.form.get('comentario', '').strip()

    # Validación
    if not all([nombre, correo, plato, calificacion, comentario]):
        return render_template('formulario-resena.html',
                             nombre=nombre,
                             correo=correo,
                             plato=plato,
                             error="Por favor, completa todos los campos")

    # Obtener fecha actual
    lima = pytz.timezone('America/Lima')
    fecha_resena = datetime.now(lima).strftime('%Y-%m-%d %H:%M:%S')

    # Archivo CSV para reseñas
    archivo_resenas = 'resenas.csv'
    existe = os.path.isfile(archivo_resenas)

    # Guardar la reseña
    with open(archivo_resenas, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not existe:
            writer.writerow([
                'nombre', 'correo', 'plato', 'calificacion', 'comentario', 
                'fecha_resena', 'estado'
            ])
        writer.writerow([
            nombre, correo, plato, calificacion, comentario, 
            fecha_resena, 'pendiente'
        ])

    return render_template('resena-enviada.html', 
                         nombre=nombre,
                         calificacion=calificacion)


@app.route('/admin-resenas')
def admin_resenas():
    """Panel de administración de reseñas"""
    archivo_resenas = 'resenas.csv'
    resenas = []

    # Obtener filtros de la URL
    filtro_estado = request.args.get('estado', 'todas')
    filtro_calificacion = request.args.get('calificacion', 'todas')
    filtro_plato = request.args.get('plato', 'todos')

    if os.path.exists(archivo_resenas):
        with open(archivo_resenas, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader):  # Agregar índice real
                # Aplicar filtros
                if filtro_estado != 'todas' and row.get('estado') != filtro_estado:
                    continue
                if filtro_calificacion != 'todas' and row.get('calificacion') != filtro_calificacion:
                    continue
                if filtro_plato != 'todos' and filtro_plato not in row.get('plato', ''):
                    continue

                row['indice_real'] = idx  # Guardar el índice real
                resenas.append(row)

    # Ordenar por fecha más reciente
    resenas.sort(key=lambda x: x.get('fecha_resena', ''), reverse=True)

    # Obtener lista única de platos para el filtro
    platos_unicos = set()
    if os.path.exists(archivo_resenas):
        with open(archivo_resenas, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                platos_unicos.add(row.get('plato', ''))

    return render_template('admin-resenas.html', 
                         resenas=resenas,
                         filtro_estado=filtro_estado,
                         filtro_calificacion=filtro_calificacion,
                         filtro_plato=filtro_plato,
                         platos_unicos=sorted(platos_unicos))


@app.route('/aprobar-resena/<int:indice>')
def aprobar_resena(indice):
    """Aprobar una reseña específica"""
    if cambiar_estado_resena_por_datos(indice, 'aprobada'):
        return redirect('/admin-resenas?estado=pendiente')  # Volver a pendientes
    return redirect('/admin-resenas')

@app.route('/rechazar-resena/<int:indice>')
def rechazar_resena(indice):
    """Rechazar una reseña específica"""
    if cambiar_estado_resena_por_datos(indice, 'rechazada'):
        return redirect('/admin-resenas?estado=pendiente')  # Volver a pendientes
    return redirect('/admin-resenas')

@app.route('/ocultar-resena/<int:indice>')
def ocultar_resena(indice):
    """Ocultar una reseña específica"""
    if cambiar_estado_resena_por_datos(indice, 'oculta'):
        return redirect('/admin-resenas')
    return redirect('/admin-resenas')

@app.route('/borrar-resena-individual/<int:indice>')
def borrar_resena_individual(indice):
    """Borrar una reseña específica"""
    archivo_resenas = 'resenas.csv'

    if not os.path.exists(archivo_resenas):
        return redirect('/admin-resenas')

    # Leer todas las reseñas
    resenas = []
    with open(archivo_resenas, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        resenas = list(reader)

    # Verificar que el índice sea válido y eliminar la reseña
    if 0 <= indice < len(resenas):
        resenas.pop(indice)

        # Reescribir el archivo sin la reseña eliminada
        with open(archivo_resenas, 'w', newline='', encoding='utf-8') as f:
            if resenas:
                fieldnames = ['nombre', 'correo', 'plato', 'calificacion', 'comentario', 'fecha_resena', 'estado']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(resenas)
            # Si no hay reseñas, el archivo queda vacío

    return redirect('/admin-resenas')


def cambiar_estado_resena_por_datos(indice, nuevo_estado):
    """Cambiar estado usando el índice real del archivo"""
    archivo_resenas = 'resenas.csv'

    if not os.path.exists(archivo_resenas):
        return False

    # Leer todas las reseñas sin filtros
    resenas = []
    with open(archivo_resenas, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        resenas = list(reader)

    # Verificar que el índice sea válido
    if 0 <= indice < len(resenas):
        resenas[indice]['estado'] = nuevo_estado

        # Reescribir el archivo
        with open(archivo_resenas, 'w', newline='', encoding='utf-8') as f:
            if resenas:
                fieldnames = ['nombre', 'correo', 'plato', 'calificacion', 'comentario', 'fecha_resena', 'estado']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(resenas)
        return True

    return False


@app.route('/borrar-resenas')
def borrar_resenas():
    """Borrar todas las reseñas"""
    archivo_resenas = 'resenas.csv'
    if os.path.exists(archivo_resenas):
        os.remove(archivo_resenas)
        mensaje = "resenas_borradas"
    else:
        mensaje = "no_existe_resenas"

    return render_template('admin.html', mensaje=mensaje)

@app.route('/exportar-resenas')
def exportar_resenas():
    """Descargar el archivo de reseñas CSV"""
    archivo = 'resenas.csv'
    if os.path.exists(archivo):
        return send_file(archivo, as_attachment=True, download_name='resenas_aquimenu.csv')
    return '<h3>No hay reseñas registradas aún. <a href="/admin">Volver al panel admin</a></h3>'

# Ruta para mostrar las reseñas
def cargar_resenas():
    """Cargar todas las reseñas del archivo CSV"""
    archivo_resenas = 'resenas.csv'
    resenas = []

    if os.path.exists(archivo_resenas):
        with open(archivo_resenas, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            resenas = list(reader)

    return resenas

@app.route('/resenas')
def mostrar_resenas():
    resenas = cargar_resenas()
    # Excluir reseñas ocultas de la vista pública
    resenas_aprobadas = [r for r in resenas if r.get('estado') == 'aprobada']

    # Calcular estadísticas reales
    total_resenas = len(resenas_aprobadas)

    if total_resenas > 0:
        # Calcular calificación promedio
        suma_calificaciones = sum(int(r['calificacion']) for r in resenas_aprobadas)
        calificacion_promedio = round(suma_calificaciones / total_resenas, 1)

        # Calcular porcentaje de satisfacción (4-5 estrellas)
        resenas_satisfactorias = len([r for r in resenas_aprobadas if int(r['calificacion']) >= 4])
        porcentaje_satisfaccion = round((resenas_satisfactorias / total_resenas) * 100)
    else:
        calificacion_promedio = 0
        porcentaje_satisfaccion = 0

    return render_template('resenas.html', 
                         resenas=resenas_aprobadas,
                         total_resenas=total_resenas,
                         calificacion_promedio=calificacion_promedio,
                         porcentaje_satisfaccion=porcentaje_satisfaccion)



@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

# Ruta para administrar el estado del servicio
@app.route('/admin-estado', methods=['GET', 'POST'])
def admin_estado():
    if request.method == 'POST':
        nuevo_estado = request.form.get('estado')
        nueva_descripcion = request.form.get('descripcion', '')

        estados_validos = {
            'cerrado': 'Aún no abrimos',
            'cocinando': 'Ya estamos cocinando',
            'en-ruta': 'Ya estamos en ruta',
            'listo': 'Ya llegó tu pedido'
        }

        if nuevo_estado in estados_validos:
            if not nueva_descripcion:
                nueva_descripcion = estados_validos[nuevo_estado]
            actualizar_estado_servicio(nuevo_estado, nueva_descripcion)

    estado_actual = obtener_estado_actual()
    return render_template('admin-estado.html', estado_actual=estado_actual)

@app.route('/actualizar-estado/<estado>')
def actualizar_estado_rapido(estado):
    """Actualizar estado rápidamente desde el admin"""
    estados_validos = {
        'cerrado': 'Aún no abrimos',
        'cocinando': 'Ya estamos cocinando',
        'en-ruta': 'Ya estamos en ruta', 
        'listo': 'Ya llegó tu pedido'
    }

    if estado in estados_validos:
        actualizar_estado_servicio(estado, estados_validos[estado])

    return redirect('/admin-estado')


# Ejecutar la aplicación Flask
if __name__ == '__main__':
    # Obtener el puerto desde las variables de entorno o usar 3000 por defecto
    port = int(os.environ.get("PORT", 3000))
    # Iniciar el servidor Flask
    app.run(host="0.0.0.0", port=port, debug=True)
