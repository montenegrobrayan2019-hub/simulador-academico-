from decimal import Decimal, ROUND_HALF_UP
from html import escape
import streamlit as st
import base64
from pathlib import Path

st.set_page_config(page_title='Portal académico', page_icon='LOGO.png', layout='wide')

CURSOS = [
    ('EJ-01', 'Cátedra unicomfacauca', 3.8, 4.0, 3.9),
    ('EJ-02', 'Cálculo diferencial', 3.3, 3.7, 3.5),
    ('EJ-03', 'Fundamentos de programación', 4.2, 4.4, 4.3),
    ('EJ-04', 'Introducción a la ingeniería', 4.6, 4.8, 4.7),
    ('EJ-05', 'Lectoescritura', 4.0, 4.2, 4.1),
    ('EJ-06', 'Lógica matemática', 3.9, 4.1, 4.0),
]


def definitiva(a, b, c):
    return sum(Decimal(str(n)) * p for n, p in zip((a,b,c), map(Decimal, ('0.30','0.30','0.40')))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)


st.markdown('''<style>
:root { --navy:#133052; --blue:#145b91; --ink:#18334f; }
.stApp {background:#eef3f8;}
.block-container {max-width:1180px;padding-top:1.7rem;padding-bottom:2rem;}
.demo-banner {background:#fff0cc;border:1px solid #e7b757;color:#674400;padding:12px 16px;border-radius:10px;font-weight:750;letter-spacing:.025em;text-align:center;margin-bottom:14px;}
.portal-head {background:#12345a;border-radius:8px;padding:24px 26px;color:#fff;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;}
.portal-head h1 {font-size:clamp(1.5rem,4vw,2.3rem);color:white;margin:0;padding:0;line-height:1.2;}
.portal-head small {color:#d9e9f7;font-size:.95rem;}
.profile {display:flex;align-items:center;gap:12px;padding:9px 13px;background:#ffffff18;border:1px solid #ffffff40;border-radius:12px;}
.avatar {
    width: 65px;
    height: 65px;
    min-width: 65px;
    border-radius: 50%;
    object-fit: cover;
    object-position: center 40%;
    border: 2px solid white;
}
.profile strong {color:white;display:block;}
.panel {border:1px solid #d3dfeb;background:#fff;border-radius:12px;padding:18px 20px;margin:12px 0;color:#193750;}
.panel h2 {font-size:1.35rem;color:#193750;margin:0 0 7px;padding:0;}
.panel p {margin:3px 0;color:#40576b;}
.stTabs [data-baseweb="tab-list"] {gap:8px;flex-wrap:wrap;background:#145b91;border-radius:6px;padding:7px;margin-top:14px;}
.stTabs [data-baseweb="tab"] {background:#145b91;color:white;border:1px solid #b8d2e9;border-radius:6px;padding:10px 14px;height:auto;white-space:normal;}
.stTabs [aria-selected="true"] {background:#ffffff!important;color:#12345a!important;}
.stTabs [data-baseweb="tab-highlight"] {display:none;}
.tablebox {overflow-x:auto;border:1px solid #cbd9e7;border-radius:12px;background:white;}
.grades {border-collapse:collapse;width:100%;min-width:720px;color:#233a50;font-size:15px;}
.grades caption {caption-side:top;background:#dce8f3;color:#163b5a;font-weight:750;padding:11px;text-align:left;}
.grades th {background:#163f65;color:white;padding:13px 11px;text-align:center;font-size:13px;}
.grades td {padding:17px 11px;border:1px solid #e2e9f0;text-align:center;}
.grades td:nth-child(2) {text-align:left;font-weight:600;}
.grades tr:nth-child(even) {background:#f8fafc;}
.grades tr:last-child td {border-bottom:0;}
.badge {background:#e0f4e8;color:#16633b;border-radius:20px;font-size:12px;padding:5px 9px;font-weight:700;white-space:nowrap;}
.footer-demo {margin-top:18px;color:#4d6378;font-size:13px;text-align:center;padding:12px;border-top:1px solid #ccdbe8;}
[data-testid="stMetric"] {background:white;border:1px solid #d3dfeb;border-radius:11px;padding:12px 15px;}
@media(max-width:600px) {.block-container{padding-left:.9rem;padding-right:.9rem;}.portal-head{padding:16px;}.profile{width:auto;}.stTabs [data-baseweb="tab-list"]{gap:4px;}.stTabs [data-baseweb="tab"]{padding:8px 9px;font-size:13px;}.panel{padding:14px;}}
</style>''', unsafe_allow_html=True)

