import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# --- 1. GLOBAL TRANSLATION ENGINE ---
LANGUAGES = {
    "English": {
        "title": "🔬 The Weak-Link Mapper",
        "caption": "Identify biomechanical bottlenecks and fix your kinematic chain.",
        "sidebar_anthro": "🧬 Anthropometry",
        "limb_len": "Upper Limb Length", "femur_len": "Femur Length", "bw": "Bodyweight",
        "note": "📊 **Note**: Longer limbs increase 'Moment Arms', requiring more torque.",
        "primary_lifts": "🔴 Primary Lifts (1RM)", "accessory_diag": "🔵 Accessory Diagnostics",
        "radar_title": "🌐 Kinematic Radar", "actual_force": "Actual Force", "physics_ideal": "Physics-Ideal",
        "diag_title": "📋 Analysis Diagnostic", "balanced": "Balanced profile detected.",
        "prescription": "Prescription", "finding": "Finding", "unit_label": "Units",
        "math_title": "📐 Scientific Rationale & Formulas",
        "math_torque": "1. Torque & Moment Arms", "math_torque_desc": "Required torque is proportional to limb length (r):",
        "math_ma": "2. Mechanical Advantage (MA)", "math_ma_desc": "Skeletal efficiency based on limb length scaling:",
        "math_ideal": "3. Ideal Mapping", "math_ideal_desc": "The 'Ideal' line is adjusted by your leverage ratio:",
        "diagnostics": {
            "triceps": {"link": "Triceps", "type": "Bottleneck", "reason": "High Bench/CGBP ratio.", "rx": "JM Presses, Close-Grip Bench work"},
            "post_chain": {"link": "Post. Chain", "type": "Leverage Deficit", "reason": "Deadlift/Squat ratio low.", "rx": "RDLs, Good Mornings, Back Extensions"},
            "stability": {"link": "Stability", "type": "Unilateral Deficit", "reason": "Bulgarian SS is weak relative to Squat.", "rx": "Tempo Bulgarian Split Squats"},
            "pectoral": {"link": "Chest / Pectorals", "type": "Pectoral Bottleneck", "reason": "Bench Press is too close to Close-Grip Bench.", "rx": "Spoto Presses, Wide-Grip Bench, DB Flyes"},
            "quad_dom": {"link": "Quads / Squat", "type": "Quad Deficit", "reason": "Deadlift is disproportionately stronger than Squat.", "rx": "Pause Squats, Front Squats, Leg Press"},
            "shoulders": {"link": "Shoulders / Deltoids", "type": "Shoulder Bottleneck", "reason": "OHP is too weak relative to Bench Press.", "rx": "Military Press, DB Shoulder Press, Lateral Raises"},
            "shoulder_dom": {"link": "Shoulders / Chest Dominance", "type": "Bench Mechanics", "reason": "OHP is disproportionately strong compared to Bench.", "rx": "Focus on chest-building, bench volume & technique"},
            "bilat_def": {"link": "Bilateral / Core", "type": "Bilateral Coordination", "reason": "Bulgarian SS is disproportionately strong compared to Squat.", "rx": "Squat technical work, core stability, beltless squats"}
        },
        "arms_labels": ["Short", "Medium", "Long"], "legs_labels": ["Short", "Medium", "Long"],
        "height_lbl": "Height",
        "wrist_lbl": "Wrist Circumference",
        "ankle_lbl": "Ankle Circumference",
        "bf_curr_lbl": "Current Body Fat (%)",
        "bf_tgt_lbl": "Target Body Fat (%)",
        "potential_section_title": "🧬 Muscular Potential Proximity (Casey Butt)",
        "current_lbm_lbl": "Current Lean Body Mass (LBM)",
        "max_lbm_lbl": "Max Potential LBM at Target BF",
        "max_wt_lbl": "Max Bodyweight at Target BF",
        "potential_diff_lbl": "Muscle Remaining to Gain",
        "level_lbl": "Muscular Potential Proximity",
        "potential_analysis_title": "🧬 Muscular Potential Analysis",
        "proximity_delta_lbl": "of theoretical limit",
        "timeline_lbl": "🏆 Muscular Evolution Timeline",
        "timeline_desc": "Estimated time to reach key muscle potential thresholds at an optimal, drug-free monthly rate of gain:",
        "rate_growth_lbl": "Optimal Monthly Growth Rate",
        "months_unit": "months",
        "reached_lbl": "Reached / High Proximity",
        "impossible_lbl": "Already Reached!",
        "level_names": ["High Growth Margin", "Moderate Proximity", "High Proximity", "Very Close to Theoretical Estimate"],
        "no_lifts_warn": "Please enter your 1RM numbers to start the biomechanical diagnostic analysis.",
        "biomech_title": "📊 Resistance Profile vs Strength Curve Analysis",
        "biomech_caption": "Map the biomechanical efficacy of your exercises: maximum stretch (Stretch-Mediated Hypertrophy), maximum shortening (Peak Contraction), and load vectors.",
        "routine_title": "🏋️ Support Routine",
        "routine_help": "Select the exercises in your support routine.",
        "score_stretch": "Stretch Score",
        "score_peak": "Peak Score",
        "vectors_covered": "Vectors Covered",
        "warn_stretch": "⚠️ **Stretch Deficiency**: Your routine has insufficient stimulus in the stretched position. You risk missing out on stretch-mediated hypertrophy.",
        "warn_peak": "⚠️ **Shortening Deficiency**: Missing tension in the maximum contraction phase (Peak Contraction) for this muscle group.",
        "suggest_stretch": "Recommended for Stretch (≥ 0.8):",
        "suggest_peak": "Recommended for Peak Contraction (≥ 0.8):",
        "optimal_profile": "✅ **Balanced Biomechanical Profile**: The stimulus is optimal in both stretch and peak contraction phases!",
        "muscle_groups": {
            "Chest": "Chest / Pectorals",
            "Quads": "Quadriceps",
            "Hamstrings": "Hamstrings / Posterior Chain",
            "Back": "Back / Lats"
        }
    },
    "Italiano": {
        "title": "🔬 The Weak-Link Mapper",
        "caption": "Identifica i colli di bottiglia biomeccanici e ottimizza la catena cinematica.",
        "sidebar_anthro": "🧬 Antropometria",
        "limb_len": "Lunghezza Braccia", "femur_len": "Lunghezza Femore", "bw": "Peso Corporeo",
        "note": "📊 **Nota**: Arti lunghi aumentano i 'Bracci di Momento', richiedendo più coppia.",
        "primary_lifts": "🔴 Alzate Principali (1RM)", "accessory_diag": "🔵 Diagnostica Complementari",
        "radar_title": "🌐 Radar Cinematico", "actual_force": "Forza Reale", "physics_ideal": "Ideale (Fisica)",
        "diag_title": "📋 Diagnosi Analitica", "balanced": "Profilo bilanciato rilevato.",
        "prescription": "Soluzione", "finding": "Risultato", "unit_label": "Unità",
        "math_title": "📐 Logica Scientifica e Formule",
        "math_torque": "1. Coppia e Bracci di Momento", "math_torque_desc": "La coppia necessaria è proporzionale alla lunghezza dell'arto (r):",
        "math_ma": "2. Vantaggio Meccanico (MA)", "math_ma_desc": "Efficienza scheletrica basata sulla lunghezza degli arti:",
        "math_ideal": "3. Mappatura Ideale", "math_ideal_desc": "La linea 'Ideale' viene corretta in base al vantaggio meccanico:",
        "diagnostics": {
            "triceps": {"link": "Tricipite", "type": "Collo di Bottiglia", "reason": "Alto rapporto Panca/Stretta.", "rx": "JM Press, lavoro panca stretta pesante"},
            "post_chain": {"link": "Catena Post.", "type": "Deficit di Leva", "reason": "Rapporto Stacco/Squat basso.", "rx": "Stacco Rumeno, Good Morning, Iperestensioni"},
            "stability": {"link": "Stabilità", "type": "Deficit Unilaterale", "reason": "Il Bulgarian SS è debole rispetto allo Squat.", "rx": "Bulgarian Split Squat controllati con tempo"},
            "pectoral": {"link": "Petto / Pettorali", "type": "Blocco Pettorale", "reason": "La Panca Piana è troppo vicina alla presa stretta.", "rx": "Panca con fermo lungo, Panca a presa larga, Croci manubri"},
            "quad_dom": {"link": "Quadricipiti / Squat", "type": "Deficit Quadricipiti", "reason": "Lo Stacco è sproporzionatamente più forte dello Squat.", "rx": "Squat con pausa, Squat Frontale, Leg Press"},
            "shoulders": {"link": "Spalle / Deltoidi", "type": "Blocco Spalle", "reason": "Il Lento Avanti (OHP) è troppo debole rispetto alla Panca.", "rx": "Military Press, Lento con manubri, Alzate laterali"},
            "shoulder_dom": {"link": "Spalle / Dominanza Tricipiti", "type": "Meccanica Panca", "reason": "Il Lento Avanti è sproporzionatamente forte rispetto alla Panca.", "rx": "Focus su ipertrofia petto, volume tecnico sulla panca"},
            "bilat_def": {"link": "Bilaterale / Core", "type": "Coordinazione Bilaterale", "reason": "Il Bulgarian SS è sproporzionatamente forte rispetto allo Squat.", "rx": "Lavoro tecnico sullo Squat, stabilità del core, squat senza cintura"}
        },
        "arms_labels": ["Corte", "Medie", "Lunghe"], "legs_labels": ["Corte", "Medie", "Lunghe"],
        "height_lbl": "Altezza",
        "wrist_lbl": "Circonferenza Polso",
        "ankle_lbl": "Circonferenza Caviglia",
        "bf_curr_lbl": "Body Fat Attuale (%)",
        "bf_tgt_lbl": "Body Fat Target (%)",
        "potential_section_title": "🧬 Prossimità al Potenziale Muscolare (Casey Butt)",
        "current_lbm_lbl": "Massa Magra Attuale (LBM)",
        "max_lbm_lbl": "LBM Massima Potenziale al Target",
        "max_wt_lbl": "Peso Corporeo Massimo al Target",
        "potential_diff_lbl": "Muscolo Rimanente da Guadagnare",
        "level_lbl": "Prossimità al Potenziale Muscolare",
        "potential_analysis_title": "🧬 Analisi del Potenziale Muscolare",
        "proximity_delta_lbl": "della stima teorica LBM",
        "timeline_lbl": "🏆 Tabella di Marcia Evoluzione Muscolare",
        "timeline_desc": "Tempo stimato per raggiungere le soglie chiave del potenziale muscolare con un tasso di crescita mensile naturale ottimale:",
        "rate_growth_lbl": "Tasso di Crescita Mensile Ottimale",
        "months_unit": "mesi",
        "reached_lbl": "Raggiunto / Alta Prossimità",
        "impossible_lbl": "Già Raggiunto!",
        "level_names": ["Margine di crescita elevato", "Moderata prossimità", "Alta prossimità", "Alta prossimità al potenziale calcolato"],
        "no_lifts_warn": "Inserisci i tuoi massimali di 1RM per avviare l'analisi diagnostica biomeccanica.",
        "biomech_title": "📊 Analisi Profilo di Resistenza vs Curva di Forza",
        "biomech_caption": "Mappa matematicamente se i tuoi esercizi coprono tutte le lunghezze muscolari (Stretch-Mediated Hypertrophy / Peak Contraction) e i vettori di movimento.",
        "routine_title": "🏋️ Routine di Supporto",
        "routine_help": "Seleziona gli esercizi che compongono la tua attuale routine di supporto.",
        "score_stretch": "Punteggio Stretch",
        "score_peak": "Punteggio Peak",
        "vectors_covered": "Vettori Coperti",
        "warn_stretch": "⚠️ **Carenza in Allungamento**: La tua routine ha uno stimolo insufficiente nella fase di massimo allungamento. Rischi di perdere l'ipertrofia mediata da stiramento (Stretch-Mediated Hypertrophy).",
        "warn_peak": "⚠️ **Carenza in Accorciamento**: Manca tensione nella fase di massimo accorciamento (Peak Contraction) per questo gruppo muscolare.",
        "suggest_stretch": "Consigliati per Stretch (≥ 0.8):",
        "suggest_peak": "Consigliati per Peak Contraction (≥ 0.8):",
        "optimal_profile": "✅ **Profilo Biomeccanico Equilibrato**: Lo stimolo è biomeccanicamente equilibrato sia in allungamento che in accorciamento!",
        "muscle_groups": {
            "Chest": "Petto / Pettorali",
            "Quads": "Quadricipiti",
            "Hamstrings": "Flessori / Catena Posteriore",
            "Back": "Dorso"
        }
    },
    "Español": {
        "title": "🔬 El Mapper del Punto Débil",
        "caption": "Identifica cuellos de botella biomecánicos.",
        "sidebar_anthro": "🧬 Antropometría", "limb_len": "Brazos", "femur_len": "Fémur", "bw": "Peso",
        "note": "📊 **Nota**: Brazos largos aumentan torque.",
        "primary_lifts": "🔴 Principales", "accessory_diag": "🔵 Accesorios",
        "radar_title": "🌐 Radar", "actual_force": "Real", "physics_ideal": "Ideal",
        "diag_title": "📋 Diagnóstico", "balanced": "Equilibrado.",
        "prescription": "Solución", "finding": "Resultado", "unit_label": "Unidades",
        "math_title": "📐 Lógica Científica",
        "math_torque": "1. Torque", "math_torque_desc": "Torque proporcional a longitud:",
        "math_ma": "2. Ventaja Mecánica", "math_ma_desc": "Eficiencia por palanca:",
        "math_ideal": "3. Mapeo Ideal", "math_ideal_desc": "Ajuste por antropometría:",
        "diagnostics": {
            "triceps": {"link": "Tríceps", "type": "Bloqueo", "reason": "Banca/Cerrado alta.", "rx": "JM Press"},
            "post_chain": {"link": "C. Posterior", "type": "Déficit", "reason": "Muerto/Sentadilla baja.", "rx": "Peso Muerto Rumano"},
            "stability": {"link": "Estabilidad", "type": "Déficit", "reason": "Debilidad pierna.", "rx": "Sentadilla Búlgara"}
        },
        "arms_labels": ["Cortos", "Medios", "Largos"], "legs_labels": ["Cortos", "Medios", "Largos"],
        "biomech_title": "📊 Análisis del Perfil de Resistencia vs Curva de Fuerza",
        "biomech_caption": "Mapea la eficacia biomecánica de tus ejercicios: estiramiento máximo, contracción máxima y vectores de carga.",
        "routine_title": "🏋️ Rutina de Soporte",
        "routine_help": "Selecciona los ejercicios que componen tu rutina de soporte actual.",
        "score_stretch": "Puntaje de Estiramiento",
        "score_peak": "Puntaje de Contracción",
        "vectors_covered": "Vectores Cubiertos",
        "warn_stretch": "⚠️ **Deficiencia de Estiramiento**: Tu rutina tiene un estímulo insuficiente en la posición de estiramiento.",
        "warn_peak": "⚠️ **Deficiencia de Contracción**: Falta tensión en la fase de contracción máxima para este grupo muscular.",
        "suggest_stretch": "Recomendados para Estiramiento (≥ 0.8):",
        "suggest_peak": "Recomendados para Contracción Máxima (≥ 0.8):",
        "optimal_profile": "✅ **Perfil Biomecánico Equilibrado**: ¡El estímulo es óptimo tanto en estiramiento como en contracción!",
        "muscle_groups": {
            "Chest": "Pecho / Pectorales",
            "Quads": "Cuádriceps",
            "Hamstrings": "Isquiotibiales / Cadena Posterior",
            "Back": "Espalda / Dorsales"
        }
    },
    "Français": {
        "title": "🔬 Le Mapper de Point Faible",
        "caption": "Identifiez les goulots biomécaniques.",
        "sidebar_anthro": "🧬 Anthropométrie", "limb_len": "Bras", "femur_len": "Fémur", "bw": "Poids",
        "note": "📊 **Note**: Membres longs = plus de couple.",
        "primary_lifts": "🔴 Principaux", "accessory_diag": "🔵 Accessoires",
        "radar_title": "🌐 Radar", "actual_force": "Réelle", "physics_ideal": "Idéal",
        "diag_title": "📋 Diagnostic", "balanced": "Équilibré.",
        "prescription": "Prescription", "finding": "Résultat", "unit_label": "Unités",
        "math_title": "📐 Logique Scientifique",
        "math_torque": "1. Couple", "math_torque_desc": "Couple proportionnel longueur:",
        "math_ma": "2. Avantage Meccanique", "math_ma_desc": "Efficacité par leviers:",
        "math_ideal": "3. Cartographie", "math_ideal_desc": "Ajustement force:",
        "diagnostics": {
            "triceps": {"link": "Triceps", "type": "Goulot", "reason": "Couché/Serré élevé.", "rx": "JM Press"},
            "post_chain": {"link": "C. Postérieure", "type": "Déficit", "reason": "Terre/Squat bas.", "rx": "S.D.T. Roumain"},
            "stability": {"link": "Stabilité", "type": "Déficit", "reason": "Faiblesse jambe.", "rx": "Split Squat Bulgare"}
        },
        "arms_labels": ["Courts", "Moyens", "Longs"], "legs_labels": ["Courts", "Moyens", "Longs"],
        "biomech_title": "📊 Analyse du Profil de Résistance vs Courbe de Force",
        "biomech_caption": "Cartographiez l'efficacité biomécanique de vos exercices : étirement maximal, contraction maximale et vecteurs de charge.",
        "routine_title": "🏋️ Routine de Soutien",
        "routine_help": "Sélectionnez les exercices qui composent votre routine de soutien actuelle.",
        "score_stretch": "Score d'Étirement",
        "score_peak": "Score de Contraction",
        "vectors_covered": "Vecteurs Couverts",
        "warn_stretch": "⚠️ **Déficit d'Étirement**: Votre routine présente un stimulus insuffisant en position étirée.",
        "warn_peak": "⚠️ **Déficit de Contraction**: Manque de tension dans la phase de contraction maximale pour ce groupe musculaire.",
        "suggest_stretch": "Recommandés pour l'Étirement (≥ 0.8):",
        "suggest_peak": "Recommandés pour la Contraction Maximale (≥ 0.8):",
        "optimal_profile": "✅ **Profil Biomécanique Équilibré**: Le stimulus est optimal en étirement et en contraction !",
        "muscle_groups": {
            "Chest": "Poitrine / Pectoraux",
            "Quads": "Quadriceps",
            "Hamstrings": "Ischio-jambiers / Chaîne Postérieure",
            "Back": "Dos / Dorsaux"
        }
    },
    "Deutsch": {
        "title": "🔬 Schwachstellen-Mapper",
        "caption": "Biomechanische Engpässe erkennen.",
        "sidebar_anthro": "🧬 Anthropometrie", "limb_len": "Arme", "femur_len": "Oberschenkel", "bw": "Gewicht",
        "note": "📊 **Hinweis**: Lange Gliedmaßen = mehr Drehmoment.",
        "primary_lifts": "🔴 Hauptübungen", "accessory_diag": "🔵 Zubehör",
        "radar_title": "🌐 Radar", "actual_force": "Kraft", "physics_ideal": "Ideal",
        "diag_title": "📋 Diagnose", "balanced": "Ausgeglichen.",
        "prescription": "Lösung", "finding": "Befund", "unit_label": "Einheit",
        "math_title": "📐 Wissenschaftliche Logik",
        "math_torque": "1. Drehmoment", "math_torque_desc": "Drehmoment proportional Länge:",
        "math_ma": "2. Hebel-Vorteil", "math_ma_desc": "Effizienz durch Hebel:",
        "math_ideal": "3. Leistung", "math_ideal_desc": "Kraftanpassung:",
        "diagnostics": {
            "triceps": {"link": "Trizeps", "type": "Engpass", "reason": "Bank/Eng hoch.", "rx": "JM Press"},
            "post_chain": {"link": "Hintere Kette", "type": "Defizit", "reason": "Heben/Beuge niedrig.", "rx": "Kreuzheben"},
            "stability": {"link": "Stabilität", "type": "Defizit", "reason": "Einbeinschwäche.", "rx": "Split Squat"}
        },
        "arms_labels": ["Kurz", "Mittel", "Lang"], "legs_labels": ["Kurz", "Mittel", "Lang"],
        "biomech_title": "📊 Analyse des Widerstandsprofils vs. Kraftkurve",
        "biomech_caption": "Bilden Sie die biomechanische Wirksamkeit Ihrer Übungen ab: maximale Dehnung, maximale Kontraktion und Lastvektoren.",
        "routine_title": "🏋️ Unterstützende Routine",
        "routine_help": "Wählen Sie die Übungen aus, die Ihre aktuelle Routine bilden.",
        "score_stretch": "Dehnungswert",
        "score_peak": "Kontraktionswert",
        "vectors_covered": "Abgedeckte Vektoren",
        "warn_stretch": "⚠️ **Dehnungsdefizit**: Ihre Routine bietet unzureichenden Reiz in der Dehnungsposition.",
        "warn_peak": "⚠️ **Kontraktionsdefizit**: Fehlende Spannung in der maximalen Kontraktionsphase für diese Muskelgruppe.",
        "suggest_stretch": "Empfohlen für Dehnung (≥ 0.8):",
        "suggest_peak": "Empfohlen für Kontraktion (≥ 0.8):",
        "optimal_profile": "✅ **Ausgeglichenes biomechanisches Profil**: Der Reiz ist sowohl in der Dehnung als auch in der Kontraktion optimal!",
        "muscle_groups": {
            "Chest": "Brust",
            "Quads": "Oberschenkel",
            "Hamstrings": "Beinbeuger / Hintere Kette",
            "Back": "Rücken / Latissimus"
        }
    }
}

