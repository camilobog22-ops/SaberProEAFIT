"""
Modelos de datos para el sistema de coaching Saber Pro
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from enum import Enum

class Competencia(Enum):
    """Las 3 competencias principales del módulo de Razonamiento Cuantitativo"""
    INTERPRETACION = "Interpretación"
    FORMULACION = "Formulación"
    ARGUMENTACION = "Argumentación"

class NivelComplejidad(Enum):
    """Niveles de complejidad de las preguntas"""
    BAJA = "Baja"
    MEDIA = "Media"
    ALTA = "Alta"

@dataclass
class Tema:
    """Tema específico dentro de una competencia"""
    nombre: str
    descripcion: str
    competencia: Competencia

# Temas principales
TEMAS = {
    "geometria": Tema("Geometría", "Áreas, perímetros, volúmenes, propiedades geométricas", Competencia.FORMULACION),
    "trigonometria": Tema("Trigonometría", "Funciones trigonométricas, ángulos, triángulos", Competencia.FORMULACION),
    "algebra": Tema("Álgebra", "Ecuaciones, funciones, polinomios", Competencia.FORMULACION),
    "estadistica": Tema("Estadística", "Probabilidad, análisis de datos, interpretación de gráficos", Competencia.INTERPRETACION),
    "logica": Tema("Lógica matemática", "Razonamiento deductivo, proposiciones, argumentación", Competencia.ARGUMENTACION),
}

@dataclass
class Pregunta:
    """Modelo de una pregunta Saber Pro"""
    id: str
    texto: str
    opciones: List[str]  # A, B, C, D
    respuesta_correcta: str  # La letra correcta (A, B, C o D)
    tema: str  # clave en TEMAS
    competencia: Competencia
    nivel: NivelComplejidad
    explicacion_correcta: str
    distractores: dict  # {opción: por_qué_es_incorrecto}
    tiempo_sugerido: int  # en minutos

@dataclass
class CompetenciaEstudiante:
    """Progreso de un estudiante en una competencia específica"""
    competencia: Competencia
    nivel_actual: NivelComplejidad = NivelComplejidad.BAJA
    correctas_consecutivas: int = 0  # Conteo para subir nivel
    total_preguntas: int = 0
    total_correctas: int = 0
    preguntas_respondidas: List[str] = field(default_factory=list)  # IDs de preguntas
    temas_trabajados: dict = field(default_factory=dict)  # {tema: cantidad_preguntas}
    fecha_ultimo_intento: Optional[datetime] = None

    @property
    def tasa_acierto(self) -> float:
        """Porcentaje de respuestas correctas"""
        if self.total_preguntas == 0:
            return 0
        return (self.total_correctas / self.total_preguntas) * 100

    def subir_nivel(self):
        """Sube el nivel de complejidad si se cumplen condiciones"""
        if self.correctas_consecutivas >= 2:
            if self.nivel_actual == NivelComplejidad.BAJA:
                self.nivel_actual = NivelComplejidad.MEDIA
            elif self.nivel_actual == NivelComplejidad.MEDIA:
                self.nivel_actual = NivelComplejidad.ALTA
            self.correctas_consecutivas = 0
            return True
        return False

    def registrar_acierto(self):
        """Registra una respuesta correcta"""
        self.total_correctas += 1
        self.total_preguntas += 1
        self.correctas_consecutivas += 1
        self.fecha_ultimo_intento = datetime.now()

    def registrar_error(self):
        """Registra una respuesta incorrecta"""
        self.total_preguntas += 1
        self.correctas_consecutivas = 0
        self.fecha_ultimo_intento = datetime.now()

@dataclass
class Sesion:
    """Sesión de estudio de un estudiante"""
    id: str
    estudiante_id: str
    modo: str  # "Práctica" o "Simulacro"
    competencia_enfoque: Competencia
    fecha_inicio: datetime
    fecha_fin: Optional[datetime] = None
    preguntas_respondidas: List[dict] = field(default_factory=list)
    tiempo_total: int = 0  # en minutos
    
    def agregar_respuesta(self, pregunta_id: str, respuesta: str, es_correcta: bool, tiempo: int):
        """Registra una respuesta dada en la sesión"""
        self.preguntas_respondidas.append({
            "pregunta_id": pregunta_id,
            "respuesta": respuesta,
            "es_correcta": es_correcta,
            "tiempo": tiempo
        })

@dataclass
class Estudiante:
    """Modelo de un estudiante"""
    id: str
    nombre: str
    email: str
    fecha_registro: datetime = field(default_factory=datetime.now)
    competencias: dict = field(default_factory=lambda: {
        Competencia.INTERPRETACION: CompetenciaEstudiante(Competencia.INTERPRETACION),
        Competencia.FORMULACION: CompetenciaEstudiante(Competencia.FORMULACION),
        Competencia.ARGUMENTACION: CompetenciaEstudiante(Competencia.ARGUMENTACION),
    })
    sesiones: List[Sesion] = field(default_factory=list)
    
    def obtener_competencia(self, competencia: Competencia) -> CompetenciaEstudiante:
        """Obtiene el estado de una competencia específica"""
        return self.competencias[competencia]

    def generar_reporte(self) -> dict:
        """Genera un reporte del progreso del estudiante"""
        reporte = {
            "nombre": self.nombre,
            "fecha_generacion": datetime.now().isoformat(),
            "competencias": {}
        }
        
        for comp, estado in self.competencias.items():
            reporte["competencias"][comp.value] = {
                "nivel_actual": estado.nivel_actual.value,
                "tasa_acierto": f"{estado.tasa_acierto:.1f}%",
                "total_preguntas": estado.total_preguntas,
                "total_correctas": estado.total_correctas,
                "temas_trabajados": estado.temas_trabajados
            }
        
        return reporte
