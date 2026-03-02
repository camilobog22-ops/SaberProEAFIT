# 🎓 SaberProEAFIT Coach - Sistema Inteligente de Razonamiento Cuantitativo

> Un agente conversacional empático para mejorar competencias matemáticas en el módulo de Razonamiento Cuantitativo del Examen Saber Pro

## ✨ Características Principales

### 1. **Sistema de Leveling Adaptativo**
- ✅ Identificación automática del nivel de estudiante (Bajo → Medio → Alto)
- ✅ Progresión inteligente: 2 respuestas correctas consecutivas = subir nivel
- ✅ Sistema independiente para 3 competencias:
  - **Interpretación**: Lectura y análisis de datos
  - **Formulación**: Planteamiento de problemas (Geometría, Trigonometría, Álgebra)
  - **Argumentación**: Razonamiento lógico y deductivo

### 2. **Dos Modos de Aprendizaje**

#### 📚 Modo Práctica
- Sin presión de tiempo
- El estudiante elige duración de sesión (1-60 minutos)
- Retroalimentación detallada y empática
- Explicación de errores comunes y distractores
- Ideal para aprendizaje profundo

#### ⏱️ Modo Simulacro
- Máximo 7 minutos por pregunta (como en Saber Pro real)
- Condiciones de presión similares al examen
- Evaluación bajo estrés temporal
- Preparación realista

### 3. **Agente Conversacional Empático**
- 💬 Retroalimentación personalizada y motivadora
- 🎯 Explicación de distractores (por qué cada opción es incorrecta)
- 🔄 Sugerencias específicas para mejorar
- ⚡ Motivación adaptada al desempeño

### 4. **Reportes Profesionales**
- 📊 Reportes HTML descargables con diseño profesional
- 📋 Exportación JSON para análisis adicional
- 🎓 Evidencia del progreso por competencia
- 📈 Seguimiento de sesiones individuales

## 🏗️ Arquitectura del Sistema

```
SaberProEAFIT/
├── streamlit_app.py        # Interfaz principal (Streamlit)
├── models.py               # Estructuras de datos (Estudiante, Competencias, Preguntas)
├── coach_agent.py          # Lógica del agente inteligente
├── questions.py            # Banco de preguntas Saber Pro
├── reports.py              # Generador de reportes HTML/JSON
└── requirements.txt        # Dependencias
```

### 📦 Módulos Principales

#### **models.py**
- `Competencia`: Enum de las 3 competencias (Interpretación, Formulación, Argumentación)
- `NivelComplejidad`: Enum de niveles (Baja, Media, Alta)
- `Pregunta`: Modelo de pregunta con explicaciones y distractores
- `CompetenciaEstudiante`: Progreso en cada competencia
- `Estudiante`: Perfil completo del estudiante
- `Sesion`: Registro de actividad de estudio

#### **coach_agent.py**
- `CoachSaberPro`: Agente principal que:
  - Selecciona preguntas según nivel adaptativo
  - Evalúa respuestas con empatía
  - Gestiona progresión de niveles
  - Genera recomendaciones personalizadas

#### **questions.py**
- Banco de preguntas categorizadas por:
  - Competencia (Interpretación, Formulación, Argumentación)
  - Nivel (Baja, Media, Alta)
  - Tema (Geometría, Trigonometría, Álgebra, Estadística, Lógica)
- Cada pregunta incluye:
  - Explicación correcta
  - Análisis de distractores
  - Tiempo sugerido

#### **reports.py**
- Generación de reportes en HTML con diseño profesional
- Exportación a JSON
- Visualización de progreso por competencia

## 🚀 Cómo Ejecutar

### Instalación
```bash
pip install -r requirements.txt
```

### Iniciar la aplicación
```bash
streamlit run streamlit_app.py
```

La aplicación se abrirá en `http://localhost:8501`

## 📚 Flujo de Uso

### Para Estudiantes

1. **Ingreso**: Proporciona tu nombre y correo
2. **Selecciona modo**: Práctica o Simulacro
3. **Elige competencia**: Interpretación, Formulación o Argumentación
4. **Responde preguntas**: El sistema se adapta a tu nivel
5. **Recibe feedback**: Explicaciones detalladas de errores
6. **Descarga reportes**: Evidencia de tu progreso

### Para Profesores

**En la Tab de Reportes, puedes:**
- Ver resumen general del estudiante
- Descargar reportes HTML profesionales
- Acceder a JSON para análisis avanzado
- Revisar sesiones individuales
- Obtener evidencia del trabajo realizado