ruta_foto = Path(__file__).parent / "USER.jpeg"

foto_base64 = base64.b64encode(
    ruta_foto.read_bytes()
).decode("utf-8")

st.markdown(f"""
<div class="demo-banner">
CORPORACIÓN UNIVERSITARIA UNICOMFACAUCA
</div>
<div class="portal-head">
<div>
<small>CORPORACIÓN UNIVERSITARIA UNICOMFACAUCA</small>
<h1>Portal académico</h1>
<small>Información académica</small>
</div>
<div class="profile">
<img class="avatar" src="data:image/jpeg;base64,{foto_base64}">
<div>
<strong>FABIANA ALEJANDRA MACA VALENCIA</strong>
<small>Perfil de usuario · Notas oficiales</small>
</div>
</div>
</div>
""", unsafe_allow_html=True)

academica, simulador, acerca = st.tabs(['Información académica', 'Calculadora de notas', 'Información del proyecto'])

with academica:
    st.markdown('''<div class="panel"><h2>Calificaciones</h2><p> Periodo 2026 II · Semestre 1</p><p>Escala de 0,0 a 5,0 · Umbral de aprobación: 3,0</p></div>''', unsafe_allow_html=True)
    finales = [definitiva(a,b,c) for _,_,a,b,c in CURSOS]
    col1,col2,col3 = st.columns(3)
    col1.metric('Materias', len(CURSOS))
    col2.metric('Aprobadas', sum(x >= 3 for x in finales))
    col3.metric('Promedio simple', f'{sum(finales)/len(finales):.2f}'.replace('.',','))
    filas = ''
    for codigo, nombre, a,b,c in CURSOS:
        d = definitiva(a,b,c)
        filas += f'<tr><td>{escape(codigo)}</td><td>{escape(nombre)}</td><td>{a:.1f}</td><td>{b:.1f}</td><td>{c:.1f}</td><td><strong>{d:.1f}</strong></td><td><span class="badge">Aprobada</span></td></tr>'
    st.markdown(f'''<div class="tablebox"><table class="grades"><caption>Tabla de calificaciones oficiales — acreditadas </caption><thead><tr><th>Código</th><th>Asignatura</th><th>Corte 1<br>30%</th><th>Corte 2<br>30%</th><th>Corte 3<br>40%</th><th>Definitiva</th><th>Estado</th></tr></thead><tbody>{filas}</tbody></table></div>''', unsafe_allow_html=True)
    st.caption('En pantallas pequeñas, desplaza la tabla horizontalmente para ver todas las columnas.')

with simulador:
    st.subheader('Calculadora de calificaciones')
    st.caption('Prueba valores.')
    a = st.slider('Primer corte (30%)', 0.0, 5.0, 4.0, 0.1)
    b = st.slider('Segundo corte (30%)', 0.0, 5.0, 4.2, 0.1)
    c = st.slider('Tercer corte (40%)', 0.0, 5.0, 4.5, 0.1)
    d = definitiva(a,b,c)
    st.metric('Definitiva hipotética', f'{d:.1f}')
    st.progress(float(d)/5)
    if d >= 3:
        st.success('Resultado: aprobado')
    else:
        st.warning('Resultado: no aprobado')
    st.latex(r'N=0.30C_1+0.30C_2+0.40C_3')

with acerca:
    st.subheader('UNICOMFACAUCA')
    st.write('CORPORACIÓN UNIVERSITARIA UNICOMFACAUCA es una institución de educación superior ubicada en Popayán, Colombia.')
    st.write('Reglas institucionales certificadas.')

st.markdown('<div class="footer-demo">CORPORACIÓN UNIVERSITARIA UNICOMFACAUCA · PORTAL ACADEMICO · INSTITUCIONAL </div>', unsafe_allow_html=True)
