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
            "triceps": {"link": "Triceps", "type": "Bottleneck", "reason": "High Bench/CGBP ratio.", "rx": "JM Presses"},
            "post_chain": {"link": "Post. Chain", "type": "Leverage Deficit", "reason": "Deadlift/Squat ratio low.", "rx": "RDLs"},
            "stability": {"link": "Stability", "type": "Unilateral Deficit", "reason": "Single-leg weakness.", "rx": "Bulgarian SS"}
        },
        "arms_labels": ["Short", "Medium", "Long"], "legs_labels": ["Short", "Medium", "Long"]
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
            "triceps": {"link": "Tricipite", "type": "Blocco", "reason": "Alto rapporto Panca/Stretta.", "rx": "JM Press"},
            "post_chain": {"link": "Catena Post.", "type": "Deficit di Leva", "reason": "Rapporto Stacco/Squat basso.", "rx": "Stacco Rumeno"},
            "stability": {"link": "Stabilità", "type": "Deficit Unilaterale", "reason": "Debolezza gamba singola.", "rx": "Bulgarian Split Squat"}
        },
        "arms_labels": ["Corte", "Medie", "Lunghe"], "legs_labels": ["Corte", "Medie", "Lunghe"]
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
        "arms_labels": ["Cortos", "Medios", "Largos"], "legs_labels": ["Cortos", "Medios", "Largos"]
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
        "math_ma": "2. Avantage Mécanique", "math_ma_desc": "Efficacité par leviers:",
        "math_ideal": "3. Cartographie", "math_ideal_desc": "Ajustement force:",
        "diagnostics": {
            "triceps": {"link": "Triceps", "type": "Goulot", "reason": "Couché/Serré élevé.", "rx": "JM Press"},
            "post_chain": {"link": "C. Postérieure", "type": "Déficit", "reason": "Terre/Squat bas.", "rx": "S.D.T. Roumain"},
            "stability": {"link": "Stabilité", "type": "Déficit", "reason": "Faiblesse jambe.", "rx": "Split Squat Bulgare"}
        },
        "arms_labels": ["Courts", "Moyens", "Longs"], "legs_labels": ["Courts", "Moyens", "Longs"]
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
        "arms_labels": ["Kurz", "Mittel", "Lang"], "legs_labels": ["Kurz", "Mittel", "Lang"]
    }
}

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

with st.sidebar:
    st.header("⚙️ Config")
    lang_key = st.selectbox("Language", list(LANGUAGES.keys()))
    L = LANGUAGES[lang_key]; unit = st.radio(L["unit_label"], ["kg", "lbs"])
    st.divider(); st.header(L["sidebar_anthro"])
    scale_map = {L["arms_labels"][0]: 0.9, L["arms_labels"][1]: 1.0, L["arms_labels"][2]: 1.15}
    legs_map = {L["legs_labels"][0]: 0.9, L["legs_labels"][1]: 1.0, L["legs_labels"][2]: 1.15}
    arms_val = scale_map[st.select_slider(L["limb_len"], options=L["arms_labels"], value=L["arms_labels"][1])]
    legs_val = legs_map[st.select_slider(L["femur_len"], options=L["legs_labels"], value=L["legs_labels"][1])]
    bw = st.number_input(f"{L['bw']}", 30, 500, 85); st.info(L["note"])

st.title(L["title"]); st.caption(L["caption"])
def to_kg(v): return v / 2.20462 if unit == "lbs" else v
def from_kg(v): return v * 2.20462 if unit == "lbs" else v

col1, col2 = st.columns(2)
with col1:
    st.subheader(L["primary_lifts"])
    sq = st.number_input("Squat", 0, 1000, 140); bp = st.number_input("Bench Press", 0, 1000, 100); dl = st.number_input("Deadlift", 0, 1000, 180)
with col2:
    st.subheader(L["accessory_diag"])
    ohp = st.number_input("Overhead Press", 0, 500, 60); cgbp = st.number_input("Close-Grip Bench", 0, 1000, 85); bss = st.number_input("Bulgarian SS", 0, 500, 50)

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
    st.subheader(L["diag_title"]); found = False
    if lab.lifts['Bench Press'] / lab.lifts['CGBP'] > 1.25:
        d = L["diagnostics"]["triceps"]; st.markdown(f'<div class="report-card"><h4>🔗 {d["link"]}</h4><p><b>{L["finding"]}:</b> {d["reason"]}</p><p style="color:#00f2ff"><b>{L["prescription"]}:</b> {d["rx"]}</p></div>', unsafe_allow_html=True); found = True
    if lab.lifts['Deadlift'] / lab.lifts['Squat'] < 1.1:
        d = L["diagnostics"]["post_chain"]; st.markdown(f'<div class="report-card"><h4>🔗 {d["link"]}</h4><p><b>{L["finding"]}:</b> {d["reason"]}</p><p style="color:#00f2ff"><b>{L["prescription"]}:</b> {d["rx"]}</p></div>', unsafe_allow_html=True); found = True
    if not found: st.success(L["balanced"])

st.divider()
with st.expander(L["math_title"]):
    st.markdown(f"#### {L['math_torque']}"); st.write(L['math_torque_desc']); st.latex(r"\tau = r \times F \cdot \sin(\theta)")
    st.markdown(f"#### {L['math_ma']}"); st.write(L['math_ma_desc']); st.latex(r"MA_{bench} = \frac{1}{L_{arms}^{1.5}}, \quad MA_{squat} = \frac{1}{L_{femur}^{1.2}}")
    st.markdown(f"#### {L['math_ideal']}"); st.write(L['math_ideal_desc']); st.latex(r"F_{ideal} = F_{baseline} \cdot Ratio \cdot \left( \frac{MA_{target}}{MA_{baseline}} \right)")
