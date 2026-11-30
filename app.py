import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Finanzas Tatis — Plan Definitivo",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Montserrat', sans-serif;
        font-size: 15px;
        color: #3E2723;
    }

    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 3rem !important;
        max-width: 96% !important;
    }

    .stApp {
        background: linear-gradient(135deg, #FCE4EC 0%, #F3E5F5 50%, #E1BEE7 100%);
    }

    .header-box {
        text-align: center;
        background: linear-gradient(135deg, #7B1FA2 0%, #9C27B0 55%, #C2185B 100%);
        padding: 18px;
        border-radius: 16px;
        border: 2px solid #F8BBD0;
        box-shadow: 0 6px 20px rgba(123, 31, 162, 0.28);
        margin-bottom: 16px;
    }

    .header-title {
        font-weight: 900;
        font-size: 1.85rem;
        color: #FFFFFF;
        margin: 0;
    }

    .kpi-card {
        background-color: rgba(255, 255, 255, 0.96);
        padding: 14px;
        border-radius: 14px;
        border: 2px solid #BA68C8;
        text-align: center;
        box-shadow: 0 4px 12px rgba(123, 31, 162, 0.14);
    }

    .col-hdr {
        font-weight: 800;
        color: #4A148C;
        font-size: 13px;
        text-transform: uppercase;
        border-bottom: 2px solid #BA68C8;
        padding-bottom: 6px;
        margin-bottom: 6px;
    }

    .info-banner {
        background-color: rgba(255, 255, 255, 0.96);
        border-left: 6px solid #8E24AA;
        border-radius: 12px;
        padding: 14px 18px;
        margin: 12px 0 18px 0;
        box-shadow: 0 3px 10px rgba(74, 20, 140, 0.12);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def cop(valor: float) -> str:
    if valor < 0:
        return f"- $ {abs(valor):,.0f}".replace(",", ".")
    return f"$ {valor:,.0f}".replace(",", ".")


st.markdown(
    """
    <div class="header-box">
        <h1 class="header-title">🌸 Finanzas Tatis — Ruta Clara Quincena a Quincena 🌸</h1>
        <p style="color: #FCE4EC; margin: 4px 0 0 0; font-weight: 600;">
            Brayan (3 quincenas desde 15 ene) + Préstamo $1.5M (8 quincenas: abono 15 dic y sigue 15 ene) + Liquidación Enero
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "plan_tatis_v3" not in st.session_state:
    st.session_state.plan_tatis_v3 = [
        # --- HOY 30 NOVIEMBRE 2026 ---
        {"id": 1, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Saldo hoy (Nequi $81k + Davivienda $139k + Compensar $100k)", "categoria": "Ingresos / Caja", "entrada": 320000.0, "salida": 0.0, "hecho": True},
        {"id": 2, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Envío a Angely (hoy)", "categoria": "Varios / Familia", "entrada": 0.0, "salida": 104000.0, "hecho": False},
        {"id": 3, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Envío a mi tío (hoy)", "categoria": "Varios / Familia", "entrada": 0.0, "salida": 30000.0, "hecho": False},
        {"id": 4, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Préstamo Brayan (a 3 quincenas desde 15 ene)", "categoria": "Brayan", "entrada": 1000000.0, "salida": 0.0, "hecho": False},
        {"id": 5, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Préstamo nuevo $1.500.000 (a 8 quincenas)", "categoria": "Préstamo $1.5M", "entrada": 1500000.0, "salida": 0.0, "hecho": False},
        {"id": 6, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Factura Gas Vanti (pendiente cierre nov)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 810000.0, "hecho": False},
        {"id": 7, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Tarjeta de Crédito Bancolombia", "categoria": "TC Bancolombia", "entrada": 0.0, "salida": 360000.0, "hecho": False},
        {"id": 8, "fecha": "2026-11-30", "mes": "1. Noviembre 2026 (Hoy)", "concepto": "Saldo pendiente Nicolás (cierre nov)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},

        # --- DICIEMBRE 2026 ---
        {"id": 9, "fecha": "2026-12-03", "mes": "2. Diciembre 2026", "concepto": "San Andrés (3–6 dic: $1.066k isla) + Taxi regreso Bogotá ($150k)", "categoria": "Viaje San Andrés", "entrada": 0.0, "salida": 1216000.0, "hecho": False},
        {"id": 10, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Salario 1.ª quincena diciembre", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 11, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Prima navideña", "categoria": "Ingresos / Caja", "entrada": 1351600.0, "salida": 0.0, "hecho": False},
        {"id": 12, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Camilo (15 dic + abono prima)", "categoria": "Camilo", "entrada": 0.0, "salida": 800000.0, "hecho": False},
        {"id": 13, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Gerardo (tu mitad 50% — 15 dic)", "categoria": "Gerardo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 14, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Karen (15 dic)", "categoria": "Karen", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 15, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Apartado Gas Vanti (1.ª quincena dic)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 16, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Sistecrédito (4 cuotas activas dic)", "categoria": "Sistecrédito", "entrada": 0.0, "salida": 276705.0, "hecho": False},
        {"id": 17, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Factura Internet", "categoria": "Internet", "entrada": 0.0, "salida": 59000.0, "hecho": False},
        {"id": 18, "fecha": "2026-12-15", "mes": "2. Diciembre 2026", "concepto": "Préstamo $1.5M — Cuota 1 de 8 (abono arranque con prima)", "categoria": "Préstamo $1.5M", "entrada": 0.0, "salida": 115000.0, "hecho": False},
        {"id": 19, "fecha": "2026-12-30", "mes": "2. Diciembre 2026", "concepto": "Gerardo (tu mitad 50% — ¡Última cuota!)", "categoria": "Gerardo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 20, "fecha": "2026-12-31", "mes": "2. Diciembre 2026", "concepto": "Salario 2.ª quincena diciembre", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 21, "fecha": "2026-12-31", "mes": "2. Diciembre 2026", "concepto": "Camilo (quincenal 31 dic)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 22, "fecha": "2026-12-31", "mes": "2. Diciembre 2026", "concepto": "Apartado Gas Vanti (2.ª quincena dic)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 400000.0, "hecho": False},

        # --- ENERO 2027 ---
        {"id": 23, "fecha": "2027-01-15", "mes": "3. Enero 2027", "concepto": "Salario 1.ª quincena enero", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 24, "fecha": "2027-01-15", "mes": "3. Enero 2027", "concepto": "Camilo (15 ene)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 25, "fecha": "2027-01-15", "mes": "3. Enero 2027", "concepto": "Brayan (Cuota 1 de 3)", "categoria": "Brayan", "entrada": 0.0, "salida": 333333.0, "hecho": False},
        {"id": 26, "fecha": "2027-01-15", "mes": "3. Enero 2027", "concepto": "Préstamo $1.5M — Cuota 2 de 8", "categoria": "Préstamo $1.5M", "entrada": 0.0, "salida": 198000.0, "hecho": False},
        {"id": 27, "fecha": "2027-01-15", "mes": "3. Enero 2027", "concepto": "Sistecrédito", "categoria": "Sistecrédito", "entrada": 0.0, "salida": 276705.0, "hecho": False},
        {"id": 28, "fecha": "2027-01-15", "mes": "3. Enero 2027", "concepto": "Factura Internet", "categoria": "Internet", "entrada": 0.0, "salida": 59000.0, "hecho": False},
        {"id": 29, "fecha": "2027-01-31", "mes": "3. Enero 2027", "concepto": "Salario 2.ª quincena enero", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 30, "fecha": "2027-01-31", "mes": "3. Enero 2027", "concepto": "Camilo (31 ene)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 31, "fecha": "2027-01-31", "mes": "3. Enero 2027", "concepto": "Brayan (Cuota 2 de 3)", "categoria": "Brayan", "entrada": 0.0, "salida": 333333.0, "hecho": False},
        {"id": 32, "fecha": "2027-01-31", "mes": "3. Enero 2027", "concepto": "Préstamo $1.5M — Cuota 3 de 8", "categoria": "Préstamo $1.5M", "entrada": 0.0, "salida": 198000.0, "hecho": False},
        {"id": 33, "fecha": "2027-01-31", "mes": "3. Enero 2027", "concepto": "Gas Vanti (enero)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 400000.0, "hecho": False},

        # --- FEBRERO Y MARZO 2027 (ALIVIO DE VANTI Y CIERRE DE CUOTAS) ---
        {"id": 34, "fecha": "2027-02-15", "mes": "4. Febrero 2027", "concepto": "Salario 1.ª quincena febrero", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 35, "fecha": "2027-02-15", "mes": "4. Febrero 2027", "concepto": "Brayan (Cuota 3 de 3 — ¡Liquidado!)", "categoria": "Brayan", "entrada": 0.0, "salida": 333334.0, "hecho": False},
        {"id": 36, "fecha": "2027-02-15", "mes": "4. Febrero 2027", "concepto": "Préstamo $1.5M — Cuota 4 de 8", "categoria": "Préstamo $1.5M", "entrada": 0.0, "salida": 198000.0, "hecho": False},
        {"id": 37, "fecha": "2027-02-15", "mes": "4. Febrero 2027", "concepto": "Camilo (15 feb)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 38, "fecha": "2027-02-15", "mes": "4. Febrero 2027", "concepto": "Internet", "categoria": "Internet", "entrada": 0.0, "salida": 59000.0, "hecho": False},
        {"id": 39, "fecha": "2027-02-28", "mes": "4. Febrero 2027", "concepto": "Salario 2.ª quincena febrero", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 40, "fecha": "2027-02-28", "mes": "4. Febrero 2027", "concepto": "Préstamo $1.5M — Cuota 5 de 8", "categoria": "Préstamo $1.5M", "entrada": 0.0, "salida": 198000.0, "hecho": False},
        {"id": 41, "fecha": "2027-02-28", "mes": "4. Febrero 2027", "concepto": "Gas Vanti (ya reducido a ~$300k/mes)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 300000.0, "hecho": False},
    ]

# Simulador de liquidación en enero e interés del préstamo de $1.5M
st.markdown("### 🎛️ Simulador Interactivo (Ajusta con un clic)")
c_sim1, c_sim2 = st.columns(2)
with c_sim1:
    liq_enero = st.number_input(
        "💰 Posible liquidación / renovación de contrato en Enero ($)",
        min_value=0.0,
        max_value=15000000.0,
        value=0.0,
        step=100000.0,
        help="Escribe cuánto esperas que te paguen de liquidación en enero para ver cómo sube tu saldo."
    )
with c_sim2:
    cuota_15m = st.slider(
        "💳 Valor cuotas 2 a 8 del préstamo de $1.5M (según interés)",
        min_value=185000,
        max_value=230000,
        value=198000,
        step=5000,
        help="$187.500 = 0% interés | $198.000 = ~10% interés | $215.000 = ~15% interés"
    )

filas = []
for m in st.session_state.plan_tatis_v3:
    item = dict(m)
    if item["id"] in (26, 32, 36, 40):
        item["salida"] = float(cuota_15m)
    filas.append(item)

if liq_enero > 0:
    filas.append({
        "id": 999,
        "fecha": "2027-01-20",
        "mes": "3. Enero 2027",
        "concepto": "Ingreso por liquidación / renovación de contrato",
        "categoria": "Liquidación Enero",
        "entrada": float(liq_enero),
        "salida": 0.0,
        "hecho": False,
    })

df = pd.DataFrame(filas).sort_values(["fecha", "id"]).reset_index(drop=True)
df["neto"] = df["entrada"] - df["salida"]
df["saldo_acumulado"] = df["neto"].cumsum()

caja_actual = sum(m["entrada"] - m["salida"] for m in st.session_state.plan_tatis_v3 if m["hecho"])
neto_dic = df[df["mes"] == "2. Diciembre 2026"]["neto"].sum()
neto_ene = df[df["mes"] == "3. Enero 2027"]["neto"].sum()
neto_feb = df[df["mes"] == "4. Febrero 2027"]["neto"].sum()

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"<div class='kpi-card'><div>💰 Caja Ejecutada Hoy</div><div style='font-size:1.3rem;font-weight:900;color:#4A148C;'>{cop(caja_actual)}</div></div>", unsafe_allow_html=True)
with k2:
    st.markdown(f"<div class='kpi-card'><div>🎄 Neto Diciembre</div><div style='font-size:1.3rem;font-weight:900;color:{'#2E7D32' if neto_dic >= 0 else '#C2185B'};'>{cop(neto_dic)}</div></div>", unsafe_allow_html=True)
with k3:
    st.markdown(f"<div class='kpi-card'><div>🗓️ Neto Enero</div><div style='font-size:1.3rem;font-weight:900;color:{'#2E7D32' if neto_ene >= 0 else '#C2185B'};'>{cop(neto_ene)}</div></div>", unsafe_allow_html=True)
with k4:
    st.markdown(f"<div class='kpi-card'><div>🌿 Neto Febrero (Alivio)</div><div style='font-size:1.3rem;font-weight:900;color:{'#2E7D32' if neto_feb >= 0 else '#C2185B'};'>{cop(neto_feb)}</div></div>", unsafe_allow_html=True)

st.markdown(
    """
    <div class='info-banner'>
        <b>✅ Resumen de la estrategia:</b><br>
        1. <b>Hoy (30 nov):</b> Envías $104k a Angely y $30k a tu tío (te quedan $186k). Con los $1.0M de Brayan + $1.5M nuevos pagas Gas ($810k), TC ($360k) y Nicolás ($300k), y te quedan <b>$1.216.000</b> para San Andrés ($150k taxi regreso + $1.066k isla + $200k de tu mamá).<br>
        2. <b>Diciembre:</b> El 15 dic das un primer abono de <b>$115.000</b> del préstamo de $1.5M para quedar bien sin descuadrar a Camilo ($800k), Gerardo ($400k), Karen ($400k), Gas ($400k), Sistecrédito e Internet.<br>
        3. <b>Enero y Febrero:</b> Brayan arranca el 15 de enero (3 quincenas) y termina el 15 de febrero. Gerardo y Karen ya no están, y en febrero baja Vanti a ~$300k/mes.
    </div>
    """,
    unsafe_allow_html=True,
)

# Gráficos claros
st.markdown("### 📊 Gráficos de Entradas, Salidas y Saldo")
g1, g2 = st.columns(2)
with g1:
    st.markdown("**Entradas vs. Salidas por Mes**")
    res_mes = df.groupby("mes", sort=True)[["entrada", "salida"]].sum().rename(columns={"entrada": "Entradas ($)", "salida": "Salidas ($)"})
    st.bar_chart(res_mes, height=300)

with g2:
    st.markdown("**Total Salidas por Persona / Rubro**")
    res_cat = df[df["salida"] > 0].groupby("categoria")["salida"].sum().sort_values(ascending=False).rename("Salidas ($)")
    st.bar_chart(res_cat, height=300)

st.markdown("**Evolución de tu Saldo Acumulado**")
st.line_chart(df.groupby("fecha")["neto"].sum().cumsum().rename("Saldo Acumulado ($)"), height=260)

# Lista interactiva por etapa
st.markdown("### ✅ Lista Paso a Paso (Marca lo que vayas pagando o recibiendo)")
etapa = st.radio(
    "Selecciona etapa para leer fácil:",
    ["Todas", "1. Noviembre 2026 (Hoy)", "2. Diciembre 2026", "3. Enero 2027", "4. Febrero 2027"],
    horizontal=True,
)

vista = st.session_state.plan_tatis_v3 if etapa == "Todas" else [m for m in st.session_state.plan_tatis_v3 if m["mes"] == etapa]

hcols = st.columns([1.2, 3.5, 1.3, 1.3, 0.8])
for c, titulo in zip(hcols, ["Fecha", "Movimiento", "Entrada", "Salida", "Hecho"]):
    c.markdown(f"<div class='col-hdr'>{titulo}</div>", unsafe_allow_html=True)

for item in vista:
    idx = next(i for i, m in enumerate(st.session_state.plan_tatis_v3) if m["id"] == item["id"])
    val_sal = float(cuota_15m) if item["id"] in (26, 32, 36, 40) else float(item["salida"])

    rc = st.columns([1.2, 3.5, 1.3, 1.3, 0.8])
    rc[0].write(item["fecha"])
    rc[1].write(f"**{item['concepto']}** — *{item['categoria']}*")

    ne = rc[2].number_input("E", value=float(item["entrada"]), step=10000.0, label_visibility="collapsed", key=f"v3_e_{item['id']}")
    if ne != item["entrada"]:
        st.session_state.plan_tatis_v3[idx]["entrada"] = ne
        st.rerun()

    ns = rc[3].number_input("S", value=val_sal, step=10000.0, label_visibility="collapsed", key=f"v3_s_{item['id']}")
    if ns != val_sal:
        st.session_state.plan_tatis_v3[idx]["salida"] = ns
        st.rerun()

    nc = rc[4].checkbox("OK", value=item["hecho"], key=f"v3_c_{item['id']}")
    if nc != item["hecho"]:
        st.session_state.plan_tatis_v3[idx]["hecho"] = nc
        st.rerun()

st.download_button(
    "⬇️ Descargar todo en CSV para Excel",
    data=df.to_csv(index=False).encode("utf-8-sig"),
    file_name="plan_financiero_tatis.csv",
    mime="text/csv",
)