def get_translation(lang_key, key, subkey=None):
    lang_dict = LANGUAGES.get(lang_key, LANGUAGES["English"])
    if subkey:
        parent = lang_dict.get(key, LANGUAGES["English"].get(key, {}))
        return parent.get(subkey, LANGUAGES["English"].get(key, {}).get(subkey, ""))
    return lang_dict.get(key, LANGUAGES["English"].get(key, ""))

def safe_div(num, den):
    if den == 0.0:
        return float('inf') if num > 0.0 else 0.0
    return float(num) / float(den)

# --- 2. BIOMECHANICAL EXERCISE MATRIX ---
EXERCISE_BIOMECHANICS = {
    # Chest
    "Bench Press": {"target": "Chest", "stretch": 0.7, "peak": 0.3, "vector": "Horizontal"},
    "Incline Bench": {"target": "Chest", "stretch": 0.8, "peak": 0.3, "vector": "Incline"},
    "Close-Grip Bench": {"target": "Chest", "stretch": 0.5, "peak": 0.4, "vector": "Horizontal"},
    "Dips": {"target": "Chest", "stretch": 0.9, "peak": 0.2, "vector": "Decline"},
    "Cable Flyes": {"target": "Chest", "stretch": 0.6, "peak": 0.9, "vector": "Isolated_Acc"},
    "DB Flyes": {"target": "Chest", "stretch": 0.9, "peak": 0.0, "vector": "Horizontal"},
    
    # Quads
    "Squat": {"target": "Quads", "stretch": 0.9, "peak": 0.1, "vector": "Vertical"},
    "Bulgarian SS": {"target": "Quads", "stretch": 0.8, "peak": 0.2, "vector": "Vertical"},
    "Leg Extension": {"target": "Quads", "stretch": 0.1, "peak": 1.0, "vector": "Isolated_Acc"},
    "Leg Press": {"target": "Quads", "stretch": 0.7, "peak": 0.3, "vector": "Vertical"},
    "Hack Squat": {"target": "Quads", "stretch": 0.9, "peak": 0.2, "vector": "Vertical"},
    
    # Hamstrings
    "Deadlift": {"target": "Hamstrings", "stretch": 0.3, "peak": 0.6, "vector": "Vertical"},
    "RDL": {"target": "Hamstrings", "stretch": 0.9, "peak": 0.2, "vector": "Vertical"},
    "Leg Curl": {"target": "Hamstrings", "stretch": 0.3, "peak": 0.9, "vector": "Isolated_Acc"},
    "Good Morning": {"target": "Hamstrings", "stretch": 0.9, "peak": 0.1, "vector": "Vertical"},
    
    # Back
    "Pullups": {"target": "Back", "stretch": 0.8, "peak": 0.5, "vector": "Vertical"},
    "Barbell Row": {"target": "Back", "stretch": 0.6, "peak": 0.7, "vector": "Horizontal"},
    "Lat Pulldown": {"target": "Back", "stretch": 0.7, "peak": 0.6, "vector": "Vertical"}
}

