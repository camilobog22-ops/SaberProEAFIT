# 🚀 Guía Rápida - SaberProEAFIT Coach

## 1️⃣ Primeros Pasos

### Instalar Dependencias
```bash
cd /workspaces/SaberProEAFIT
pip install -r requirements.txt
```

### Ejecutar la Aplicación
```bash
streamlit run streamlit_app.py
```

Abre tu navegador en: `http://localhost:8501`

---

## 2️⃣ Cómo Usar Como Estudiante

### Inicio de Sesión
1. Ingresa tu **nombre completo** en el sidebar
2. (Opcional) Ingresa tu correo
3. Haz clic en "Iniciar Sesión"

### Seleccionar Modo y Competencia

#### 📚 Modo Práctica (Recomendado para aprender)
- Tiempo flexible: tú eliges cuántos minutos
- Haz clic en "Comenzar Práctica"
- Selecciona la competencia:
  - **Interpretación**: Lectura y análisis de datos
  - **Formulación**: Geometría, Trigonometría (área débil)
  - **Argumentación**: Lógica matemática

#### ⏱️ Modo Simulacro (Para entrenamiento final)
- 7 minutos máximo por pregunta
- Simula condiciones reales del Saber Pro
- Presión de tiempo incluida

### Durante la Sesión
1. **Lee la pregunta** cuidadosamente
2. **Selecciona tu respuesta** de las 4 opciones (A, B, C, D)
3. **Haz clic en "Enviar Respuesta"**
4. **Lee el feedback**:
   - ✅ Si aciertas: Celebración + explicación
   - ❌ Si fallas: Explicación empática + análisis de errores
5. **Continúa con "Otra Pregunta"** o **Finaliza la sesión**

### Ver Tu Progreso
- Abre la tab **"📈 Mi Progreso"**
- Ve tu nivel en cada competencia (🟢 Bajo, 🟡 Medio, 🔴 Alto)
- Lee las recomendaciones personalizadas

### Descargar Reportes
- Abre la tab **"📊 Reportes"**
- Descarga tu reporte HTML (profesional, para compartir)
- O descarga JSON (para análisis técnico)
- Toma captura para enviarlo como evidencia

---

## 3️⃣ Cómo Usar Como Profesor

### Ver Progreso de Estudiantes

**Opción 1: Estudiante accede a tu clase**
1. Cada estudiante inicia su propia sesión
2. Realiza práctica/simulacro en tu clase
3. Al terminar: "Descargar Reporte"

**Opción 2: Revisar en Reportes**
1. Tab "📊 Reportes"
2. Descarga HTML profesional
3. Revisa competencias, tasa de acierto, sesiones

### Usar Reportes Como Evidencia
- 📊 **Reporte General**: Resumen de todas las competencias
- 📋 **Reportes de Sesión**: Detalle de cada sesión
- 🎯 **Métricas**: Nivel actual, aciertos, temas trabajados
- 🎨 **Diseño profesional**: Lista para presentar directivos

---

## 4️⃣ Estructura de Competencias

### Interpretación
- **Temas**: Estadística, análisis de datos, gráficos
- **Objetivo**: Leer información matemática correctamente
- **Inicio**: Nivel Bajo

### Formulación ⭐ (Área crítica)
- **Temas**: Geometría, Trigonometría, Álgebra
- **Objetivo**: Plantear correctamente problemas matemáticos
- **Enfoque**: Geometría y Trigonometría (en la que más fallan)
- **Inicio**: Nivel Bajo

### Argumentación
- **Temas**: Lógica matemática, razonamiento deductivo
- **Objetivo**: Argumentar matemáticamente
- **Inicio**: Nivel Bajo

---

## 5️⃣ Sistema de Leveling

### Cómo Subes de Nivel
```
Responde 2 preguntas correctas consecutivas
            ↓
🎉 ¡Subes de nivel!
```

### Niveles
- 🟢 **Bajo**: Conceptos básicos
- 🟡 **Medio**: Aplicación de conceptos
- 🔴 **Alto**: Análisis y síntesis profunda

---

## 6️⃣ El Agente Inteligente

### ¿Cómo selecciona preguntas?
1. Mira tu nivel actual en la competencia
2. Elige preguntas de ese nivel
3. Prioriza temas en los que practicaste menos
4. Evita repetir en la misma sesión

### ¿Cómo da feedback?
- ✅ **Aciertos**: Valida, motiva, explica el concepto
- ❌ **Errores**: Explica por qué el distractor es incorrecto, enseña el concepto
- 📈 **Racha**: Celebra cuando llevas 3+ correctas

### ¿Por qué es empático?
- No presiona con errores
- Explica lo que se debe aprender
- Celebra el progreso pequeño
- Adapta el tono a tu desempeño

---

## 7️⃣ Archivos del Sistema

| Archivo | Propósito |
|---------|-----------|
| `streamlit_app.py` | Interfaz gráfica |
| `models.py` | Estructuras de datos |
| `coach_agent.py` | Lógica inteligente |
| `questions.py` | Banco de preguntas |
| `reports.py` | Generador de reportes |
| `requirements.txt` | Dependencias |
| `README.md` | Documentación completa |

---

## 8️⃣ Expansión Futura

### Puedes agregar más preguntas en `questions.py`
```python
Pregunta(
    id="FORM_GEO_M_003",
    texto="Tu pregunta aquí...",
    opciones=["A) ...", "B) ...", "C) ...", "D) ..."],
    respuesta_correcta="A",
    tema="geometria",
    competencia=Competencia.FORMULACION,
    nivel=NivelComplejidad.MEDIA,
    explicacion_correcta="...",
    distractores={"B": "...", "C": "...", "D": "..."},
    tiempo_sugerido=3
)
```

---

## 9️⃣ Troubleshooting

### "No veo el reporte"
→ Necesitas completar al menos una sesión primero

### "Las preguntas se repiten"
→ Normal si terminas todas las preguntas de un nivel (el sistema repite)

### "Quiero subir de nivel más rápido"
→ El sistema sólo sube con 2 aciertos consecutivos (es por diseño pedagógico)

### "¿Cómo agrego más preguntas?"
→ Edita `questions.py` y agrega instancias de `Pregunta()`

---

## 🔟 Contacto y Soporte

- **Profesor**: Tu nombre
- **Institución**: EAFIT
- **Sistema**: SaberProEAFIT Coach v1.0
- **Última actualización**: Marzo 2026

---

¡Bienvenido a SaberProEAFIT Coach! 🎓