## 🎯 Sistema de Progresión

### Leveling por Competencia
```
Nivel Bajo → 2 aciertos consecutivos → Nivel Medio
Nivel Medio → 2 aciertos consecutivos → Nivel Alto
Nivel Alto → Consolidación
```

### Métricas de Seguimiento
- **Tasa de Acierto**: Porcentaje de respuestas correctas
- **Racha Actual**: Respuestas correctas consecutivas
- **Temas Trabajados**: Cantidad de preguntas por tema
- **Último Intento**: Fecha de la última actividad

## 👨‍💼 Características para Profesores

### Dashboard de Gestión
- Monitoreo de progreso por competencia
- Identificación de áreas débiles
- Análisis de tasa de acierto
- Recomendaciones automáticas

### Reportes Descargables
- Reporte general completo (HTML/JSON)
- Reportes de sesión individual
- Evidencia de actividad para registro
- Gráficas de progreso

## 🧠 Inteligencia del Agente

### Selección Adaptativa de Preguntas
- Ajusta nivel automáticamente según desempeño
- Prioriza temas menos trabajados
- Evita repetir preguntas en la misma sesión
- Mantiene variedad pedagógica

### Retroalimentación Empática
- Celebra aciertos con motivación
- Explica errores sin desanimar
- Identifica patrones de error
- Sugiere estrategias de mejora

### Gestión de Emociones
- Mensajes personalizados según progreso
- Celebraciones en cambios de nivel
- Lenguaje positivo y motivador
- Presión adaptada al nivel del estudiante

## 📊 Reportes Incluyen

### Información del Estudiante
- Nombre, ID, fecha de registro
- Emails para contacto

### Estadísticas Generales
- Total de sesiones
- Preguntas respondidas
- Tasa de acierto general

### Por Competencia
- Nivel actual alcanzado
- Porcentaje de acierto
- Preguntas correctas/totales
- Racha actual
- Temas trabajados

## 🔧 Personalización Futura

El sistema está diseñado para expandirse:

1. **Más preguntas**: Agregar gradualmente al `questions.py`
2. **Nuevos temas**: Agregar temas a `TEMAS` en `models.py`
3. **Feedback mejorado**: Expandir mensajes en `coach_agent.py`
4. **Análisis AI**: Integrar Claude u otro LLM para feedback dinámico
5. **Gamificación**: Agregar insignias, puntos, tablas de clasificación

## 📝 Ejemplo de una Sesión

```
Estudiante: Juan Rodríguez
Sesión: Práctica - Formulación (15 min)

Pregunta 1 (Geometría - Nivel Bajo):
→ "Un rectángulo tiene base 8 cm y altura 5 cm. ¿Cuál es su área?"
→ Juan responde: C (40 cm²)
✓ CORRECTO: "¡Excelente! Entendiste bien este concepto..."

Pregunta 2 (Geometría - Nivel Bajo):
→ "¿Cuál es el área de un triángulo con base 6 cm y altura 4 cm?"
→ Juan responde: C (24 cm²)
✗ INCORRECTO: "No es esa la respuesta, pero no te preocupes..."
→ Explicación: "El área de un triángulo es (base × altura) / 2 = 12 cm²"
→ Sugerencia: "Recuerda que siempre debes DIVIDIR entre 2"

Pregunta 3 (Trigonometría - Nivel Bajo):
→ Juan responde correctamente
✓ CORRECTO: Juan sube a Nivel Medio en Formulación

Reporte de Sesión:
- Total: 3 preguntas
- Aciertos: 2/3 (66.7%)
- Competencia: Formulación
- Nuevo Nivel: Medio
```

## 📖 Basado en Marcos ICFES

El sistema consulta y se basa en:
- Guía de Orientación Saber Pro 2024-2025
- Marco de Referencia Razonamiento Cuantitativo
- Ejemplos de preguntas explicadas
- Cuadernillos de preguntas reales

## 💡 Ventajas del Sistema

✅ **Adaptativo**: Se ajusta al nivel de cada estudiante
✅ **Motivador**: Feedback empático y positivo
✅ **Eficiente**: Enfoque en áreas débiles
✅ **Transparente**: Reportes claros para profesores
✅ **Escalable**: Fácil agregar preguntas y temas
✅ **Educativo**: Explica conceptos, no solo da respuestas

---

**Versión**: 1.0  
**Última actualización**: Marzo 2026  
**Institución**: EAFIT