def analyze_resistance_profiles(selected_exercises):
    targets = ["Chest", "Quads", "Hamstrings", "Back"]
    results = {t: {"stretch": 0.0, "peak": 0.0, "vectors": set()} for t in targets}
    for ex in selected_exercises:
        if ex in EXERCISE_BIOMECHANICS:
            data = EXERCISE_BIOMECHANICS[ex]
            t = data["target"]
            results[t]["stretch"] += data["stretch"]
            results[t]["peak"] += data["peak"]
            results[t]["vectors"].add(data["vector"])
    return results

class BiomechanicsLab:
    def __init__(self, data):
        self.arms = data['arms']; self.femurs = data['femurs']; self.lifts = data['lifts']
    def calculate_ideal(self):
        ma_bench = 1.0 / (self.arms ** 1.5); ma_squat = 1.0 / (self.femurs ** 1.2); ma_deadlift = (self.arms ** 1.2) / (self.femurs ** 0.8)
        base = self.lifts['Squat']
        return {
            'Squat': base, 'Bench Press': (base * 0.75) * (ma_bench / ma_squat), 'Deadlift': (base * 1.20) * (ma_deadlift / ma_squat),
            'Overhead Press': (base * 0.45) * (ma_bench / ma_squat), 'CGBP': (base * 0.65) * (ma_bench / ma_squat), 'Bulgarian SS': base * 0.40
        }

