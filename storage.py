import json
import os
from datetime import datetime
from typing import Dict

from models import Estudiante, Competencia, CompetenciaEstudiante, Sesion, NivelComplejidad

STORAGE_PATH = os.path.join(os.path.dirname(__file__), "data")
FILE_ESTUDIANTES = os.path.join(STORAGE_PATH, "estudiantes.json")


def _ensure_dir():
    if not os.path.isdir(STORAGE_PATH):
        os.makedirs(STORAGE_PATH)


def _enum_to_value(obj):
    # convert enum to its value string
    if hasattr(obj, "value"):
        return obj.value
    return obj


from collections.abc import Mapping
from enum import Enum

def _serialize(obj):
    """Recursively convert dataclasses/enums/datetime into JSON-serializable types"""
    # handle enum values directly
    if isinstance(obj, Enum):
        return obj.value
    # handle mapping types including mappingproxy
    if isinstance(obj, Mapping):
        newdict = {}
        for k, v in obj.items():
            # convert enum keys to str
            if isinstance(k, Enum):
                key = k.value
            else:
                key = str(k)
            newdict[key] = _serialize(v)
        return newdict
    if isinstance(obj, list):
        return [_serialize(v) for v in obj]
    if isinstance(obj, datetime):
        return obj.isoformat()
    if hasattr(obj, "__dict__"):
        # avoid recursing into enum internals
        if isinstance(obj, Enum):
            return obj.value
        return _serialize(obj.__dict__)
    try:
        return _enum_to_value(obj)
    except Exception:
        return obj


def _deserialize_estudiante(d: dict) -> Estudiante:
    """Reconstruye Estudiante desde dict generado con _serialize"""
    # reconstruct competencias
    comps = {}
    for comp_key, state in d.get("competencias", {}).items():
        comp_enum = Competencia(comp_key)
        comp_estado = CompetenciaEstudiante(comp_enum)
        comp_estado.nivel_actual = NivelComplejidad(state.get("nivel_actual"))
        comp_estado.correctas_consecutivas = state.get("correctas_consecutivas", 0)
        comp_estado.total_preguntas = state.get("total_preguntas", 0)
        comp_estado.total_correctas = state.get("total_correctas", 0)
        comp_estado.preguntas_respondidas = state.get("preguntas_respondidas", [])
        comp_estado.temas_trabajados = state.get("temas_trabajados", {})
        fecha = state.get("fecha_ultimo_intento")
        if fecha:
            comp_estado.fecha_ultimo_intento = datetime.fromisoformat(fecha)
        comps[comp_enum] = comp_estado

    sesiones = []
    for s in d.get("sesiones", []):
        ses = Sesion(
            id=s.get("id"),
            estudiante_id=s.get("estudiante_id"),
            modo=s.get("modo"),
            competencia_enfoque=Competencia(s.get("competencia_enfoque")),
            fecha_inicio=datetime.fromisoformat(s.get("fecha_inicio")),
        )
        if s.get("fecha_fin"):
            ses.fecha_fin = datetime.fromisoformat(s.get("fecha_fin"))
        ses.preguntas_respondidas = s.get("preguntas_respondidas", [])
        ses.tiempo_total = s.get("tiempo_total", 0)
        sesiones.append(ses)

    estudiante = Estudiante(
        id=d.get("id"),
        nombre=d.get("nombre"),
        email=d.get("email"),
        fecha_registro=datetime.fromisoformat(d.get("fecha_registro"))
    )
    estudiante.competencias = comps
    estudiante.sesiones = sesiones
    return estudiante


def cargar_estudiantes() -> Dict[str, Estudiante]:
    """Carga todos los estudiantes persistidos (ID -> Estudiante)"""
    _ensure_dir()
    if not os.path.isfile(FILE_ESTUDIANTES):
        return {}
    with open(FILE_ESTUDIANTES, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as exc:
            # file is corrupted; log warning and reset
            print(f"Warning: estudiantes.json malformed ({exc}), resetting storage")
            data = {}
    estudiantes = {}
    for eid, ed in data.items():
        try:
            estudiantes[eid] = _deserialize_estudiante(ed)
        except Exception:
            continue
    return estudiantes


def guardar_estudiante(est: Estudiante):
    """Guarda o actualiza un estudiante en el archivo JSON"""
    _ensure_dir()
    # load existing objects (may be Estudiante instances)
    estudiantes = cargar_estudiantes()
    estudiantes[est.id] = est
    # serialize entire collection before writing
    serializables = {eid: _serialize(e) for eid, e in estudiantes.items()}
    with open(FILE_ESTUDIANTES, "w", encoding="utf-8") as f:
        json.dump(serializables, f, indent=2, ensure_ascii=False)


def eliminar_estudiante(est_id: str):
    _ensure_dir()
    estudiantes = cargar_estudiantes()
    if est_id in estudiantes:
        del estudiantes[est_id]
        # serialize remaining
        serializables = {eid: _serialize(e) for eid, e in estudiantes.items()}
        with open(FILE_ESTUDIANTES, "w", encoding="utf-8") as f:
            json.dump(serializables, f, indent=2, ensure_ascii=False)
