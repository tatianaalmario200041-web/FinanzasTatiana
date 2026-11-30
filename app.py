import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Finanzas Tatis — Decisión y Flujo Mensual",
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

    .verdict-box {
        background-color: rgba(255, 255, 255, 0.96);
        border-left: 6px solid #8E24AA;
        border-radius: 12px;
        padding: 14px 18px;
        margin-top: 10px;
        margin-bottom: 18px;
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
        <h1 class="header-title">🌸 Finanzas Tatis — Simulador, Gráficos y Control 🌸</h1>
        <p style="color: #FCE4EC; margin: 4px 0 0 0; font-weight: 600;">
            Decisión de los $2.500.000, viaje a San Andrés (3–6 dic) y movimiento de Enero (con liquidación / renovación)
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "movs_tatis_2026" not in st.session_state:
    st.session_state.movs_tatis_2026 = [
        # --- CIERRE NOVIEMBRE 2026 ---
        {"id": 1, "fecha": "2026-11-30", "mes": "Noviembre 2026", "concepto": "Saldo actual en cuenta", "categoria": "Ingresos / Caja", "entrada": 300000.0, "salida": 0.0, "hecho": True},
        {"id": 2, "fecha": "2026-11-30", "mes": "Noviembre 2026", "concepto": "Recibo del gas Vanti (pendiente cierre)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 810000.0, "hecho": False},
        {"id": 3, "fecha": "2026-11-30", "mes": "Noviembre 2026", "concepto": "Saldo pendiente Nicolás (cierre nov)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 4, "fecha": "2026-11-30", "mes": "Noviembre 2026", "concepto": "Tarjeta de Crédito Bancolombia", "categoria": "TC Bancolombia", "entrada": 0.0, "salida": 360000.0, "hecho": False},
        {"id": 5, "fecha": "2026-11-30", "mes": "Noviembre 2026", "concepto": "Préstamo Brayan (3 cuotas: 31 dic, 15 ene, 20 ene)", "categoria": "Brayan", "entrada": 1000000.0, "salida": 0.0, "hecho": False},
        {"id": 6, "fecha": "2026-11-30", "mes": "Noviembre 2026", "concepto": "Préstamo Nicolás (capital solicitado)", "categoria": "Nicolás", "entrada": 1500000.0, "salida": 0.0, "hecho": False},

        # --- DICIEMBRE 2026 ---
        {"id": 7, "fecha": "2026-12-03", "mes": "Diciembre 2026", "concepto": "Viaje San Andrés (3–6 dic) + taxi regreso ($150k)", "categoria": "San Andrés", "entrada": 0.0, "salida": 1330000.0, "hecho": False},
        {"id": 8, "fecha": "2026-12-07", "mes": "Diciembre 2026", "concepto": "Nicolás semanal (1 de 6)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 9, "fecha": "2026-12-14", "mes": "Diciembre 2026", "concepto": "Nicolás semanal (2 de 6)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 10, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Salario 1.ª quincena diciembre", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 11, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Prima navideña", "categoria": "Ingresos / Caja", "entrada": 1351600.0, "salida": 0.0, "hecho": False},
        {"id": 12, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Camilo (15 dic + abono prima)", "categoria": "Camilo", "entrada": 0.0, "salida": 800000.0, "hecho": False},
        {"id": 13, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Gerardo (50% cuota 15 dic)", "categoria": "Gerardo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 14, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Karen (15 dic)", "categoria": "Karen", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 15, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Apartado gas Vanti (quincena 1 dic)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 16, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Cuota Sistecrédito", "categoria": "Sistecrédito", "entrada": 0.0, "salida": 276900.0, "hecho": False},
        {"id": 17, "fecha": "2026-12-15", "mes": "Diciembre 2026", "concepto": "Factura Internet", "categoria": "Internet", "entrada": 0.0, "salida": 59000.0, "hecho": False},
        {"id": 18, "fecha": "2026-12-21", "mes": "Diciembre 2026", "concepto": "Nicolás semanal (3 de 6)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 19, "fecha": "2026-12-28", "mes": "Diciembre 2026", "concepto": "Nicolás semanal (4 de 6)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 20, "fecha": "2026-12-30", "mes": "Diciembre 2026", "concepto": "Gerardo (50% cuota 30 dic)", "categoria": "Gerardo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 21, "fecha": "2026-12-31", "mes": "Diciembre 2026", "concepto": "Salario 2.ª quincena diciembre", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 22, "fecha": "2026-12-31", "mes": "Diciembre 2026", "concepto": "Camilo (quincenal 31 dic)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 23, "fecha": "2026-12-31", "mes": "Diciembre 2026", "concepto": "Apartado gas Vanti (quincena 2 dic)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 24, "fecha": "2026-12-31", "mes": "Diciembre 2026", "concepto": "Brayan (Cuota 1 de 3)", "categoria": "Brayan", "entrada": 0.0, "salida": 333333.0, "hecho": False},

        # --- ENERO 2027 ---
        {"id": 25, "fecha": "2027-01-04", "mes": "Enero 2027", "concepto": "Nicolás semanal (5 de 6)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 26, "fecha": "2027-01-11", "mes": "Enero 2027", "concepto": "Nicolás semanal (6 de 6 + interés)", "categoria": "Nicolás", "entrada": 0.0, "salida": 600000.0, "hecho": False},
        {"id": 27, "fecha": "2027-01-15", "mes": "Enero 2027", "concepto": "Salario 1.ª quincena enero", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 28, "fecha": "2027-01-15", "mes": "Enero 2027", "concepto": "Camilo (15 ene)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 29, "fecha": "2027-01-15", "mes": "Enero 2027", "concepto": "Brayan (Cuota 2 de 3)", "categoria": "Brayan", "entrada": 0.0, "salida": 333333.0, "hecho": False},
        {"id": 30, "fecha": "2027-01-15", "mes": "Enero 2027", "concepto": "Cuota Sistecrédito", "categoria": "Sistecrédito", "entrada": 0.0, "salida": 276900.0, "hecho": False},
        {"id": 31, "fecha": "2027-01-15", "mes": "Enero 2027", "concepto": "Factura Internet", "categoria": "Internet", "entrada": 0.0, "salida": 59000.0, "hecho": False},
        {"id": 32, "fecha": "2027-01-20", "mes": "Enero 2027", "concepto": "Brayan (Cuota 3 de 3 - Final)", "categoria": "Brayan", "entrada": 0.0, "salida": 333334.0, "hecho": False},
        {"id": 33, "fecha": "2027-01-31", "mes": "Enero 2027", "concepto": "Salario 2.ª quincena enero", "categoria": "Ingresos / Caja", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 34, "fecha": "2027-01-31", "mes": "Enero 2027", "concepto": "Camilo (31 ene)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 35, "fecha": "2027-01-31", "mes": "Enero 2027", "concepto": "Gas Vanti (proyección ajuste)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 600000.0, "hecho": False},
    ]

# Botones de escenario rápido
st.markdown("### 🎯 Simulador de Decisión Antes de Pedir los $2.500.000")
b1, b2, b3 = st.columns(3)
if b1.button("📌 Ver Paquete $2.5M (Brayan + Nicolás)", use_container_width=True):
    st.session_state["sim_nic"] = True
    st.session_state["sim_bra"] = True
if b2.button("🛡️ Ver Solo Brayan ($1.0M) sin Semanal Nicolás", use_container_width=True):
    st.session_state["sim_nic"] = False
    st.session_state["sim_bra"] = True
if b3.button("🌿 Ver Sin Préstamos Nuevos", use_container_width=True):
    st.session_state["sim_nic"] = False
    st.session_state["sim_bra"] = False

if "sim_nic" not in st.session_state:
    st.session_state["sim_nic"] = True
if "sim_bra" not in st.session_state:
    st.session_state["sim_bra"] = True

sc1, sc2, sc3 = st.columns(3)
with sc1:
    incluir_nic = st.toggle("Préstamo Nicolás ($1.5M + cuotas)", value=st.session_state["sim_nic"])
    st.session_state["sim_nic"] = incluir_nic
with sc2:
    incluir_bra = st.toggle("Préstamo Brayan ($1.0M en 3 cuotas)", value=st.session_state["sim_bra"])
    st.session_state["sim_bra"] = incluir_bra
with sc3:
    liq_ene = st.number_input(
        "Posible liquidación / renovación en Enero ($)",
        min_value=0.0,
        max_value=15000000.0,
        value=0.0,
        step=100000.0,
    )

filas = []
for m in st.session_state.movs_tatis_2026:
    if m["categoria"] == "Nicolás" and m["id"] != 3 and not incluir_nic:
        continue
    if m["categoria"] == "Brayan" and not incluir_bra:
        continue
    filas.append(dict(m))

if liq_ene > 0:
    filas.append({
        "id": 999,
        "fecha": "2027-01-20",
        "mes": "Enero 2027",
        "concepto": "Liquidación / renovación de contrato (simulado)",
        "categoria": "Liquidación / Contrato",
        "entrada": float(liq_ene),
        "salida": 0.0,
        "hecho": False,
    })

df = pd.DataFrame(filas).sort_values(["fecha", "id"]).reset_index(drop=True)
df["neto"] = df["entrada"] - df["salida"]
df["acumulado"] = df["neto"].cumsum()

caja_hecha = sum(m["entrada"] - m["salida"] for m in st.session_state.movs_tatis_2026 if m["hecho"])
neto_nov = df[df["mes"] == "Noviembre 2026"]["neto"].sum()
neto_dic = df[df["mes"] == "Diciembre 2026"]["neto"].sum()
neto_ene = df[df["mes"] == "Enero 2027"]["neto"].sum()
saldo_final = df["acumulado"].iloc[-1] if len(df) else 0.0

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    st.markdown(f"<div class='kpi-card'><div>💰 Caja Hecha</div><div style='font-size:1.25rem;font-weight:900;color:#4A148C;'>{cop(caja_hecha)}</div></div>", unsafe_allow_html=True)
with k2:
    st.markdown(f"<div class='kpi-card'><div>Noviembre Neto</div><div style='font-size:1.25rem;font-weight:900;color:{'#2E7D32' if neto_nov >= 0 else '#C2185B'};'>{cop(neto_nov)}</div></div>", unsafe_allow_html=True)
with k3:
    st.markdown(f"<div class='kpi-card'><div>Diciembre Neto</div><div style='font-size:1.25rem;font-weight:900;color:{'#2E7D32' if neto_dic >= 0 else '#C2185B'};'>{cop(neto_dic)}</div></div>", unsafe_allow_html=True)
with k4:
    st.markdown(f"<div class='kpi-card'><div>Enero Neto</div><div style='font-size:1.25rem;font-weight:900;color:{'#2E7D32' if neto_ene >= 0 else '#C2185B'};'>{cop(neto_ene)}</div></div>", unsafe_allow_html=True)
with k5:
    st.markdown(f"<div class='kpi-card'><div>🏁 Saldo Final</div><div style='font-size:1.25rem;font-weight:900;color:#6A1B9A;'>{cop(saldo_final)}</div></div>", unsafe_allow_html=True)

st.markdown(
    f"""
    <div class='verdict-box'>
        <b>Lectura rápida para decidir antes de pedir los $2.500.000:</b><br>
        • Si activas el préstamo de Nicolás con cuotas semanales de $300.000 junto con Camilo ($1.2M en dic), Gerardo ($800k en dic), gas ($800k en dic), Karen ($400k), Sistecrédito e Internet, revisa el neto de <b>Diciembre ({cop(neto_dic)})</b> y <b>Enero ({cop(neto_ene)})</b>.<br>
        • Si en Enero entra liquidación o renovación de contrato, súmala arriba para ver si absorbe las últimas cuotas de Nicolás y Brayan (31 dic, 15 ene y 20 ene) con holgura.
    </div>
    """,
    unsafe_allow_html=True,
)

# Gráficos intuitivos con un clic
st.markdown("### 📊 Gráficos Mensuales y por Rubro")
g_left, g_right = st.columns(2)

resumen_mes = (
    df.groupby("mes", sort=False)[["entrada", "salida"]]
    .sum()
    .rename(columns={"entrada": "Entradas ($)", "salida": "Salidas ($)"})
)
with g_left:
    st.markdown("**Entradas vs. Salidas por Mes**")
    st.bar_chart(resumen_mes, height=300)

with g_right:
    st.markdown("**Salidas Acumuladas por Rubro / Acreedor**")
    por_cat = (
        df[df["salida"] > 0]
        .groupby("categoria")["salida"]
        .sum()
        .sort_values(ascending=False)
        .rename("Salidas ($)")
    )
    st.bar_chart(por_cat, height=300)

st.markdown("**Evolución del Saldo Acumulado por Fecha**")
curva = df.groupby("fecha")["neto"].sum().cumsum().rename("Saldo Acumulado ($)")
st.line_chart(curva, height=270)

# Detalle de Enero 2027
st.markdown("### 📅 Movimiento Detallado de Enero 2027")
df_ene = df[df["mes"] == "Enero 2027"][["fecha", "concepto", "categoria", "entrada", "salida", "neto"]]
st.dataframe(
    df_ene.style.format({"entrada": cop, "salida": cop, "neto": cop}),
    use_container_width=True,
    hide_index=True,
)

# Checklist editable
st.markdown("### ✅ Tabla Maestra Editable (Marca lo ya pagado o cobrado)")
mes_filtro = st.radio("Filtrar mes:", ["Todos", "Noviembre 2026", "Diciembre 2026", "Enero 2027"], horizontal=True)

vista = st.session_state.movs_tatis_2026 if mes_filtro == "Todos" else [m for m in st.session_state.movs_tatis_2026 if m["mes"] == mes_filtro]

hcols = st.columns([1.2, 3.4, 1.4, 1.4, 0.9])
for col, h in zip(hcols, ["Fecha", "Concepto", "Entrada", "Salida", "Hecho"]):
    col.markdown(f"<div class='col-hdr'>{h}</div>", unsafe_allow_html=True)

for item in vista:
    idx = next(i for i, m in enumerate(st.session_state.movs_tatis_2026) if m["id"] == item["id"])
    rcols = st.columns([1.2, 3.4, 1.4, 1.4, 0.9])
    rcols[0].write(item["fecha"])
    rcols[1].write(f"**{item['concepto']}** — *{item['categoria']}*")

    ne = rcols[2].number_input("Ent", value=float(item["entrada"]), step=10000.0, label_visibility="collapsed", key=f"ne_{item['id']}")
    if ne != item["entrada"]:
        st.session_state.movs_tatis_2026[idx]["entrada"] = ne
        st.rerun()

    ns = rcols[3].number_input("Sal", value=float(item["salida"]), step=10000.0, label_visibility="collapsed", key=f"ns_{item['id']}")
    if ns != item["salida"]:
        st.session_state.movs_tatis_2026[idx]["salida"] = ns
        st.rerun()

    nc = rcols[4].checkbox("Hecho", value=item["hecho"], key=f"nc_{item['id']}")
    if nc != item["hecho"]:
        st.session_state.movs_tatis_2026[idx]["hecho"] = nc
        st.rerun()

st.download_button(
    "⬇️ Descargar CSV para Excel",
    data=df.to_csv(index=False).encode("utf-8-sig"),
    file_name="finanzas_tatis_nov_dic_ene.csv",
    mime="text/csv",
)