st.set_page_config(page_title="Weak-Link Mapper", layout="wide")
st.markdown("<style>.main { background-color: #0e1117; } .stMetric { background: rgba(255,255,255,0.05); padding: 15px; border-radius: 10px; border-left: 5px solid #00f2ff; } .report-card { background: rgba(0, 242, 255, 0.05); border: 1px solid #00f2ff; padding: 20px; border-radius: 15px; margin-bottom: 20px; } h1, h2, h3 { color: #00f2ff !important; }</style>", unsafe_allow_html=True)

# --- DISCLAIMER MODAL ---
if "disclaimer_accepted" not in st.session_state:
    st.session_state.disclaimer_accepted = False

# Skip disclaimer if query parameter is present
if st.query_params.get("skip_disclaimer") == "true":
    st.session_state.disclaimer_accepted = True

@st.dialog("Avviso importante", dismissible=False)
def show_disclaimer_modal():
    st.markdown("""
    Questo è uno strumento di supporto all'analisi e alla programmazione. I risultati mostrati sono stime orientative basate sui dati inseriti dall'utente e su modelli semplificati biomeccanici e prestativi.
    
    Le sezioni relative a colli di bottiglia, copertura degli esercizi, potenziale muscolare e timeline di crescita non costituiscono una diagnosi certa, una validazione scientifica individuale né un parere medico o professionale.
    
    Usa l'app come supporto pratico per ragionare sulla tua programmazione, non come fonte definitiva. Se i dati inseriti sono incompleti o inaccurati, anche l'output può esserlo.
    """)
    
    st.write("")
    dont_show = st.checkbox("Non mostrare di nuovo questo avviso in questo browser")
    
    st.write("")
    if st.button("Ho capito", use_container_width=True, type="primary"):
        st.session_state.disclaimer_accepted = True
        if dont_show:
            st.query_params["skip_disclaimer"] = "true"
        st.rerun()

