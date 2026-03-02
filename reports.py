"""
Generador de reportes para evidencia de aprendizaje
"""
from datetime import datetime
from models import Estudiante, Competencia, Sesion
from typing import List
import json

class GeneradorReportes:
    """Genera reportes de progreso en formatos descargables"""
    
    @staticmethod
    def generar_reporte_sesion(estudiante: Estudiante, sesion: Sesion) -> dict:
        """Genera un reporte detallado de una sesión"""
        aciertos = sum(1 for r in sesion.preguntas_respondidas if r["es_correcta"])
        total = len(sesion.preguntas_respondidas)
        
        reporte = {
            "tipo": "sesion",
            "fecha_generacion": datetime.now().isoformat(),
            "estudiante": {
                "nombre": estudiante.nombre,
                "id": estudiante.id
            },
            "sesion": {
                "tipo": sesion.modo,
                "competencia": sesion.competencia_enfoque.value,
                "fecha": sesion.fecha_inicio.isoformat(),
                "duracion_minutos": (sesion.fecha_fin - sesion.fecha_inicio).total_seconds() / 60 if sesion.fecha_fin else 0,
                "total_preguntas": total,
                "aciertos": aciertos,
                "errores": total - aciertos,
                "porcentaje_acierto": (aciertos / total * 100) if total > 0 else 0
            },
            "detalle_preguntas": sesion.preguntas_respondidas
        }
        
        return reporte
    
    @staticmethod
    def generar_reporte_general(estudiante: Estudiante) -> dict:
        """Genera un reporte general del progreso en todas las competencias"""
        reporte = {
            "tipo": "general",
            "fecha_generacion": datetime.now().isoformat(),
            "estudiante": {
                "nombre": estudiante.nombre,
                "id": estudiante.id,
                "fecha_registro": estudiante.fecha_registro.isoformat()
            },
            "resumen_competencias": {},
            "estadisticas_globales": {}
        }
        
        total_preguntas_global = 0
        total_aciertos_global = 0
        
        for competencia in Competencia:
            comp_estado = estudiante.obtener_competencia(competencia)
            
            reporte["resumen_competencias"][competencia.value] = {
                "nivel_actual": comp_estado.nivel_actual.value,
                "tasa_acierto": f"{comp_estado.tasa_acierto:.1f}%",
                "total_preguntas": comp_estado.total_preguntas,
                "total_correctas": comp_estado.total_correctas,
                "racha_correctas": comp_estado.correctas_consecutivas,
                "temas_trabajados": comp_estado.temas_trabajados,
                "ultimo_intento": comp_estado.fecha_ultimo_intento.isoformat() if comp_estado.fecha_ultimo_intento else None
            }
            
            total_preguntas_global += comp_estado.total_preguntas
            total_aciertos_global += comp_estado.total_correctas
        
        reporte["estadisticas_globales"] = {
            "total_sesiones": len(estudiante.sesiones),
            "total_preguntas": total_preguntas_global,
            "total_aciertos": total_aciertos_global,
            "tasa_acierto_general": f"{(total_aciertos_global / total_preguntas_global * 100) if total_preguntas_global > 0 else 0:.1f}%"
        }
        
        return reporte
    
    @staticmethod
    def exportar_como_json(reporte: dict) -> str:
        """Exporta el reporte como JSON"""
        return json.dumps(reporte, indent=2, ensure_ascii=False)
    
    @staticmethod
    def generar_html_reporte(estudiante: Estudiante, sesion: Sesion = None) -> str:
        """Genera un reporte en HTML para visualizar en navegador"""
        
        if sesion:
            reporte = GeneradorReportes.generar_reporte_sesion(estudiante, sesion)
            titulo = f"Reporte de Sesión: {sesion.modo} - {sesion.competencia_enfoque.value}"
        else:
            reporte = GeneradorReportes.generar_reporte_general(estudiante)
            titulo = "Reporte General de Progreso"
        
        html = f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{titulo}</title>
            <style>
                * {{
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }}
                
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    padding: 20px;
                    color: #333;
                }}
                
                .container {{
                    max-width: 900px;
                    margin: 0 auto;
                    background: white;
                    border-radius: 12px;
                    box-shadow: 0 10px 40px rgba(0,0,0,0.2);
                    padding: 40px;
                }}
                
                .header {{
                    text-align: center;
                    margin-bottom: 40px;
                    border-bottom: 3px solid #667eea;
                    padding-bottom: 20px;
                }}
                
                .header h1 {{
                    color: #667eea;
                    font-size: 2.5em;
                    margin-bottom: 10px;
                }}
                
                .header p {{
                    color: #666;
                    font-size: 1.1em;
                }}
                
                .student-info {{
                    background: #f8f9ff;
                    padding: 15px 20px;
                    border-radius: 8px;
                    margin-bottom: 30px;
                    border-left: 4px solid #667eea;
                }}
                
                .student-info p {{
                    margin: 5px 0;
                    color: #555;
                }}
                
                .section {{
                    margin-bottom: 30px;
                }}
                
                .section h2 {{
                    color: #764ba2;
                    font-size: 1.8em;
                    margin-bottom: 20px;
                    border-bottom: 2px solid #667eea;
                    padding-bottom: 10px;
                }}
                
                .competencia {{
                    background: #f0f4ff;
                    padding: 20px;
                    margin-bottom: 15px;
                    border-radius: 8px;
                    border-left: 5px solid #667eea;
                }}
                
                .competencia h3 {{
                    color: #667eea;
                    margin-bottom: 10px;
                    font-size: 1.3em;
                }}
                
                .metric {{
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    gap: 15px;
                    margin-top: 10px;
                }}
                
                .metric-item {{
                    background: white;
                    padding: 10px 15px;
                    border-radius: 6px;
                    border-bottom: 3px solid #667eea;
                }}
                
                .metric-label {{
                    color: #666;
                    font-size: 0.9em;
                    font-weight: 600;
                }}
                
                .metric-value {{
                    color: #667eea;
                    font-size: 1.5em;
                    font-weight: bold;
                    margin-top: 5px;
                }}
                
                .progress-bar {{
                    width: 100%;
                    height: 20px;
                    background: #e0e0e0;
                    border-radius: 10px;
                    overflow: hidden;
                    margin-top: 10px;
                }}
                
                .progress-fill {{
                    height: 100%;
                    background: linear-gradient(90deg, #667eea, #764ba2);
                    border-radius: 10px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    color: white;
                    font-weight: bold;
                    font-size: 0.85em;
                }}
                
                .footer {{
                    text-align: center;
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 2px solid #e0e0e0;
                    color: #999;
                    font-size: 0.9em;
                }}
                
                .badge {{
                    display: inline-block;
                    padding: 5px 12px;
                    background: #667eea;
                    color: white;
                    border-radius: 20px;
                    font-size: 0.9em;
                    margin-right: 8px;
                    margin-top: 8px;
                }}
                
                .badge.excelente {{
                    background: #10b981;
                }}
                
                .badge.bueno {{
                    background: #f59e0b;
                }}
                
                .badge.mejorable {{
                    background: #ef4444;
                }}
                
                @media print {{
                    body {{
                        background: white;
                    }}
                    
                    .container {{
                        box-shadow: none;
                    }}
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🎓 SaberProEAFIT Coach</h1>
                    <h1>{titulo}</h1>
                    <p>Razonamiento Cuantitativo Saber Pro</p>
                </div>
                
                <div class="student-info">
                    <p><strong>Estudiante:</strong> {estudiante.nombre}</p>
                    <p><strong>ID:</strong> {estudiante.id}</p>
                    <p><strong>Fecha de Reporte:</strong> {datetime.now().strftime('%d de %B de %Y')}</p>
                </div>
        """
        
        if sesion:
            aciertos = reporte['sesion']['aciertos']
            total = reporte['sesion']['total_preguntas']
            porcentaje = reporte['sesion']['porcentaje_acierto']
            
            html += f"""
                <div class="section">
                    <h2>📊 Resultados de la Sesión</h2>
                    <div class="metric">
                        <div class="metric-item">
                            <div class="metric-label">Tipo de Sesión</div>
                            <div class="metric-value">{sesion.modo}</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-label">Competencia</div>
                            <div class="metric-value">{sesion.competencia_enfoque.value}</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-label">Preguntas Respondidas</div>
                            <div class="metric-value">{total}</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-label">Aciertos</div>
                            <div class="metric-value" style="color: #10b981;">{aciertos}</div>
                        </div>
                    </div>
                    
                    <div class="metric">
                        <div class="metric-item">
                            <div class="metric-label">Tasa de Acierto</div>
                            <div class="metric-value">{porcentaje:.1f}%</div>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: {porcentaje}%">{porcentaje:.1f}%</div>
                            </div>
                        </div>
                    </div>
                </div>
            """
        else:
            # Reporte general
            html += f"""
                <div class="section">
                    <h2>📈 Resumen General</h2>
                    <div class="metric">
                        <div class="metric-item">
                            <div class="metric-label">Total de Sesiones</div>
                            <div class="metric-value">{reporte['estadisticas_globales']['total_sesiones']}</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-label">Preguntas Respondidas</div>
                            <div class="metric-value">{reporte['estadisticas_globales']['total_preguntas']}</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-label">Respuestas Correctas</div>
                            <div class="metric-value" style="color: #10b981;">{reporte['estadisticas_globales']['total_aciertos']}</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-label">Tasa General</div>
                            <div class="metric-value">{reporte['estadisticas_globales']['tasa_acierto_general']}</div>
                        </div>
                    </div>
                </div>
                
                <div class="section">
                    <h2>🎯 Estado por Competencia</h2>
            """
            
            for comp_nombre, comp_data in reporte['resumen_competencias'].items():
                acierto = float(comp_data['tasa_acierto'].rstrip('%'))
                
                if acierto >= 80:
                    badge_class = "badge excelente"
                    badge_text = "Excelente"
                elif acierto >= 60:
                    badge_class = "badge bueno"
                    badge_text = "Bueno"
                else:
                    badge_class = "badge mejorable"
                    badge_text = "⚠️ Mediocre"
                
                html += f"""
                    <div class="competencia">
                        <h3>{comp_nombre}</h3>
                        <div><span class="{badge_class}">{badge_text}</span></div>
                        <div class="metric">
                            <div class="metric-item">
                                <div class="metric-label">Nivel Actual</div>
                                <div class="metric-value">{comp_data['nivel_actual']}</div>
                            </div>
                            <div class="metric-item">
                                <div class="metric-label">Tasa de Acierto</div>
                                <div class="metric-value">{comp_data['tasa_acierto']}</div>
                            </div>
                            <div class="metric-item">
                                <div class="metric-label">Preguntas</div>
                                <div class="metric-value">{comp_data['total_correctas']}/{comp_data['total_preguntas']}</div>
                            </div>
                            <div class="metric-item">
                                <div class="metric-label">Racha</div>
                                <div class="metric-value">{comp_data['racha_correctas']} 🔥</div>
                            </div>
                        </div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: {acierto}%">{acierto:.1f}%</div>
                        </div>
                    </div>
                """
            
            html += "</div>"
        
        html += f"""
                <div class="footer">
                    <p>Este reporte es evidencia del trabajo realizado en SaberProEAFIT Coach</p>
                    <p>Generado: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        return html
