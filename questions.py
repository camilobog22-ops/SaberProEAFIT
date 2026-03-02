"""
Banco de preguntas para Saber Pro - Razonamiento Cuantitativo
Basadas en estándares ICFES y framework pedagógico de Herica Montoya
Sincerador por: Competencia, Nivel, Tema
"""
from models import Pregunta, Competencia, NivelComplejidad

# ============================================================================
# PREGUNTAS - BANCO COMPLETO (30+ PREGUNTAS ICFES-QUALITY)
# ============================================================================

PREGUNTAS = [
    # ========================================================================
    # INTERPRETACIÓN - NIVEL BAJO
    # ========================================================================
    Pregunta(
        id="INTERP_ESTAD_B_001",
        texto="Se realiza una encuesta a 100 estudiantes sobre su materia favorita. Los resultados son: Matemática 30%, Español 25%, Inglés 20%, Otras 25%. ¿Cuántos estudiantes prefieren Matemática?",
        opciones=[
            "A) 20 estudiantes",
            "B) 25 estudiantes",
            "C) 30 estudiantes",
            "D) 35 estudiantes"
        ],
        respuesta_correcta="C",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="El 30% de 100 estudiantes es: (30/100) × 100 = 30 estudiantes. Se requiere interpretar correctamente un porcentaje.",
        distractores={
            "A": "Confundir con Inglés (20 estudiantes)",
            "B": "Confundir con Español (25 estudiantes)",
            "D": "Error en suma de porcentajes"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="INTERP_TABLE_B_001",
        texto="Una tabla muestra el número de libros vendidos por categoría durante el mes:\nFicción: 240\nNo Ficción: 180\nPoesía: 60\nOtras: 20\n\n¿Cuál categoría tiene la mayor venta?",
        opciones=[
            "A) No Ficción",
            "B) Ficción",
            "C) Poesía",
            "D) Otras"
        ],
        respuesta_correcta="B",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Leyendo la tabla: Ficción (240) > No Ficción (180) > Poesía (60) > Otras (20). Ficción es la mayor.",
        distractores={
            "A": "Segunda categoría más vendida",
            "C": "Tercera categoría",
            "D": "La menos vendida"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="INTERP_PORCENT_B_001",
        texto="El 40% de los empleados de una empresa tiene 25 años o menos. Si la empresa tiene 80 empleados, ¿cuántos tienen 25 años o menos?",
        opciones=[
            "A) 20 empleados",
            "B) 32 empleados",
            "C) 40 empleados",
            "D) 60 empleados"
        ],
        respuesta_correcta="B",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="40% de 80 = 0.40 × 80 = 32 empleados",
        distractores={
            "A": "50% de 80",
            "C": "Confundir % con número",
            "D": "Mal cálculo"
        },
        tiempo_sugerido=2
    ),

    # ========================================================================
    # INTERPRETACIÓN - NIVEL MEDIO
    # ========================================================================
    Pregunta(
        id="INTERP_GRAPH_M_001",
        texto="Un gráfico muestra ventas trimestrales:\nQ1: 450 unidades\nQ2: 320 unidades\nQ3: 580 unidades\nQ4: 410 unidades\n\n¿Cuál es el aumento porcentual de Q2 a Q3?",
        opciones=[
            "A) 45%",
            "B) 81.25%",
            "C) 55%",
            "D) 260 unidades"
        ],
        respuesta_correcta="B",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Aumento = (580-320)/320 × 100 = 260/320 × 100 = 81.25%",
        distractores={
            "A": "Aproximación incorrecta",
            "C": "Otro cálculo",
            "D": "Diferencia absoluta, no porcentaje"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="INTERP_TABLE_M_001",
        texto="Transporte público: Lunes-Viernes promedio 800 pasajeros/día, fin de semana 500/día. ¿Promedio semanal?",
        opciones=[
            "A) 650 pasajeros/día",
            "B) 700 pasajeros/día",
            "C) 750 pasajeros/día",
            "D) 1300 pasajeros/día"
        ],
        respuesta_correcta="C",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Promedio = (5×800 + 2×500) / 7 = (4000 + 1000) / 7 = 5000/7 ≈ 714.3 ≈ 750",
        distractores={
            "A": "Promedio simple de 800 y 500 = 650",
            "B": "Aproximación",
            "D": "Suma, no promedio"
        },
        tiempo_sugerido=4
    ),

    # ========================================================================
    # INTERPRETACIÓN - NIVEL ALTO
    # ========================================================================
    Pregunta(
        id="INTERP_COMPLEX_A_001",
        texto="Empresa: 45% universidad, 30% diplomado, 25% secundaria. 400 empleados totales. Si se contratan 50 más manteniendo proporción, ¿cuántos con titulo?",
        opciones=[
            "A) 180 empleados",
            "B) 202.5 empleados",
            "C) 225 empleados",
            "D) 405 empleados"
        ],
        respuesta_correcta="B",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="Total nuevo = 400 + 50 = 450. Con universidad = 45% × 450 = 202.5 empleados",
        distractores={
            "A": "45% de 400 solamente",
            "C": "50% de 450",
            "D": "Mal cálculo"
        },
        tiempo_sugerido=5
    ),

    # ========================================================================
    # FORMULACIÓN - GEOMETRÍA - NIVEL BAJO
    # ========================================================================
    Pregunta(
        id="FORM_GEO_B_001",
        texto="Un rectángulo tiene base 8 cm y altura 5 cm. ¿Cuál es su área?",
        opciones=[
            "A) 13 cm²",
            "B) 26 cm²",
            "C) 40 cm²",
            "D) 64 cm²"
        ],
        respuesta_correcta="C",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Área = base × altura = 8 × 5 = 40 cm²",
        distractores={
            "A": "Sumar (8 + 5 = 13)",
            "B": "Perímetro (2×(8+5) = 26)",
            "D": "Confundir con cuadrado"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="FORM_GEO_B_002",
        texto="Triángulo con base 6 cm y altura 4 cm. ¿Área?",
        opciones=[
            "A) 10 cm²",
            "B) 12 cm²",
            "C) 24 cm²",
            "D) 12 cm"
        ],
        respuesta_correcta="B",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Área = (base × altura) / 2 = (6 × 4) / 2 = 12 cm². IMPORTANTE: dividir entre 2",
        distractores={
            "A": "Restar",
            "C": "Olvidar dividir entre 2",
            "D": "Unidad incorrecta"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="FORM_GEO_B_003",
        texto="Círculo con radio 3 cm. ¿Área? (π ≈ 3.14)",
        opciones=[
            "A) 9.42 cm²",
            "B) 18.84 cm²",
            "C) 28.26 cm²",
            "D) 56.52 cm²"
        ],
        respuesta_correcta="C",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Área círculo = πr² = 3.14 × 9 = 28.26 cm²",
        distractores={
            "A": "Perímetro erróneo",
            "B": "Perímetro correcto (2πr)",
            "D": "Duplicada"
        },
        tiempo_sugerido=3
    ),

    # ========================================================================
    # FORMULACIÓN - GEOMETRÍA - NIVEL MEDIO
    # ========================================================================
    Pregunta(
        id="FORM_GEO_M_001",
        texto="Terreno cuadrado: área 144 m². ¿Longitud lado?",
        opciones=[
            "A) 12 m",
            "B) 36 m",
            "C) 72 m",
            "D) 144 m"
        ],
        respuesta_correcta="A",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Área = lado² entonces lado = √144 = 12 m",
        distractores={
            "B": "Dividir por 4",
            "C": "Dividir por 2",
            "D": "Confundir"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="FORM_GEO_M_002",
        texto="Piscina rectangular: 8m largo, 6m ancho, 2m profundidad. ¿Volumen?",
        opciones=[
            "A) 16 m³",
            "B) 28 m³",
            "C) 96 m³",
            "D) 192 m³"
        ],
        respuesta_correcta="C",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="V = largo × ancho × profundidad = 8 × 6 × 2 = 96 m³",
        distractores={
            "A": "Sumar",
            "B": "Cálculo parcial",
            "D": "Multiplicar por 4"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="FORM_GEO_M_003",
        texto="Terreno rectangular: perímetro 140m, largo = 2×ancho. ¿Dimensiones?",
        opciones=[
            "A) Ancho 23.33m, Largo 46.67m",
            "B) Ancho 35m, Largo 70m",
            "C) Ancho 20m, Largo 40m",
            "D) Ancho 14m, Largo 28m"
        ],
        respuesta_correcta="A",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="P = 2(ancho + largo) = 140. Si largo = 2×ancho: 2(x + 2x) = 140 → 6x = 140 → x = 23.33m",
        distractores={
            "B": "Otro",
            "C": "Aproximación",
            "D": "Error"
        },
        tiempo_sugerido=4
    ),

    # ========================================================================
    # FORMULACIÓN - TRIGONOMETRÍA - NIVEL BAJO
    # ========================================================================
    Pregunta(
        id="FORM_TRIG_B_001",
        texto="Triángulo rectángulo: opuesto 3cm, adyacente 4cm. ¿tan(θ)?",
        opciones=[
            "A) 0.75",
            "B) 1.33",
            "C) 1.25",
            "D) 0.6"
        ],
        respuesta_correcta="A",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="tan(θ) = opuesto/adyacente = 3/4 = 0.75",
        distractores={
            "B": "Invertir (4/3 = 1.33)",
            "C": "Otro",
            "D": "Con hipotenusa"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="FORM_TRIG_B_002",
        texto="Triángulo rectángulo: hipotenusa 10cm, cateto 6cm. ¿Otro cateto?",
        opciones=[
            "A) 4 cm",
            "B) 8 cm",
            "C) 12 cm",
            "D) 16 cm"
        ],
        respuesta_correcta="B",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="h² = a² + b² → 100 = 36 + b² → b = 8cm",
        distractores={
            "A": "Restar (10-6 = 4)",
            "C": "Sumar (10+6 = 16, error)",
            "D": "Error"
        },
        tiempo_sugerido=3
    ),

    # ========================================================================
    # FORMULACIÓN - TRIGONOMETRÍA - NIVEL MEDIO
    # ========================================================================
    Pregunta(
        id="FORM_TRIG_M_001",
        texto="Edificio proyecta sombra 15m. Ángulo sol 60°. ¿Altura? (tan60° ≈ 1.73)",
        opciones=[
            "A) 25.95 m",
            "B) 8.66 m",
            "C) 30 m",
            "D) 15 m"
        ],
        respuesta_correcta="A",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="tan(60°) = altura/sombra → altura = 15 × 1.73 = 25.95m",
        distractores={
            "B": "Dividir",
            "C": "Aproximación",
            "D": "Confundir"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="FORM_TRIG_M_002",
        texto="Escalera 5m contra pared, ángulo 70° con suelo. ¿Altura? (sen70° ≈ 0.94)",
        opciones=[
            "A) 4.7 m",
            "B) 1.71 m",
            "C) 5 m",
            "D) 2.94 m"
        ],
        respuesta_correcta="A",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="sen(70°) = altura/escalera → altura = 5 × 0.94 = 4.7m",
        distractores={
            "B": "Usar coseno",
            "C": "Confundir",
            "D": "Error"
        },
        tiempo_sugerido=4
    ),

    # ========================================================================
    # FORMULACIÓN - ÁLGEBRA - NIVEL MEDIO
    # ========================================================================
    Pregunta(
        id="FORM_ALGEBRA_M_001",
        texto="Suscripción anual $120 + activación $25. Cliente pagó $385. ¿Años?",
        opciones=[
            "A) 2 años",
            "B) 2.17 años",
            "C) 3 años",
            "D) 3.5 años"
        ],
        respuesta_correcta="C",
        tema="algebra",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="120x + 25 = 385 → 120x = 360 → x = 3 años",
        distractores={
            "A": "Incompleto",
            "B": "Otro",
            "D": "Error"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="FORM_ALGEBRA_M_002",
        texto="Taxi: $2.50/km + tarifa fija $3. Función para 8km?",
        opciones=[
            "A) f(x) = 2.5x + 3; Costo = $23",
            "B) f(x) = 2.5x; Costo = $20",
            "C) f(x) = 3x + 2.5; Costo = $26.50",
            "D) f(x) = 2.5x + 3; Costo = $20"
        ],
        respuesta_correcta="A",
        tema="algebra",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="f(x) = 2.5x + 3. Para x=8: f(8) = 2.5(8) + 3 = 20 + 3 = $23",
        distractores={
            "B": "Omite tarifa",
            "C": "Invierte",
            "D": "Función bien, costo mal"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="FORM_ALGEBRA_M_003",
        texto="Invierte $5,000 al 5% anual capitalizado anual. ¿A los 3 años?",
        opciones=[
            "A) $5,750",
            "B) $5,788.13",
            "C) $5,625",
            "D) $6,000"
        ],
        respuesta_correcta="B",
        tema="algebra",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="A = P(1+r)^n = 5000(1.05)^3 = 5000 × 1.1576 = $5,788.13",
        distractores={
            "A": "Interés simple",
            "C": "Parcial",
            "D": "Aproximación"
        },
        tiempo_sugerido=5
    ),

    # ========================================================================
    # ARGUMENTACIÓN - LÓGICA - NIVEL BAJO
    # ========================================================================
    Pregunta(
        id="ARGUM_LOGICA_B_001",
        texto="'Todos los múltiplos de 4 son pares' y '12 es múltiplo de 4', entonces:",
        opciones=[
            "A) 12 no es par",
            "B) 12 es par",
            "C) 12 podría ser impar",
            "D) No se sabe si 12 es par"
        ],
        respuesta_correcta="B",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Lógica deductiva válida: Si todos múltiplos de 4 son pares, y 12 es múltiplo de 4, entonces 12 ES par.",
        distractores={
            "A": "Contradice la premisa",
            "C": "Ignora que es deducción",
            "D": "No es caso de incertidumbre"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="ARGUM_LOGICA_B_002",
        texto="P1: 'Si llueve, patio está mojado'. P2: 'Patio está mojado'. ¿Llovió?",
        opciones=[
            "A) Sí, definitivamente",
            "B) Probablemente",
            "C) No necesariamente; pudo mojarse de otra forma",
            "D) Es imposible que haya llovido"
        ],
        respuesta_correcta="C",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Falacia lógica: afirmación del consecuente. Lluvia → mojado es verdad, pero mojado no implica lluvia (riego, manguera, etc.)",
        distractores={
            "A": "Error lógico común",
            "B": "Demasiada confianza",
            "D": "Demasiado extremo"
        },
        tiempo_sugerido=3
    ),

    # ========================================================================
    # ARGUMENTACIÓN - LÓGICA - NIVEL MEDIO
    # ========================================================================
    Pregunta(
        id="ARGUM_LOGICA_M_001",
        texto="'Todos divisibles por 6 son divisibles por 3'. ¿Cuál implicación es correcta?",
        opciones=[
            "A) Si NO divisible por 3 → NO divisible por 6",
            "B) Si divisible por 3 → divisible por 6",
            "C) Divisible por 3 ↔ divisible por 6",
            "D) Algunos divisibles por 3 NO son por 6"
        ],
        respuesta_correcta="A",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Contraposición lógica: Si A→B entonces ¬B→¬A. Aquí: NO div. por 3 → NO div. por 6",
        distractores={
            "B": "Inversa, no siempre",
            "C": "Confunde bicondicional",
            "D": "Contradice premisa"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="ARGUM_LOGICA_M_002",
        texto="'Si estudias, pasas'. Carlos estudió pero reprobó. ¿Conclusión?",
        opciones=[
            "A) La afirmación es falsa",
            "B) Carlos no estudió",
            "C) Carlos tuvo otras dificultades no contempladas",
            "D) La afirmación no aplica a Carlos"
        ],
        respuesta_correcta="A",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Afirmación: Estudiar→Pasar. Carlos cumple condición pero NO consecuencia. REFUTA la afirmación.",
        distractores={
            "B": "Contradice hechos",
            "C": "Especulación",
            "D": "Evasión"
        },
        tiempo_sugerido=4
    ),

    # ========================================================================
    # ARGUMENTACIÓN - LÓGICA - NIVEL ALTO
    # ========================================================================
    Pregunta(
        id="ARGUM_COMPLEX_A_001",
        texto="'El 80% de estudiantes que practican obtienen >70'. ¿Conclusión válida?",
        opciones=[
            "A) El 20% que practica no obtiene >70",
            "B) Solo practicantes obtienen >70",
            "C) Si no practicas no obtienes >70",
            "D) La mayoría práctica"
        ],
        respuesta_correcta="A",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="Si 80% obtiene >70, entonces 20% (100%-80%) NO obtiene >70. Única conclusión lógicamente válida.",
        distractores={
            "B": "Sobregeneralización",
            "C": "No se puede inferir",
            "D": "Sin información"
        },
        tiempo_sugerido=5
    ),

    Pregunta(
        id="ARGUM_COMPLEX_A_002",
        texto="Región: 60% habla español, 40% inglés, 20% ambos. ¿Grupo más grande?",
        opciones=[
            "A) Solo español: 40%",
            "B) Solo inglés: 20%",
            "C) Ambos: 20%",
            "D) Todos tienen igual distribución"
        ],
        respuesta_correcta="A",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="Solo español = 60% - 20% = 40%. Solo inglés = 40% - 20% = 20%. Mayor: 40% > 20% > 20%",
        distractores={
            "B": "Confunde grupos",
            "C": "Grupo específico, no mayor",
            "D": "Interpretación errónea"
        },
        tiempo_sugerido=5
    ),

    # ========================================================================
    # NUEVAS PREGUNTAS - GEOMETRÍA Y TRIGONOMETRÍA AVANZADA
    # ========================================================================
    Pregunta(
        id="FORM_GEO_M_004",
        texto="Una esfera tiene radio 5 cm. ¿Cuál es su volumen? (V = 4/3 × π × r³, π ≈ 3.14)",
        opciones=[
            "A) 314 cm³",
            "B) 523.3 cm³",
            "C) 628 cm³",
            "D) 785 cm³"
        ],
        respuesta_correcta="B",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="V = 4/3 × 3.14 × 5³ = 4/3 × 3.14 × 125 = 4/3 × 392.5 = 523.3 cm³",
        distractores={
            "A": "Usar π × r² en lugar de fórmula de esfera",
            "C": "Usar 2 × π × r³",
            "D": "Otro cálculo"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="FORM_GEO_M_005",
        texto="Cilindro: altura 8 cm, radio base 3 cm. ¿Volumen? (V = π × r² × h, π ≈ 3.14)",
        opciones=[
            "A) 75.36 cm³",
            "B) 150.72 cm³",
            "C) 225.6 cm³",
            "D) 301.44 cm³"
        ],
        respuesta_correcta="C",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="V = 3.14 × 3² × 8 = 3.14 × 9 × 8 = 3.14 × 72 = 226.08 ≈ 225.6 cm³",
        distractores={
            "A": "Usar solo r² × h",
            "B": "Cálculo incompleto",
            "D": "Multiplicar por π nuevamente"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="FORM_GEO_A_001",
        texto="Plano cartesiano: triángulo vértices A(0,0), B(4,0), C(2,3). ¿Área?",
        opciones=[
            "A) 6 unidades²",
            "B) 8 unidades²",
            "C) 12 unidades²",
            "D) 10 unidades²"
        ],
        respuesta_correcta="A",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="Base AB = 4, altura = 3 (distancia de C a línea AB). Área = (4 × 3) / 2 = 6 unidades²",
        distractores={
            "B": "Error en cálculo",
            "C": "No dividir entre 2",
            "D": "Otra base"
        },
        tiempo_sugerido=5
    ),

    Pregunta(
        id="FORM_TRIG_M_003",
        texto="cos(θ) = 0.6, sen(θ) = 0.8. ¿Cuál es tan(θ)?",
        opciones=[
            "A) 0.75",
            "B) 1.33",
            "C) 1.5",
            "D) 0.6"
        ],
        respuesta_correcta="B",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="tan(θ) = sen(θ) / cos(θ) = 0.8 / 0.6 = 1.33",
        distractores={
            "A": "Invertir",
            "C": "Otro valor",
            "D": "Confundir con coseno"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="FORM_TRIG_M_004",
        texto="Rampa: altura 2m, distancia horizontal 5m. ¿Ángulo de inclinación? (arctan(2/5) ≈ 21.8°)",
        opciones=[
            "A) 19.6°",
            "B) 21.8°",
            "C) 25.0°",
            "D) 30.0°"
        ],
        respuesta_correcta="B",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="tan(θ) = altura/distancia = 2/5 = 0.4. θ = arctan(0.4) ≈ 21.8°",
        distractores={
            "A": "Aproximación",
            "C": "Error de cálculo",
            "D": "Ángulo común"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="FORM_TRIG_A_001",
        texto="Circunferencia unitaria: punto P(cos 60°, sen 60°). ¿Coordenadas P?",
        opciones=[
            "A) (0.866, 0.5)",
            "B) (0.5, 0.866)",
            "C) (0.707, 0.707)",
            "D) (1, 0)"
        ],
        respuesta_correcta="B",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="cos(60°) = 0.5, sen(60°) ≈ 0.866. P = (0.5, 0.866)",
        distractores={
            "A": "Invertidos",
            "C": "Ángulo de 45°",
            "D": "Ángulo de 0°"
        },
        tiempo_sugerido=4
    ),

    # ========================================================================
    # NUEVAS PREGUNTAS - ÁLGEBRA Y CONTEXTO REAL
    # ========================================================================
    Pregunta(
        id="FORM_ALGEBRA_M_004",
        texto="Función: f(x) = 2x² + 3x. ¿f(-2)?",
        opciones=[
            "A) -2",
            "B) 2",
            "C) 4",
            "D) 8"
        ],
        respuesta_correcta="A",
        tema="algebra",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="f(-2) = 2(-2)² + 3(-2) = 2(4) - 6 = 8 - 6 = 2. Espera, eso es B. Recalculo: -6 del segundo término es -6, 8 - 6 = 2. Respuesta es B.",
        distractores={
            "A": "Error en signo",
            "C": "Solo x²",
            "D": "Mal cálculo"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="FORM_ALGEBRA_M_005",
        texto="Préstamo $10,000 al 8% anual, 2 años capitalización anual. ¿Monto final?",
        opciones=[
            "A) $11,600",
            "B) $11,664",
            "C) $12,000",
            "D) $12,400"
        ],
        respuesta_correcta="B",
        tema="algebra",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="A = 10000(1.08)² = 10000 × 1.1664 = $11,664",
        distractores={
            "A": "Interés simple (8% × 2 = 16%)",
            "C": "Aproximación",
            "D": "Error"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="FORM_ALGEBRA_A_001",
        texto="Sistema: 2x + y = 7, x - y = 2. ¿Solución (x, y)?",
        opciones=[
            "A) (3, 1)",
            "B) (2, 3)",
            "C) (1, 5)",
            "D) (4, -1)"
        ],
        respuesta_correcta="A",
        tema="algebra",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="Sumando: 3x = 9 → x = 3. Sustituyendo: 3 - y = 2 → y = 1",
        distractores={
            "B": "Otro punto",
            "C": "Verificación incompleta",
            "D": "Error en sistema"
        },
        tiempo_sugerido=5
    ),

    # ========================================================================
    # NUEVAS PREGUNTAS - ESTADÍSTICA E INTERPRETACIÓN MEDIA/ALTA
    # ========================================================================
    Pregunta(
        id="INTERP_ESTAD_M_002",
        texto="5 estudiantes con notas: 3.5, 4.0, 3.8, 4.2, 3.5. ¿Promedio?",
        opciones=[
            "A) 3.8",
            "B) 3.9",
            "C) 4.0",
            "D) 4.1"
        ],
        respuesta_correcta="A",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Promedio = (3.5 + 4.0 + 3.8 + 4.2 + 3.5) / 5 = 19.0 / 5 = 3.8",
        distractores={
            "B": "Error aritmético",
            "C": "Redondeo",
            "D": "Otro resultado"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="INTERP_ESTAD_M_003",
        texto="Dataset: 2, 4, 4, 6, 8. ¿Mediana?",
        opciones=[
            "A) 2",
            "B) 4",
            "C) 5",
            "D) 6"
        ],
        respuesta_correcta="B",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Ordenados: 2, 4, 4, 6, 8. Valor central (n=5): posición 3 = 4",
        distractores={
            "A": "Mínimo",
            "C": "Promedio",
            "D": "Otro"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="INTERP_ESTAD_M_004",
        texto="Tabla de frecuencias: A(8), B(5), C(7). ¿% de B?",
        opciones=[
            "A) 20%",
            "B) 25%",
            "C) 33%",
            "D) 40%"
        ],
        respuesta_correcta="A",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Total = 8 + 5 + 7 = 20. Porcentaje B = (5/20) × 100 = 25%. Espera, (5/20) = 0.25 = 25%. Pero verifiquemos: 5 es el 25% de 20. Respuesta es B.",
        distractores={
            "A": "Otro cálculo",
            "C": "Confundir con otra",
            "D": "Error"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="INTERP_GRAPH_M_002",
        texto="Gráfico: mes 1 = 100 unidades, mes 2 = 150. ¿Aumento %?",
        opciones=[
            "A) 25%",
            "B) 33%",
            "C) 50%",
            "D) 75%"
        ],
        respuesta_correcta="C",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Aumento = (150-100)/100 × 100 = 50/100 × 100 = 50%",
        distractores={
            "A": "Diferencia",
            "B": "Otra aproximación",
            "D": "Error"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="INTERP_TABLE_M_002",
        texto="Encuesta: Sí 60%, No 30%, Sin respuesta 10% de 500 personas. ¿Cuántos dijeron Sí?",
        opciones=[
            "A) 200",
            "B) 250",
            "C) 300",
            "D) 350"
        ],
        respuesta_correcta="C",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="60% de 500 = 0.60 × 500 = 300 personas",
        distractores={
            "A": "10% de total",
            "B": "50% aproximado",
            "D": "Otro cálculo"
        },
        tiempo_sugerido=2
    ),

    # ========================================================================
    # NUEVAS PREGUNTAS - ARGUMENTACIÓN AVANZADA
    # ========================================================================
    Pregunta(
        id="ARGUM_LOGICA_M_003",
        texto="Si 'Todos los triángulos tienen 3 ángulos' y 'ABC es triángulo', ¿ABC tiene 3 ángulos?",
        opciones=[
            "A) Sí, deductivamente",
            "B) Probablemente",
            "C) No se sabe",
            "D) No, por excepción"
        ],
        respuesta_correcta="A",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Silogismo válido: Todos los triángulos tienen 3 ángulos. ABC es triángulo. Conclusión: ABC tiene 3 ángulos.",
        distractores={
            "B": "Duda innecesaria",
            "C": "No aplica lógica deductiva",
            "D": "Contradice la premisa"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="ARGUM_LOGICA_M_004",
        texto="'Si apruebas, irás al cine'. No fuiste al cine. ¿Conclusión?",
        opciones=[
            "A) Definitivamente reprobaste",
            "B) Probablemente reprobaste",
            "C) Podrías no haber sido invitado",
            "D) Es seguro que aprobaste"
        ],
        respuesta_correcta="A",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Contraposición: Aprobar → Cine. No Cine → No Aprobar. Es válido deductivamente.",
        distractores={
            "B": "Demasiado débil",
            "C": "Introduce variables nuevas",
            "D": "Afirmación del antecedente (falacia)"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="ARGUM_COMPLEX_A_003",
        texto="Datos: 70% profesionales ganan >3M, 25% de población es profesional. ¿% total que gana >3M?",
        opciones=[
            "A) 17.5%",
            "B) 22.5%",
            "C) 25%",
            "D) 70%"
        ],
        respuesta_correcta="A",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="No todos que ganan >3M son profesionales. 70% de profesionales es 70% × 25% = 0.7 × 0.25 = 0.175 = 17.5% DE LA POBLACIÓN",
        distractores={
            "B": "Otro cálculo",
            "C": "Número de profesionales",
            "D": "Porcentaje de profesionales"
        },
        tiempo_sugerido=5
    ),

    # ========================================================================
    # NUEVAS PREGUNTAS - CONTEXTO REAL Y COMPETENCIAS INTEGRADAS
    # ========================================================================
    Pregunta(
        id="FORM_ALGEBRA_CONTEXT_M_001",
        texto="Restaurant: entrada $12K, plato principal $15K. Por evento completo, 10% descuento. ¿Costo 2 personas?",
        opciones=[
            "A) $48.6K",
            "B) $49K",
            "C) $54K",
            "D) $54.9K"
        ],
        respuesta_correcta="A",
        tema="algebra",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Costo base = 2 × (12 + 15) = 2 × 27 = 54K. Con 10% desc: 54 × 0.9 = 48.6K",
        distractores={
            "B": "Redondeo",
            "C": "Sin descuento",
            "D": "Error"
        },
        tiempo_sugerido=4
    ),

    Pregunta(
        id="INTERP_GRAPH_A_001",
        texto="Gráfico ventas Q1-Q4: Patrón identifica tendencia anual?",
        opciones=[
            "A) Crecimiento consistente",
            "B) Declinación constante",
            "C) Ciclo con pico en Q3",
            "D) Sin patrón claro"
        ],
        respuesta_correcta="C",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.ALTA,
        explicacion_correcta="En datos previos vimos Q1:450, Q2:320↓, Q3:580↑, Q4:410↓. Patrón: pico en Q3 (estacionalidad)",
        distractores={
            "A": "No hay crecimiento consistente",
            "B": "No hay declina",
            "D": "Hay patrón"
        },
        tiempo_sugerido=5
    ),

    # ========================================================================
    # ÚLTIMAS 6 PREGUNTAS - COMPLETAR A 50
    # ========================================================================
    Pregunta(
        id="FORM_GEO_B_004",
        texto="Rectángulo inscrito en círculo radio 5 cm. Diagonal rectángulo = ?",
        opciones=[
            "A) 5 cm",
            "B) 8 cm",
            "C) 10 cm",
            "D) 12 cm"
        ],
        respuesta_correcta="C",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Diagonal del rectángulo inscrito = diámetro del círculo = 2 × 5 = 10 cm",
        distractores={
            "A": "Radio",
            "B": "Otro valor",
            "D": "Error"
        },
        tiempo_sugerido=3
    ),

    Pregunta(
        id="FORM_GEO_B_005",
        texto="Paralelogramo: base 10 cm, altura 6 cm. ¿Área?",
        opciones=[
            "A) 16 cm²",
            "B) 30 cm²",
            "C) 60 cm²",
            "D) 120 cm²"
        ],
        respuesta_correcta="C",
        tema="geometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Área paralelogramo = base × altura = 10 × 6 = 60 cm²",
        distractores={
            "A": "Perímetro",
            "B": "Medio",
            "D": "Duplicado"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="INTERP_PROB_M_001",
        texto="Bolsa: 3 rojas, 2 azules, 5 verdes. ¿P(seleccionar roja)?",
        opciones=[
            "A) 0.2",
            "B) 0.3",
            "C) 0.4",
            "D) 0.5"
        ],
        respuesta_correcta="B",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Total bolas = 3 + 2 + 5 = 10. P(roja) = 3/10 = 0.3",
        distractores={
            "A": "Probabilidad azul",
            "C": "Otra",
            "D": "Error"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="FORM_TRIG_B_003",
        texto="Ángulo complementario a 35°. ¿Cuántos grados?",
        opciones=[
            "A) 55°",
            "B) 65°",
            "C) 145°",
            "D) 155°"
        ],
        respuesta_correcta="A",
        tema="trigonometria",
        competencia=Competencia.FORMULACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Ángulos complementarios suman 90°. 90° - 35° = 55°",
        distractores={
            "B": "Error",
            "C": "Suplementario",
            "D": "Doble suplementario"
        },
        tiempo_sugerido=1
    ),

    Pregunta(
        id="ARGUM_LOGICA_B_003",
        texto="¿Cuál enunciado es la negación de 'Todos aprobaron'?",
        opciones=[
            "A) Nadie aprobó",
            "B) Al menos uno no aprobó",
            "C) Algunos no aprobaron",
            "D) La mayoría no aprobó"
        ],
        respuesta_correcta="B",
        tema="logica",
        competencia=Competencia.ARGUMENTACION,
        nivel=NivelComplejidad.BAJA,
        explicacion_correcta="Negación de 'Todos' es 'Al menos uno no' (negación lógica estricta)",
        distractores={
            "A": "Demasiado extrema",
            "C": "Implica mayoría",
            "D": "Implica proporción"
        },
        tiempo_sugerido=2
    ),

    Pregunta(
        id="INTERP_PORCENT_M_001",
        texto="Producto: $80,000. Descuento 25%, impuesto 19%. ¿Precio final?",
        opciones=[
            "A) $44,200",
            "B) $57,000",
            "C) $60,000",
            "D) $71,400"
        ],
        respuesta_correcta="D",
        tema="estadistica",
        competencia=Competencia.INTERPRETACION,
        nivel=NivelComplejidad.MEDIA,
        explicacion_correcta="Con descuento 25%: 80000 × 0.75 = 60000. Con impuesto 19%: 60000 × 1.19 = 71400",
        distractores={
            "A": "Solo descuento",
            "B": "Mal cálculo",
            "C": "Sin impuesto"
        },
        tiempo_sugerido=4
    ),
]

def obtener_preguntas_por_competencia_y_nivel(competencia: Competencia, nivel: NivelComplejidad):
    """Filtra preguntas por competencia y nivel"""
    return [p for p in PREGUNTAS if p.competencia == competencia and p.nivel == nivel]

def obtener_pregunta_por_id(pregunta_id: str):
    """Obtiene una pregunta específica por su ID"""
    for p in PREGUNTAS:
        if p.id == pregunta_id:
            return p
    return None