if not st.session_state.disclaimer_accepted:
    show_disclaimer_modal()

with st.sidebar:
    st.header("⚙️ Config")
    lang_key = st.selectbox("Language", list(LANGUAGES.keys()))
    L = LANGUAGES[lang_key]; unit = st.radio(L["unit_label"], ["kg", "lbs"])
    is_metric = (unit == "kg")
    
    st.divider(); st.header(L["sidebar_anthro"])
    scale_map = {L["arms_labels"][0]: 0.9, L["arms_labels"][1]: 1.0, L["arms_labels"][2]: 1.15}
    legs_map = {L["legs_labels"][0]: 0.9, L["legs_labels"][1]: 1.0, L["legs_labels"][2]: 1.15}
    arms_val = scale_map[st.select_slider(L["limb_len"], options=L["arms_labels"], value=L["arms_labels"][1])]
    legs_val = legs_map[st.select_slider(L["femur_len"], options=L["legs_labels"], value=L["legs_labels"][1])]
    
    # Casey Butt Specific inputs
    st.divider(); st.header("📏 Skeletal & Body Composition")
    if is_metric:
        height = st.number_input(get_translation(lang_key, "height_lbl") + " (cm)", 130.0, 230.0, 175.0, step=1.0)
        wrist = st.number_input(get_translation(lang_key, "wrist_lbl") + " (cm)", 10.0, 25.0, 17.5, step=0.1)
        ankle = st.number_input(get_translation(lang_key, "ankle_lbl") + " (cm)", 12.0, 30.0, 22.0, step=0.1)
        bw = st.number_input(f"{L['bw']} (kg)", 30, 250, 80)
    else:
        height = st.number_input(get_translation(lang_key, "height_lbl") + " (in)", 50.0, 90.0, 68.9, step=0.1)
        wrist = st.number_input(get_translation(lang_key, "wrist_lbl") + " (in)", 4.0, 10.0, 6.89, step=0.05)
        ankle = st.number_input(get_translation(lang_key, "ankle_lbl") + " (in)", 4.5, 12.0, 8.66, step=0.05)
        bw = st.number_input(f"{L['bw']} (lbs)", 65, 550, 176)
        
    bf_current = st.number_input(get_translation(lang_key, "bf_curr_lbl"), 3.0, 50.0, 15.0, step=0.5)
    bf_target = st.number_input(get_translation(lang_key, "bf_tgt_lbl"), 3.0, 50.0, 12.0, step=0.5)
    
    st.info(L["note"])
    
    st.divider()
    st.header(L["routine_title"])
    selected_exercises = st.multiselect(
        label=L["routine_help"],
        options=list(EXERCISE_BIOMECHANICS.keys()),
        default=["Bench Press", "Close-Grip Bench", "Bulgarian SS"]
    )

