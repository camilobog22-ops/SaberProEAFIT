"""
Agente Coach - Gestiona la lógica de coaching inteligente para Saber Pro
"""
import random
from datetime import datetime
from typing import Tuple, Optional
from models import (
    Estudiante, Competencia, NivelComplejidad, Pregunta, CompetenciaEstudiante, Sesion
)
from questions import obtener_preguntas_por_competencia_y_nivel, obtener_pregunta_por_id

class CoachSaberPro:
    """Agente coach que gestiona la tutoría adaptativa y empática"""
    
    def __init__(self, estudiante: Estudiante):
        self.estudiante = estudiante
        self.sesion_activa: Optional[Sesion] = None
        self.pregunta_actual: Optional[Pregunta] = None
        self.preguntas_respondidas_sesion = set()
        
    # ========================================================================
    # SELECCIÓN INTELIGENTE DE PREGUNTAS
    # ========================================================================
    
    def seleccionar_siguiente_pregunta(self, competencia: Competencia) -> Pregunta:
        """
        Selecciona la siguiente pregunta de forma adaptativa según el nivel del estudiante.
        Considera:
        - Nivel actual de competencia
        - Progresión (si va a subir de nivel)
        - Variedad de temas
        """
        comp_estado = self.estudiante.obtener_competencia(competencia)
        nivel_actual = comp_estado.nivel_actual
        
        # Obtener preguntas disponibles para el nivel
        preguntas_disponibles = obtener_preguntas_por_competencia_y_nivel(
            competencia, nivel_actual
        )
        
        # Filtrar preguntas ya respondidas en esta sesión
        preguntas_nuevas = [
            p for p in preguntas_disponibles
            if p.id not in self.preguntas_respondidas_sesion
        ]
        
        # Si todas las preguntas del nivel ya se respondieron, permitir repetición
        if not preguntas_nuevas:
            preguntas_nuevas = preguntas_disponibles
        
        # Priorizar temas menos trabajados
        pregunta = self._priorizar_por_tema_menos_trabajado(preguntas_nuevas, comp_estado)
        
        self.pregunta_actual = pregunta
        self.preguntas_respondidas_sesion.add(pregunta.id)
        
        return pregunta
    
    def _priorizar_por_tema_menos_trabajado(self, preguntas: list, comp_estado: CompetenciaEstudiante) -> Pregunta:
        """Selecciona una pregunta de temas menos trabajados para mejor cobertura"""
        # Ordenar temas por cantidad de veces trabajados (menos trabajados primero)
        temas_por_frecuencia = sorted(
            comp_estado.temas_trabajados.items(),
            key=lambda x: x[1]
        )
        
        temas_menos_trabajados = [t[0] for t in temas_por_frecuencia[:2]]
        
        # Priorizar preguntas de temas menos trabajados
        preguntas_priorizadas = [p for p in preguntas if p.tema in temas_menos_trabajados]
        
        if preguntas_priorizadas:
            return random.choice(preguntas_priorizadas)
        
        return random.choice(preguntas)
    
    # ========================================================================
    # EVALUACIÓN Y RETROALIMENTACIÓN
    # ========================================================================
    
    def evaluar_respuesta(self, respuesta_user: str) -> Tuple[bool, str]:
        """
        Evalúa la respuesta del estudiante y retorna:
        - (bool) Si es correcta
        - (str) Mensaje de retroalimentación empática
        """
        if not self.pregunta_actual:
            return False, "Error: No hay pregunta activa"
        
        pregunta = self.pregunta_actual
        es_correcta = respuesta_user.upper() == pregunta.respuesta_correcta
        
        # Registrar en competencia
        comp_estado = self._obtener_competencia_pregunta()
        
        # Registrar tema trabajado
        if pregunta.tema not in comp_estado.temas_trabajados:
            comp_estado.temas_trabajados[pregunta.tema] = 0
        comp_estado.temas_trabajados[pregunta.tema] += 1
        
        if es_correcta:
            comp_estado.registrar_acierto()
            feedback = self._generar_feedback_positivo(comp_estado, pregunta)
            
            # Verificar si sube de nivel
            if comp_estado.subir_nivel():
                feedback += f"\n\n🎉 ¡Felicitaciones! Has subido al nivel **{comp_estado.nivel_actual.value}**"
        else:
            comp_estado.registrar_error()
            feedback = self._generar_feedback_negativo(respuesta_user, pregunta, comp_estado)
        
        return es_correcta, feedback
    
    def _generar_feedback_positivo(self, comp_estado: CompetenciaEstudiante, pregunta: Pregunta) -> str:
        """Genera feedback empático y motivador para respuesta correcta"""
        motivaciones = [
            "¡Excelente! Entendiste bien este concepto.",
            "¡Correcto! Vas por muy buen camino.",
            "¡Perfecto! Ese es el pensamiento matemático que necesitas.",
            "¡Bravo! Cada respuesta correcta te acerca a dominar esta competencia.",
            "¡Así es! Muy bien razonado.",
        ]
        
        feedback = random.choice(motivaciones)
        feedback += f"\n\n**Explicación:** {pregunta.explicacion_correcta}"
        
        if comp_estado.correctas_consecutivas > 2:
            feedback += f"\n\n📈 Llevas {comp_estado.correctas_consecutivas} respuestas correctas consecutivas. ¡Mantén el ritmo!"
        
        return feedback
    
    def _generar_feedback_negativo(self, respuesta_user: str, pregunta: Pregunta, comp_estado: CompetenciaEstudiante) -> str:
        """Genera feedback empático que ayuda a entender el error sin desanimar"""
        feedback = "No es esa la respuesta correcta, pero no te preocupes. Estos ejercicios son para aprender. 💡\n\n"
        
        # Proporcionar información sobre el distractor elegido
        if respuesta_user.upper() in pregunta.distractores:
            feedback += f"**Por qué no es '{respuesta_user.upper()}':** {pregunta.distractores[respuesta_user.upper()]}\n\n"
        
        feedback += f"**La respuesta correcta es '{pregunta.respuesta_correcta}':**\n{pregunta.explicacion_correcta}\n\n"
        
        # Dar sugerencia para aprender
        feedback += "**💡 Consejo:** Revisa este concepto. En trabajos similares, busca:\n"
        
        if pregunta.tema == "geometria":
            feedback += "- Identificar correctamente la fórmula (área, perímetro, volumen)\n"
            feedback += "- Asegúrate de usar las unidades correctas\n"
            feedback += "- Verifica que hayas calculado lo que pregunta, no algo diferente"
        elif pregunta.tema == "trigonometria":
            feedback += "- Recuerda: sen = opuesto/hipotenusa, cos = adyacente/hipotenusa, tan = opuesto/adyacente\n"
            feedback += "- Identifica bien cuál es el cateto opuesto y cuál el adyacente\n"
            feedback += "- Revisa el teorema de Pitágoras si es un triángulo rectángulo"
        elif pregunta.tema == "estadistica":
            feedback += "- Lee cuidadosamente qué te pide (porcentaje, cantidad, etc.)\n"
            feedback += "- Calcula paso a paso sin saltar operaciones\n"
            feedback += "- Verifica que tu respuesta tenga sentido"
        elif pregunta.tema == "logica":
            feedback += "- Sigue la cadena lógica paso a paso\n"
            feedback += "- No hagas suposiciones; solo sigue lo que dicen las premisas\n"
            feedback += "- Valida tu conclusión: ¿Es forzada por las premisas?"
        
        return feedback
    
    def _obtener_competencia_pregunta(self) -> CompetenciaEstudiante:
        """Obtiene la competencia de la pregunta actual"""
        if not self.pregunta_actual:
            return None
        return self.estudiante.obtener_competencia(self.pregunta_actual.competencia)
    
    # ========================================================================
    # GESTIÓN DE SESIONES
    # ========================================================================
    
    def iniciar_sesion(self, modo: str, competencia: Competencia, tiempo_preparacion: Optional[int] = None) -> str:
        """Inicia una nueva sesión de estudio"""
        self.sesion_activa = Sesion(
            id=f"SES_{self.estudiante.id}_{datetime.now().timestamp()}",
            estudiante_id=self.estudiante.id,
            modo=modo,
            competencia_enfoque=competencia,
            fecha_inicio=datetime.now()
        )
        
        self.preguntas_respondidas_sesion = set()
        
        mensaje = f"🎓 **{modo} - {competencia.value}**\n\n"
        
        if modo == "Práctica":
            if tiempo_preparacion:
                mensaje += f"Vamos a trabajar durante **{tiempo_preparacion} minutos**. "
            else:
                mensaje += "Puedes tomar el tiempo que necesites. "
            mensaje += "Recuerda: el objetivo es aprender, no solo acertar. 📚"
        else:  # Simulacro
            mensaje += "⏱️ **SIMULACRO - Máximo 7 minutos por pregunta**\n"
            mensaje += "Esto simula las condiciones reales del Saber Pro. ¡Vamos!"
        
        return mensaje
    
    def terminar_sesion(self) -> dict:
        """Termina la sesión activa y genera un resumen"""
        if not self.sesion_activa:
            return None
        
        self.sesion_activa.fecha_fin = datetime.now()
        self.estudiante.sesiones.append(self.sesion_activa)
        
        resumen = {
            "competencia": self.sesion_activa.competencia_enfoque.value,
            "modo": self.sesion_activa.modo,
            "total_preguntas": len(self.sesion_activa.preguntas_respondidas),
            "aciertos": sum(1 for r in self.sesion_activa.preguntas_respondidas if r["es_correcta"]),
            "errores": sum(1 for r in self.sesion_activa.preguntas_respondidas if not r["es_correcta"]),
        }
        
        if resumen["total_preguntas"] > 0:
            resumen["porcentaje_acierto"] = (resumen["aciertos"] / resumen["total_preguntas"]) * 100
        else:
            resumen["porcentaje_acierto"] = 0
        
        sesion_activa = self.sesion_activa
        self.sesion_activa = None
        
        return resumen, sesion_activa
    
    # ========================================================================
    # INFORMACIÓN Y DIAGNÓSTICO
    # ========================================================================
    
    def obtener_estado_competencias(self) -> str:
        """Retorna un resumen del estado en todas las competencias"""
        mensaje = "📊 **Tu Estado Actual en Razonamiento Cuantitativo:**\n\n"
        
        for competencia in Competencia:
            comp_estado = self.estudiante.obtener_competencia(competencia)
            emoji_nivel = {
                NivelComplejidad.BAJA: "🟢",
                NivelComplejidad.MEDIA: "🟡",
                NivelComplejidad.ALTA: "🔴"
            }
            
            mensaje += f"{emoji_nivel[comp_estado.nivel_actual]} **{competencia.value}**\n"
            mensaje += f"   • Nivel: {comp_estado.nivel_actual.value}\n"
            mensaje += f"   • Tasa de acierto: {comp_estado.tasa_acierto:.1f}%\n"
            mensaje += f"   • Preguntas: {comp_estado.total_correctas}/{comp_estado.total_preguntas}\n"
            mensaje += f"   • Racha: {comp_estado.correctas_consecutivas} correctas\n\n"
        
        return mensaje
    
    def obtener_recomendacion_siguientes_pasos(self) -> str:
        """Proporciona recomendaciones basadas en el desempeño"""
        mensaje = "💡 **Recomendaciones Personalizadas:**\n\n"
        
        competencia_mas_debil = min(
            Competencia,
            key=lambda c: self.estudiante.obtener_competencia(c).tasa_acierto
        )
        
        estado_debil = self.estudiante.obtener_competencia(competencia_mas_debil)
        
        mensaje += f"🎯 **Enfoque principal:** {competencia_mas_debil.value}\n"
        mensaje += f"   Tu tasa de acierto es {estado_debil.tasa_acierto:.1f}%. "
        mensaje += "Concentrémonos en mejorar esto.\n\n"
        
        if estado_debil.nivel_actual == NivelComplejidad.BAJA:
            mensaje += "   → Estás comenzando. Es normal tener dudas. Sigue practicando.\n"
        elif estado_debil.nivel_actual == NivelComplejidad.MEDIA:
            mensaje += "   → Ya dominas lo básico. Vamos a aumentar la dificultad.\n"
        else:
            mensaje += "   → ¡Estás en el nivel más alto! Sigue desafiándote.\n"
        
        return mensaje
