import streamlit as st
import uuid
from datetime import datetime
from models import Estudiante, Competencia, NivelComplejidad, Pregunta
from coach_agent import CoachSaberPro
from reports import GeneradorReportes
from questions import obtener_pregunta_por_id
import storage  # persistence layer

# ============================================================================
# CONFIGURACIÓN INICIAL
# ============================================================================

st.set_page_config(
    page_title="SaberProEAFIT Coach - Razonamiento Cuantitativo",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos personalizados
st.markdown("""
    <style>
        .main {
            padding-top: 0px;
        }
        
        .stTabs [data-baseweb="tab-list"] button {
            font-weight: bold;
            padding: 10px 20px;
        }
        
        h1 {
            color: #667eea;
            text-align: center;
        }
        
        h2 {
            color: #764ba2;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }
        
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }
        
        .metric-value {
            font-size: 2em;
            font-weight: bold;
        }
        
        .metric-label {
            font-size: 0.9em;
            opacity: 0.9;
        }
        
        .feedback-box {
            padding: 15px;
            border-radius: 8px;
            margin: 15px 0;
            border-left: 4px solid;
        }
        
        .feedback-correct {
            background-color: #d4edda;
            border-left-color: #28a745;
            color: #155724;
        }
        
        .feedback-incorrect {
            background-color: #f8d7da;
            border-left-color: #dc3545;
            color: #721c24;
        }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# GESTIÓN DE ESTADO DE SESIÓN
# ============================================================================

def inicializar_sesion():
    """Inicializa las variables de sesión necesarias"""
    if "estudiante" not in st.session_state:
        st.session_state.estudiante = None
    
    if "coach" not in st.session_state:
        st.session_state.coach = None
    
    if "sesion_activa" not in st.session_state:
        st.session_state.sesion_activa = False
    
    if "pregunta_actual" not in st.session_state:
        st.session_state.pregunta_actual = None
    
    if "tiempo_sesion" not in st.session_state:
        st.session_state.tiempo_sesion = 0
    
    # cargar lista de estudiantes persistentes
    if "estudiantes" not in st.session_state:
        st.session_state.estudiantes = storage.cargar_estudiantes()  # id->Estudiante


inicializar_sesion()

# ============================================================================
# CARGAR ESTUDIANTE DESDE URL (si existe parámetro ?id=...)
# ============================================================================

query_params = st.query_params
if "id" in query_params and not st.session_state.estudiante:
    estudiante_id = query_params.get("id")
    if estudiante_id in st.session_state.estudiantes:
        st.session_state.estudiante = st.session_state.estudiantes[estudiante_id]
        st.session_state.coach = CoachSaberPro(st.session_state.estudiante)

# ============================================================================
# HEADER Y NAVEGACIÓN
# ============================================================================

st.title("🎓 Coach Saber Pro: Razonamiento Cuantitativo")

col1, col2, col3 = st.columns([2, 3, 2])

with col1:
    st.write("*Desarrolla tus competencias matemáticas*")

with col3:
    if st.session_state.estudiante:
        st.success(f"✓ {st.session_state.estudiante.nombre}")
    else:
        st.info("👤 Ingresa tus datos")

# ============================================================================
# SIDEBAR - GESTIÓN DE ESTUDIANTE
# ============================================================================

with st.sidebar:
    st.header("👤 Perfil del Estudiante")
    # initialize admin flag
    admin_email = "hmontoy6@eafit.edu.co"
    if "admin_authenticated" not in st.session_state:
        st.session_state.admin_authenticated = False
    
    # cargar estudiante existente o crear nuevo
    if not st.session_state.estudiante:
        # lista de opciones
        opciones = ["-- Nuevo Estudiante --"]
        for est in st.session_state.estudiantes.values():
            opciones.append(f"{est.nombre} ({est.id})")
        seleccion = st.selectbox("Seleccionar estudiante", opciones)
        
        if seleccion and seleccion != "-- Nuevo Estudiante --":
            # cargar id
            est_id = seleccion.split("(")[-1].strip(")")
            est = st.session_state.estudiantes.get(est_id)
            if est:
                # if admin profile require password
                if est.email.lower() == admin_email and not st.session_state.admin_authenticated:
                    pwd = st.text_input("Contraseña administrador", type="password")
                    if st.button("Ingresar como administrador", use_container_width=True):
                        if pwd == "Saul298":
                            st.session_state.admin_authenticated = True
                            st.session_state.estudiante = est
                            st.session_state.coach = CoachSaberPro(est)
                            st.rerun()
                        else:
                            st.error("Contraseña incorrecta")
                else:
                    st.session_state.estudiante = est
                    st.session_state.coach = CoachSaberPro(est)
                    st.rerun()
        else:
            # formulario nuevo
            nombre = st.text_input("¿Cuál es tu nombre?", placeholder="Tu nombre")
            email = st.text_input("Tu correo (opcional)", placeholder="tu@email.com")
            
            # determine resulting email for admin check
            final_email = (email or f"{nombre.lower()}@eafit.co").lower()
            is_admin_try = final_email == admin_email
            pwd = None
            if is_admin_try:
                pwd = st.text_input("Contraseña administrador", type="password")
            
            if st.button("Crear y usar este perfil", type="primary", use_container_width=True):
                if nombre:
                    if is_admin_try and pwd != "Saul298":
                        st.error("Contraseña de administrador incorrecta")
                    else:
                        estudiante = Estudiante(
                            id=str(uuid.uuid4())[:8],
                            nombre=nombre,
                            email=final_email
                        )
                        st.session_state.estudiante = estudiante
                        if is_admin_try:
                            st.session_state.admin_authenticated = True
                        st.session_state.coach = CoachSaberPro(estudiante)
                        # guardar de inmediato
                        storage.guardar_estudiante(estudiante)
                        # actualizar lista
                        st.session_state.estudiantes = storage.cargar_estudiantes()
                        st.rerun()
                else:
                    st.error("Por favor ingresa tu nombre")
    
    else:
        st.write(f"**Bienvenido, {st.session_state.estudiante.nombre}!**")
        if st.session_state.estudiante.email.lower() == admin_email and st.session_state.admin_authenticated:
            st.warning("Acceso de administrador activo")
        
        if st.button("Cambiar Estudiante", use_container_width=True):
            st.session_state.estudiante = None
            st.session_state.coach = None
            st.session_state.sesion_activa = False
            st.session_state.admin_authenticated = False
            st.rerun()
        
        st.divider()
        
        st.subheader("📊 Estado General")
        
        # Mostrar estado de competencias
        for competencia in Competencia:
            comp_estado = st.session_state.estudiante.obtener_competencia(competencia)
            emoji = {
                NivelComplejidad.BAJA: "🟢",
                NivelComplejidad.MEDIA: "🟡",
                NivelComplejidad.ALTA: "🔴"
            }
            
            col1, col2 = st.columns([1, 2])
            with col1:
                st.write(emoji[comp_estado.nivel_actual])
            with col2:
                st.write(f"**{competencia.value}**")
                st.caption(f"{comp_estado.tasa_acierto:.0f}% • {comp_estado.total_correctas}/{comp_estado.total_preguntas}")

# ============================================================================
# CONTENIDO PRINCIPAL
# ============================================================================

if st.session_state.estudiante:
    # determine if current user is admin (and authenticated)
    is_admin = (
        st.session_state.estudiante.email.lower() == "hmontoy6@eafit.edu.co"
        and st.session_state.get("admin_authenticated", False)
    )
    tabs = ["📚 Práctica", "⏱️ Simulacro", "📈 Mi Progreso", "📊 Reportes"]
    if is_admin:
        tabs.append("📥 Importar")
        tabs.append("⚙️ Admin")
    tab_practica, tab_simulacro, tab_progreso, tab_reportes, *rest = st.tabs(tabs)
    tab_importar = None
    tab_admin = None
    if is_admin:
        tab_importar = rest[0]
        tab_admin = rest[1]
    
    # ====================================================================
    # TAB 1: PRÁCTICA
    # ====================================================================
    
    with tab_practica:
        st.write("En este modo puedes aprender a tu propio ritmo, sin presión de tiempo.")
        
        col1, col2 = st.columns(2)
        
        with col1:
            competencia_practica = st.selectbox(
                "Elige la competencia a trabajar:",
                options=list(Competencia),
                format_func=lambda x: x.value,
                key="practica_competencia"
            )
        
        with col2:
            tiempo_prep = st.number_input(
                "¿Cuántos minutos quieres dedicar?",
                min_value=1,
                max_value=60,
                value=15,
                key="tiempo_practica"
            )
        
        if st.button("Comenzar Práctica", type="primary", use_container_width=True, key="btn_practica"):
            st.session_state.sesion_activa = True
            inicio_msg = st.session_state.coach.iniciar_sesion(
                modo="Práctica",
                competencia=competencia_practica,
                tiempo_preparacion=tiempo_prep
            )
            st.info(inicio_msg)
        
        # Sesión de práctica activa
        if st.session_state.sesion_activa and st.session_state.coach.sesion_activa:
            st.divider()
            st.subheader("🎯 Pregunta de Práctica")
            
            # Obtener siguiente pregunta
            if not st.session_state.pregunta_actual:
                pregunta = st.session_state.coach.seleccionar_siguiente_pregunta(
                    competencia_practica
                )
                st.session_state.pregunta_actual = pregunta
            else:
                pregunta = st.session_state.pregunta_actual
            
            if pregunta:
                # Mostrar pregunta
                st.write(f"**{pregunta.texto}**")
                st.caption(f"Tema: {pregunta.tema.title()} | Tiempo sugerido: {pregunta.tiempo_sugerido} min")
                
                # Opciones de respuesta
                st.write("**Selecciona tu respuesta:**")
                respuesta = st.radio(
                    "Opciones:",
                    options=pregunta.opciones,
                    label_visibility="collapsed"
                )
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    if st.button("Enviar Respuesta", type="primary", use_container_width=True, key="btn_enviar"):
                        # Extraer la letra de la respuesta
                        respuesta_letra = respuesta.split(")")[0]
                        
                        # Evaluar
                        es_correcta, feedback = st.session_state.coach.evaluar_respuesta(respuesta_letra)
                        
                        # Mostrar feedback
                        if es_correcta:
                            st.markdown(
                                f'<div class="feedback-box feedback-correct">{feedback}</div>',
                                unsafe_allow_html=True
                            )
                        else:
                            st.markdown(
                                f'<div class="feedback-box feedback-incorrect">{feedback}</div>',
                                unsafe_allow_html=True
                            )
                        
                        # Limpiar para siguiente pregunta
                        st.session_state.pregunta_actual = None
                        st.session_state.coach.sesion_activa.preguntas_respondidas.append({
                            "pregunta_id": pregunta.id,
                            "respuesta": respuesta_letra,
                            "es_correcta": es_correcta,
                            "tiempo": pregunta.tiempo_sugerido
                        })
                
                with col2:
                    if st.button("Otra Pregunta", use_container_width=True, key="btn_otra_practica"):
                        st.session_state.pregunta_actual = None
                        st.rerun()
            
            # Botón para terminar sesión
            st.divider()
            if st.button("Terminar Sesión de Práctica", key="btn_terminar_practica"):
                resumen, sesion = st.session_state.coach.terminar_sesion()
                st.session_state.sesion_activa = False
                
                st.success(f"✓ Sesión completada")
                st.write("### Resumen de la Sesión")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Preguntas", resumen["total_preguntas"])
                with col2:
                    st.metric("Aciertos", resumen["aciertos"])
                with col3:
                    st.metric("Errores", resumen["errores"])
                with col4:
                    st.metric("Acierto %", f"{resumen['porcentaje_acierto']:.1f}%")
                
                # Guardar para descargar luego
                st.session_state.ultima_sesion = sesion
                # persistir estudiante
                storage.guardar_estudiante(st.session_state.estudiante)
    
    # ====================================================================
    # TAB 2: SIMULACRO
    # ====================================================================
    
    with tab_simulacro:
        st.write("⏱️ **MODO SIMULACRO** - Máximo 7 minutos por pregunta")
        st.warning("En este modo, bajo presión de tiempo, trabajarás con condiciones similares al Saber Pro real.")
        
        competencia_simulacro = st.selectbox(
            "Elige la competencia a practicar:",
            options=list(Competencia),
            format_func=lambda x: x.value,
            key="simulacro_competencia"
        )
        
        if st.button("Comenzar Simulacro", type="primary", use_container_width=True, key="btn_simulacro"):
            st.session_state.sesion_activa = True
            inicio_msg = st.session_state.coach.iniciar_sesion(
                modo="Simulacro",
                competencia=competencia_simulacro
            )
            st.warning(inicio_msg)
        
        # Sesión de simulacro activa
        if st.session_state.sesion_activa and st.session_state.coach.sesion_activa:
            st.divider()
            st.subheader("⏱️ Pregunta - Tienes 7 minutos")
            
            # Obtener siguiente pregunta
            if not st.session_state.pregunta_actual:
                pregunta = st.session_state.coach.seleccionar_siguiente_pregunta(
                    competencia_simulacro
                )
                st.session_state.pregunta_actual = pregunta
            else:
                pregunta = st.session_state.pregunta_actual
            
            if pregunta:
                # Mostrar pregunta
                st.write(f"**{pregunta.texto}**")
                st.caption(f"Tema: {pregunta.tema.title()}")
                
                # Opciones de respuesta
                st.write("**Selecciona tu respuesta:**")
                respuesta = st.radio(
                    "Opciones:",
                    options=pregunta.opciones,
                    label_visibility="collapsed",
                    key=f"radio_simulacro_{pregunta.id}"
                )
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    if st.button("Enviar Respuesta", type="primary", use_container_width=True, key="btn_enviar_sim"):
                        respuesta_letra = respuesta.split(")")[0]
                        es_correcta, feedback = st.session_state.coach.evaluar_respuesta(respuesta_letra)
                        
                        if es_correcta:
                            st.markdown(
                                f'<div class="feedback-box feedback-correct">{feedback}</div>',
                                unsafe_allow_html=True
                            )
                        else:
                            st.markdown(
                                f'<div class="feedback-box feedback-incorrect">{feedback}</div>',
                                unsafe_allow_html=True
                            )
                        
                        st.session_state.pregunta_actual = None
                        st.session_state.coach.sesion_activa.preguntas_respondidas.append({
                            "pregunta_id": pregunta.id,
                            "respuesta": respuesta_letra,
                            "es_correcta": es_correcta,
                            "tiempo": 7
                        })
                
                with col2:
                    if st.button("Siguiente Pregunta", use_container_width=True, key="btn_siguiente_sim"):
                        st.session_state.pregunta_actual = None
                        st.rerun()
            
            st.divider()
            if st.button("Finalizar Simulacro", key="btn_terminar_simulacro"):
                resumen, sesion = st.session_state.coach.terminar_sesion()
                st.session_state.sesion_activa = False
                
                st.success("✓ Simulacro completado")
                st.write("### Resumen del Simulacro")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Preguntas", resumen["total_preguntas"])
                with col2:
                    st.metric("Aciertos", resumen["aciertos"])
                with col3:
                    st.metric("Errores", resumen["errores"])
                with col4:
                    st.metric("Acierto %", f"{resumen['porcentaje_acierto']:.1f}%")
                
                st.session_state.ultima_sesion = sesion
                # persistir estudiante
                storage.guardar_estudiante(st.session_state.estudiante)
    
    # ====================================================================
    # TAB 3: MI PROGRESO
    # ====================================================================
    
    with tab_progreso:
        st.subheader("📈 Tu Progreso Actual")
        
        # Mostrar estado de competencias
        for competencia in Competencia:
            comp_estado = st.session_state.estudiante.obtener_competencia(competencia)
            
            with st.container(border=True):
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.write(f"### {competencia.value}")
                
                with col2:
                    st.metric("Nivel", comp_estado.nivel_actual.value)
                
                with col3:
                    st.metric("Acierto", f"{comp_estado.tasa_acierto:.1f}%")
                
                with col4:
                    st.metric("Preguntas", f"{comp_estado.total_correctas}/{comp_estado.total_preguntas}")
                
                # Barra de progreso
                st.progress(comp_estado.tasa_acierto / 100)
                
                # Temas trabajados
                if comp_estado.temas_trabajados:
                    st.caption("📌 Temas: " + ", ".join(
                        f"{t}({c})" for t, c in comp_estado.temas_trabajados.items()
                    ))
        
        # Recomendaciones
        if st.session_state.estudiante.sesiones:
            st.divider()
            st.write("### 💡 Recomendaciones")
            recomendacion = st.session_state.coach.obtener_recomendacion_siguientes_pasos()
            st.markdown(recomendacion)
    
    # ====================================================================
    # TAB 4: REPORTES
    # ====================================================================
    
    with tab_reportes:
        st.write("Descarga tu reporte de progreso como evidencia de tu trabajo")
        
        if st.session_state.estudiante.sesiones:
            # Reporte general
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📊 Reporte General")
                reporte_general = GeneradorReportes.generar_reporte_general(st.session_state.estudiante)
                
                # Mostrar resumen
                st.write("**Resumen de Competencias:**")
                for comp, datos in reporte_general["resumen_competencias"].items():
                    col_a, col_b = st.columns([2, 1])
                    with col_a:
                        st.write(comp)
                    with col_b:
                        st.write(datos["tasa_acierto"])
                
                # Botón descargar JSON
                json_reporte = GeneradorReportes.exportar_como_json(reporte_general)
                st.download_button(
                    label="📥 Descargar JSON",
                    data=json_reporte,
                    file_name=f"reporte_general_{st.session_state.estudiante.id}.json",
                    mime="application/json"
                )
            
            with col2:
                st.subheader("📄 Reporte HTML")
                html_reporte = GeneradorReportes.generar_html_reporte(st.session_state.estudiante)
                
                st.download_button(
                    label="📥 Descargar HTML",
                    data=html_reporte,
                    file_name=f"reporte_{st.session_state.estudiante.id}.html",
                    mime="text/html"
                )
            
            # Reportes de sesiones individuales
            st.divider()
            st.write("### 📋 Sesiones Registradas")
            
            for i, sesion in enumerate(st.session_state.estudiante.sesiones):
                with st.expander(f"Sesión {i+1}: {sesion.modo} - {sesion.competencia_enfoque.value}"):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Tipo", sesion.modo)
                    with col2:
                        aciertos = sum(1 for r in sesion.preguntas_respondidas if r["es_correcta"])
                        st.metric("Aciertos", f"{aciertos}/{len(sesion.preguntas_respondidas)}")
                    with col3:
                        st.metric("Fecha", sesion.fecha_inicio.strftime("%d/%m/%Y"))
                    
                    # Generar y descargar reporte de sesión
                    html_sesion = GeneradorReportes.generar_html_reporte(st.session_state.estudiante, sesion)
                    st.download_button(
                        label=f"📥 Descargar Reporte Sesión {i+1}",
                        data=html_sesion,
                        file_name=f"sesion_{i+1}_{sesion.competencia_enfoque.value}.html",
                        mime="text/html",
                        key=f"btn_sesion_{i}"
                    )
        else:
            st.info("Completa al menos una sesión para ver reportes")
    
    # ====================================================================
    # TAB 5: IMPORTAR PREGUNTAS (solo admin)
    # ====================================================================
    if is_admin and tab_importar:
        with tab_importar:
            st.subheader("📥 Importar base de preguntas")
            st.write("Carga un archivo PDF o TXT que contenga tu banco de preguntas.")
            st.write("El sistema extraerá el texto para que puedas revisarlo y copiar/pegar definiciones de preguntas.")
            
            uploaded = st.file_uploader("Selecciona el archivo (pdf/txt)", type=["pdf", "txt"])
            if uploaded:
                file_bytes = uploaded.read()
                texto = ""
                if uploaded.type == "application/pdf":
                    try:
                        from PyPDF2 import PdfReader
                        reader = PdfReader(uploaded)
                        for page in reader.pages:
                            texto += page.extract_text() or ""
                    except Exception as e:
                        texto = f"Error extrayendo texto: {e}"
                else:
                    texto = file_bytes.decode("utf-8", errors="ignore")

                st.text_area("Texto extraído", texto, height=300)
                st.write("### ¿Cómo usar este texto?\n1. Revisa y corrige las preguntas.\n2. Copia las estructuras de Pregunta Python (ver abajo).\n3. Pega en el cuadro de texto y presiona 'Agregar'.")
                st.write("Usa el siguiente formato de ejemplo:")
                st.code("""Pregunta(
    id="FORM_GEO_NEW1",
    texto="Texto de la pregunta",
    opciones=["A) ...", "B) ...", "C) ...", "D) ..."],
    respuesta_correcta="A",
    tema="geometria",
    competencia=Competencia.FORMULACION,
    nivel=NivelComplejidad.BAJA,
    explicacion_correcta="Explicación...",
    distractores={"B": "...", "C": "...", "D": "..."},
    tiempo_sugerido=3
)""", language="python")
               
                custom = st.text_area("Pega aquí tus objetos Pregunta listos", "", height=200)
                if st.button("Agregar preguntas al banco"):
                    try:
                        # Prepare environment for exec
                        exec_env = {
                            "Pregunta": __import__("models").Pregunta,
                            "Competencia": __import__("models").Competencia,
                            "NivelComplejidad": __import__("models").NivelComplejidad
                        }
                        exec(custom, exec_env)
                        agregadas = 0
                        from questions import PREGUNTAS
                        # look for Pregunta instances in exec_env
                        for value in exec_env.values():
                            if isinstance(value, __import__("models").Pregunta):
                                PREGUNTAS.append(value)
                                agregadas += 1
                        st.success(f"Se agregaron {agregadas} preguntas al banco.")
                    except Exception as e:
                        st.error(f"Error al agregar preguntas: {e}")
    # ====================================================================
    # TAB ADMIN (solo para administrador)
    # ====================================================================
    if is_admin and tab_admin:
        with tab_admin:
            st.subheader("🔒 Panel de Administración")
            st.write("Desde aquí puedes gestionar perfiles de estudiante, ver estadísticas y progreso de los usuarios.")
            estudiantes = storage.cargar_estudiantes()

            # filtro de nombre/email
            filtro = st.text_input("🔍 Filtrar por nombre o correo")

            # preparar datos
            import pandas as pd
            rows = []
            for eid, est in estudiantes.items():
                if filtro:
                    if filtro.lower() not in est.nombre.lower() and filtro.lower() not in est.email.lower():
                        continue
                sesiones = est.sesiones or []
                total_answers = sum(len(s.preguntas_respondidas) for s in sesiones)
                total_correct = sum(
                    1
                    for s in sesiones
                    for r in s.preguntas_respondidas
                    if r.get("es_correcta")
                )
                accuracy = (total_correct / total_answers * 100) if total_answers > 0 else 0
                rows.append({
                    "id": eid,
                    "nombre": est.nombre,
                    "email": est.email,
                    "sesiones": len(sesiones),
                    "respuestas": total_answers,
                    "correctas": total_correct,
                    "accuracy": accuracy,
                })

            df = pd.DataFrame(rows)
            if not df.empty:
                st.dataframe(df)
                csv = df.to_csv(index=False).encode("utf-8")
                st.download_button(
                    "📥 Exportar CSV",
                    data=csv,
                    file_name="estudiantes.csv",
                    mime="text/csv",
                )
                st.subheader("📈 Gráficos generales")
                st.write("Acierto por usuario")
                st.bar_chart(df.set_index("nombre")["accuracy"])
                st.write("Respuestas registradas por usuario")
                st.bar_chart(df.set_index("nombre")["respuestas"])
            else:
                st.info("No hay estudiantes que coincidan con el filtro.")

            # per-user expanders
            for eid, est in estudiantes.items():
                if filtro and filtro.lower() not in est.nombre.lower() and filtro.lower() not in est.email.lower():
                    continue
                with st.expander(f"{est.nombre} ({est.email}) — id: {eid}"):
                    sesiones = est.sesiones or []
                    st.write(f"Sesiones registradas: {len(sesiones)}")
                    total_preg = sum(len(s.preguntas_respondidas) for s in sesiones)
                    total_aciertos = sum(
                        1
                        for s in sesiones
                        for r in s.preguntas_respondidas
                        if r.get("es_correcta")
                    )
                    perc = (total_aciertos / total_preg * 100) if total_preg > 0 else 0
                    st.write(f"Acierto global: {perc:.1f}%")
                    for comp, estado in est.competencias.items():
                        st.write(f"  - {comp.value}: {estado.nivel_actual.value}, {estado.tasa_acierto:.1f}%")
                    if st.button("Eliminar este usuario", key=f"del_{eid}"):
                        if eid == st.session_state.estudiante.id:
                            storage.eliminar_estudiante(eid)
                            st.session_state.estudiante = None
                            st.session_state.coach = None
                            st.session_state.sesion_activa = False
                            st.rerun()
                        else:
                            storage.eliminar_estudiante(eid)
                            st.success(f"Estudiante {est.nombre} eliminado")
                            st.rerun()

            # overall platform statistics
            total_students = len(estudiantes)
            total_sessions = sum(len(est.sesiones) for est in estudiantes.values())
            total_answers = sum(
                len(s.preguntas_respondidas) for est in estudiantes.values() for s in est.sesiones
            )
            total_correct = sum(
                1
                for est in estudiantes.values()
                for s in est.sesiones
                for r in s.preguntas_respondidas
                if r.get("es_correcta")
            )
            st.markdown("---")
            st.subheader("📊 Estadísticas de uso")
            st.write(f"Número de estudiantes: **{total_students}**")
            st.write(f"Total de sesiones: **{total_sessions}**")
            if total_answers > 0:
                st.write(f"Acierto general: **{total_correct/total_answers*100:.1f}%**")
            else:
                st.write("Acierto general: **N/A**")

            # análisis adicional: promedio por competencia
            competencias = {c: [] for c in Competencia}
            fechas = []
            for est in estudiantes.values():
                for comp_enum, estado in est.competencias.items():
                    competencias[comp_enum].append(estado.tasa_acierto)
                for s in est.sesiones or []:
                    if s.fecha_inicio:
                        fechas.append(s.fecha_inicio.date())
            if competencias:
                comp_avg = {c.value: (sum(v)/len(v) if v else 0) for c, v in competencias.items()}
                st.write("### 🎯 Promedio de acierto por competencia")
                st.bar_chart(pd.DataFrame.from_dict(comp_avg, orient='index', columns=['accuracy']))
            # timeline de sesiones
            if fechas:
                import collections
                counter = collections.Counter(fechas)
                df_dates = pd.DataFrame.from_dict(counter, orient='index', columns=['count'])
                df_dates.index = pd.to_datetime(df_dates.index)
                df_dates = df_dates.sort_index()
                st.write("### 📅 Sesiones por fecha")
                st.line_chart(df_dates)