st.title(L["title"]); st.caption(L["caption"])

def to_kg(v): return v / 2.20462 if unit == "lbs" else v
def from_kg(v): return v * 2.20462 if unit == "lbs" else v

col1, col2 = st.columns(2)
with col1:
    st.subheader(L["primary_lifts"])
    sq = st.number_input("Squat", 0, 1000, 140)
    bp = st.number_input("Bench Press", 0, 1000, 100)
    dl = st.number_input("Deadlift", 0, 1000, 180)
with col2:
    st.subheader(L["accessory_diag"])
    ohp = st.number_input("Overhead Press", 0, 500, 60)
    cgbp = st.number_input("Close-Grip Bench", 0, 1000, 85)
    bss = st.number_input("Bulgarian SS", 0, 500, 50)

lab = BiomechanicsLab({'arms': arms_val, 'femurs': legs_val, 'lifts': {k: to_kg(v) for k,v in {'Squat':sq, 'Bench Press':bp, 'Deadlift':dl, 'Overhead Press':ohp, 'CGBP':cgbp, 'Bulgarian SS':bss}.items()}})
ideal = lab.calculate_ideal()

st.divider(); c_res1, c_res2 = st.columns(2)
with c_res1:
    st.subheader(L["radar_title"])
    cats = list(ideal.keys()); fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=[from_kg(lab.lifts[c]) for c in cats], theta=cats, fill='toself', name=L["actual_force"], line_color='#00f2ff'))
    fig.add_trace(go.Scatterpolar(r=[from_kg(ideal[c]) for c in cats], theta=cats, fill='toself', name=L["physics_ideal"], line_color='rgba(255,255,255,0.2)', line_dash='dot'))
    fig.update_layout(polar=dict(bgcolor="rgba(0,0,0,0)", radialaxis=dict(visible=True, gridcolor="#444")), template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

with c_res2:
    st.subheader(L["diag_title"])
    diagnostics_triggered = []
    
    # Check if all lifts are zero
    all_zero = all(v == 0.0 for v in lab.lifts.values())
    
    if all_zero:
        st.warning(get_translation(lang_key, "no_lifts_warn"))
    else:
        # 1. Triceps Bottleneck (Bench/CGBP > 1.25)
        ratio_bench_cgbp = safe_div(lab.lifts['Bench Press'], lab.lifts['CGBP'])
        if ratio_bench_cgbp > 1.25:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "triceps"))
            
        # 2. Pectoral/Chest Bottleneck (Bench/CGBP < 1.05)
        if 0.0 < ratio_bench_cgbp < 1.05:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "pectoral"))
            
        # 3. Posterior Chain Deficit (Deadlift/Squat < 1.1)
        ratio_dl_sq = safe_div(lab.lifts['Deadlift'], lab.lifts['Squat'])
        if 0.0 < ratio_dl_sq < 1.1:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "post_chain"))
            
        # 4. Quad Dominance / Squat Bottleneck (Deadlift/Squat > 1.6)
        if ratio_dl_sq > 1.6:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "quad_dom"))
            
        # 5. Shoulder/Deltoid Bottleneck (OHP/Bench < 0.45)
        ratio_ohp_bench = safe_div(lab.lifts['Overhead Press'], lab.lifts['Bench Press'])
        if 0.0 < ratio_ohp_bench < 0.45:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "shoulders"))
            
        # 6. Shoulder Dominance / Bench Bottleneck (OHP/Bench > 0.70)
        if ratio_ohp_bench > 0.70:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "shoulder_dom"))
            
        # 7. Unilateral Deficit / Stability Bottleneck (BSS/Squat < 0.30)
        ratio_bss_sq = safe_div(lab.lifts['Bulgarian SS'], lab.lifts['Squat'])
        if 0.0 < ratio_bss_sq < 0.30:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "stability"))
            
        # 8. Bilateral Deficit / Core Limit (BSS/Squat > 0.60)
        if ratio_bss_sq > 0.60:
            diagnostics_triggered.append(get_translation(lang_key, "diagnostics", "bilat_def"))
            
        # Display Diagnostics
        if not diagnostics_triggered:
            st.success(get_translation(lang_key, "balanced"))
        else:
            for d in diagnostics_triggered:
                st.markdown(f'''
                <div class="report-card">
                    <h4 style="margin:0 0 8px 0; color:#00f2ff;">🔗 {d["link"]} - <span style="font-size: 14px; font-weight: normal; color: #ff4b4b;">{d["type"]}</span></h4>
                    <p style="margin:0 0 6px 0;"><b>{get_translation(lang_key, "finding")}:</b> {d["reason"]}</p>
                    <p style="margin:0; color:#00f2ff"><b>{get_translation(lang_key, "prescription")}:</b> {d["rx"]}</p>
                </div>
                ''', unsafe_allow_html=True)

# --- NEW RESISTANCE PROFILE VS STRENGTH CURVE SECTION ---
st.divider()
st.header(get_translation(lang_key, "biomech_title"))
st.caption(get_translation(lang_key, "biomech_caption"))

# Run analysis
biomech_results = analyze_resistance_profiles(selected_exercises)

# Display for each muscle group
for target, res in biomech_results.items():
    translated_target = get_translation(lang_key, "muscle_groups", target)
    st.subheader(f"💪 {translated_target}")
    
    col_s, col_p, col_v = st.columns(3)
    with col_s:
        st.metric(
            label=get_translation(lang_key, "score_stretch"),
            value=f"{res['stretch']:.2f}"
        )
    with col_p:
        st.metric(
            label=get_translation(lang_key, "score_peak"),
            value=f"{res['peak']:.2f}"
        )
    with col_v:
        vectors_str = ", ".join(res["vectors"]) if res["vectors"] else "--"
        st.metric(
            label=get_translation(lang_key, "vectors_covered"),
            value=str(len(res["vectors"])),
            delta=vectors_str,
            delta_color="off"
        )
        
    # Motor Diagnostic Logic
    is_optimal = True
    
    if res["stretch"] < 0.6:
        is_optimal = False
        st.warning(get_translation(lang_key, "warn_stretch"))
        # Dynamic suggestions for stretch >= 0.8
        stretch_suggestions = [
            ex for ex, data in EXERCISE_BIOMECHANICS.items()
            if data["target"] == target and data["stretch"] >= 0.8
        ]
        if stretch_suggestions:
            st.markdown(
                f"💡 **{get_translation(lang_key, 'suggest_stretch')}** " + 
                ", ".join([f"`{ex}`" for ex in stretch_suggestions])
            )
            
    if res["peak"] < 0.6:
        is_optimal = False
        st.warning(get_translation(lang_key, "warn_peak"))
        # Dynamic suggestions for peak >= 0.8
        peak_suggestions = [
            ex for ex, data in EXERCISE_BIOMECHANICS.items()
            if data["target"] == target and data["peak"] >= 0.8
        ]
        if peak_suggestions:
            st.markdown(
                f"💡 **{get_translation(lang_key, 'suggest_peak')}** " + 
                ", ".join([f"`{ex}`" for ex in peak_suggestions])
            )
            
    if is_optimal:
        st.success(get_translation(lang_key, "optimal_profile"))
        
    st.write("")

# --- NEW CASEY BUTT MAXIMUM MUSCULAR POTENTIAL SECTION ---
st.divider()

denom_w = 322.4 if is_metric else 22.667
denom_a = 241.9 if is_metric else 17.01

# Calculate LBM potential at target body fat
lbm_max_target = (height ** 1.5) * (np.sqrt(wrist)/denom_w + np.sqrt(ankle)/denom_a) * (bf_target/224.0 + 1.0)

# Calculate LBM potential at current body fat
lbm_max_current = (height ** 1.5) * (np.sqrt(wrist)/denom_w + np.sqrt(ankle)/denom_a) * (bf_current/224.0 + 1.0)

# Calculate current LBM
lbm_current = bw * (1.0 - bf_current/100.0)

# Calculate proximity percentage
proximity = safe_div(lbm_current, lbm_max_current)

# Determine levels and training age based on muscular potential
if proximity < 0.82:
    level_idx = 0  # Beginner
    opt_rate = "1.0% - 1.5%"
    opt_rate_val = 0.0125
elif proximity < 0.92:
    level_idx = 1  # Intermediate
    opt_rate = "0.5% - 1.0%"
    opt_rate_val = 0.0075
elif proximity < 0.98:
    level_idx = 2  # Advanced
    opt_rate = "0.25% - 0.5%"
    opt_rate_val = 0.0035
else:
    level_idx = 3  # Elite / Limit
    opt_rate = "< 0.25%"
    opt_rate_val = 0.001

level_name = get_translation(lang_key, "level_names")[level_idx]

# Muscle remaining to gain
muscle_remaining = lbm_max_target - lbm_current
if muscle_remaining < 0.0:
    muscle_remaining = 0.0

# Max weight at target body fat
max_weight_target = safe_div(lbm_max_target, (1.0 - bf_target/100.0))

# Simulate timeline month-by-month
milestones = {90: None, 95: None, 98: None}
sim_lbm = lbm_current
sim_bw = bw
max_months = 120

for m in range(1, max_months + 1):
    step_lbm_max_current = (height ** 1.5) * (np.sqrt(wrist)/denom_w + np.sqrt(ankle)/denom_a) * (bf_current/224.0 + 1.0)
    step_prox = safe_div(sim_lbm, step_lbm_max_current)
    
    if step_prox >= 0.98:
        bw_growth_rate = 0.002
        muscle_fraction = 0.25
    elif step_prox >= 0.92:
        bw_growth_rate = 0.005
        muscle_fraction = 0.35
    elif step_prox >= 0.82:
        bw_growth_rate = 0.010
        muscle_fraction = 0.50
    else:
        bw_growth_rate = 0.015
        muscle_fraction = 0.65
        
    monthly_bw_gain = sim_bw * bw_growth_rate
    monthly_lbm_gain = monthly_bw_gain * muscle_fraction
    
    sim_lbm += monthly_lbm_gain
    sim_bw += monthly_bw_gain
    
    for pct in milestones.keys():
        if milestones[pct] is None and sim_lbm >= (pct / 100.0) * lbm_max_target:
            milestones[pct] = m

# Section Heading
st.header(get_translation(lang_key, "potential_section_title"))

col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    st.metric(
        label=get_translation(lang_key, "current_lbm_lbl"),
        value=f"{lbm_current:.1f} {unit}",
        delta=f"{(proximity*100):.1f}% {get_translation(lang_key, 'proximity_delta_lbl')}"
    )
with col_m2:
    st.metric(
        label=get_translation(lang_key, "max_lbm_lbl"),
        value=f"{lbm_max_target:.1f} {unit}",
        delta=None
    )
with col_m3:
    st.metric(
        label=get_translation(lang_key, "max_wt_lbl"),
        value=f"{max_weight_target:.1f} {unit}",
        delta=f"at {bf_target}% BF"
    )

st.write("---")

col_l, col_r = st.columns(2)
with col_l:
    st.subheader(get_translation(lang_key, "potential_analysis_title"))
    colors = ["#2ecc71", "#3498db", "#e67e22", "#f1c40f"]
    badge_color = colors[level_idx]
    
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; margin-bottom: 15px;">
        <p style="margin: 0; font-size: 14px; color: #aaa;">{get_translation(lang_key, 'level_lbl')}</p>
        <h3 style="margin: 5px 0 0 0; color: {badge_color};">{level_name}</h3>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; margin-bottom: 15px;">
        <p style="margin: 0; font-size: 14px; color: #aaa;">{get_translation(lang_key, 'rate_growth_lbl')}</p>
        <h3 style="margin: 5px 0 0 0; color: #00f2ff;">{opt_rate} / month</h3>
        <p style="margin: 5px 0 0 0; font-size: 12px; color: #888;">
            ~{(bw * opt_rate_val):.2f} {unit} of weight gain per month.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); padding: 15px; border-radius: 10px;">
        <p style="margin: 0; font-size: 14px; color: #aaa;">{get_translation(lang_key, 'potential_diff_lbl')}</p>
        <h3 style="margin: 5px 0 0 0; color: #e74c3c;">{muscle_remaining:.1f} {unit}</h3>
    </div>
    """, unsafe_allow_html=True)

with col_r:
    st.subheader(get_translation(lang_key, "timeline_lbl"))
    st.write(get_translation(lang_key, "timeline_desc"))
    
    for pct in [90, 95, 98]:
        months_needed = milestones[pct]
        target_val = (pct / 100.0) * lbm_max_target
        
        if lbm_current >= target_val:
            display_time = get_translation(lang_key, "reached_lbl")
            progress_val = 1.0
            color_bar = "#2ecc71"
        elif months_needed is None:
            display_time = "--"
            progress_val = 0.0
            color_bar = "#e74c3c"
        else:
            display_time = f"{months_needed} {get_translation(lang_key, 'months_unit')}"
            progress_val = min(1.0, max(0.0, lbm_current / target_val))
            color_bar = "#00f2ff"
            
        st.markdown(f"""
        <div style="margin-bottom: 12px;">
            <div style="display: flex; justify-content: space-between; font-size: 14px; margin-bottom: 4px;">
                <span><b>{pct}% Potential LBM</b> ({target_val:.1f} {unit})</span>
                <span style="color: {color_bar}; font-weight: bold;">{display_time}</span>
            </div>
            <div style="background: rgba(255,255,255,0.1); width: 100%; height: 8px; border-radius: 4px; overflow: hidden;">
                <div style="background: {color_bar}; width: {progress_val*100}%; height: 100%;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

st.divider()
with st.expander(L["math_title"]):
    st.markdown(f"#### {L['math_torque']}")
    st.write(L['math_torque_desc'])
    st.latex(r"\tau = r \times F \cdot \sin(\theta)")
    
    st.markdown(f"#### {L['math_ma']}")
    st.write(L['math_ma_desc'])
    st.latex(r"MA_{bench} = \frac{1}{L_{arms}^{1.5}}, \quad MA_{squat} = \frac{1}{L_{femur}^{1.2}}")
    
    st.markdown(f"#### {L['math_ideal']}")
    st.write(L['math_ideal_desc'])
    st.latex(r"F_{ideal} = F_{baseline} \cdot Ratio \cdot \left( \frac{MA_{target}}{MA_{baseline}} \right)")
    
    st.markdown(f"#### 4. {get_translation(lang_key, 'potential_section_title')}")
    st.write(
        "Dr. Casey Butt's formula estimates the maximum natural lean body mass (LBM) limit based on skeletal frames (wrist and ankle size) and height. Bone size dictates the muscular structural limit of natural athletes."
    )
    st.latex(r"M = H^{1.5} \times \left( \frac{\sqrt{W}}{C_w} + \frac{\sqrt{A}}{C_a} \right) \times \left( \frac{F}{224} + 1 \right)")
    st.write(
        "Where $M$ is maximum potential lean body mass, $H$ is height, $W$ is wrist circumference, $A$ is ankle circumference, and $F$ is body fat percentage. "
        "The constant $C_w$ is $322.4$ for metric (cm) or $22.667$ for imperial (inches). "
        "The constant $C_a$ is $241.9$ for metric (cm) or $17.01$ for imperial (inches)."
    )
