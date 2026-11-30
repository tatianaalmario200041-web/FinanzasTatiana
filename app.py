import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Tabla Maestra Finanzas Tatis Pro",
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

    .main {
        background: linear-gradient(135deg, #FCE4EC 0%, #F3E5F5 50%, #E1BEE7 100%);
    }

    .header-container {
        text-align: center;
        background: linear-gradient(135deg, #7B1FA2 0%, #9C27B0 55%, #C2185B 100%);
        padding: 18px;
        border-radius: 16px;
        border: 2px solid #F8BBD0;
        box-shadow: 0 6px 20px rgba(123, 31, 162, 0.30);
        margin-bottom: 16px;
    }

    .header-title {
        font-weight: 900;
        font-size: 1.9rem;
        color: #FFFFFF;
        margin: 0;
    }

    .card-resumen {
        background-color: rgba(255, 255, 255, 0.96);
        padding: 14px;
        border-radius: 14px;
        border: 2px solid #BA68C8;
        text-align: center;
        box-shadow: 0 4px 12px rgba(123, 31, 162, 0.16);
    }

    .tabla-header {
        font-weight: 800;
        color: #4A148C;
        font-size: 14px;
        text-transform: uppercase;
        padding-bottom: 6px;
        border-bottom: 2px solid #BA68C8;
        margin-bottom: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def formato_cop(valor: float) -> str:
    if valor < 0:
        return f"- $ {abs(valor):,.0f}".replace(",", ".")
    return f"$ {valor:,.0f}".replace(",", ".")


st.markdown(
    """
    <div class="header-container">
        <h1 class="header-title">🌸 Finanzas Tatis — Control Mensual y Gráficos 🌸</h1>
        <p style="color: #FCE4EC; margin: 4px 0 0 0; font-weight: 600; font-size: 0.95rem;">
            Visualización mensual, días de pago, compromisos y saldo real
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "movimientos_v2" not in st.session_state:
    st.session_state.movimientos_v2 = [
        # --- CIERRE NOVIEMBRE 2026 ---
        {"id": 1, "fecha": "2026-11-30", "mes": "2026-11 Noviembre", "bloque": "Nov 30 (Cierre)", "concepto": "Saldo disponible actual en cuenta", "categoria": "Caja / Ingresos", "entrada": 300000.0, "salida": 0.0, "hecho": True},
        {"id": 2, "fecha": "2026-11-30", "mes": "2026-11 Noviembre", "bloque": "Nov 30 (Cierre)", "concepto": "Factura del gas Vanti (pendiente cierre)", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 810000.0, "hecho": False},
        {"id": 3, "fecha": "2026-11-30", "mes": "2026-11 Noviembre", "bloque": "Nov 30 (Cierre)", "concepto": "Saldo pendiente Nicolás (cierre nov)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 4, "fecha": "2026-11-30", "mes": "2026-11 Noviembre", "bloque": "Nov 30 (Cierre)", "concepto": "Tarjeta de Crédito Bancolombia", "categoria": "TC Bancolombia", "entrada": 0.0, "salida": 360000.0, "hecho": False},
        {"id": 5, "fecha": "2026-11-30", "mes": "2026-11 Noviembre", "bloque": "Nov 30 (Cierre)", "concepto": "Préstamo Brayan (apoyo viaje / pagos)", "categoria": "Brayan", "entrada": 1000000.0, "salida": 0.0, "hecho": False},
        {"id": 6, "fecha": "2026-11-30", "mes": "2026-11 Noviembre", "bloque": "Nov 30 (Cierre)", "concepto": "Préstamo Nicolás (capital solicitado)", "categoria": "Nicolás", "entrada": 1500000.0, "salida": 0.0, "hecho": False},

        # --- DICIEMBRE 2026 (INCLUYE VIAJE SAN ANDRÉS 3-6 DIC) ---
        {"id": 7, "fecha": "2026-12-03", "mes": "2026-12 Diciembre", "bloque": "Dic 1-14 (Viaje / Semanal)", "concepto": "Presupuesto viaje San Andrés + taxi regreso ($150k)", "categoria": "Viaje San Andrés", "entrada": 0.0, "salida": 1330000.0, "hecho": False},
        {"id": 8, "fecha": "2026-12-07", "mes": "2026-12 Diciembre", "bloque": "Dic 1-14 (Viaje / Semanal)", "concepto": "Cuota semanal Nicolás (Sem 1)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 9, "fecha": "2026-12-14", "mes": "2026-12 Diciembre", "bloque": "Dic 1-14 (Viaje / Semanal)", "concepto": "Cuota semanal Nicolás (Sem 2)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 10, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Salario quincenal", "categoria": "Caja / Ingresos", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 11, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Prima navideña", "categoria": "Caja / Ingresos", "entrada": 1351600.0, "salida": 0.0, "hecho": False},
        {"id": 12, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Cuota Camilo (15 dic + abono prima)", "categoria": "Camilo", "entrada": 0.0, "salida": 800000.0, "hecho": False},
        {"id": 13, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Cuota Gerardo (50% acordado)", "categoria": "Gerardo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 14, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Cuota Karen", "categoria": "Karen", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 15, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Apartado quincenal Gas Vanti", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 16, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Cuota Sistecrédito", "categoria": "Sistecrédito", "entrada": 0.0, "salida": 276900.0, "hecho": False},
        {"id": 17, "fecha": "2026-12-15", "mes": "2026-12 Diciembre", "bloque": "Dic 15 (Quincena + Prima)", "concepto": "Factura Internet", "categoria": "Internet", "entrada": 0.0, "salida": 59000.0, "hecho": False},
        {"id": 18, "fecha": "2026-12-21", "mes": "2026-12 Diciembre", "bloque": "Dic 16-31 (Cierre Año)", "concepto": "Cuota semanal Nicolás (Sem 3)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 19, "fecha": "2026-12-28", "mes": "2026-12 Diciembre", "bloque": "Dic 16-31 (Cierre Año)", "concepto": "Cuota semanal Nicolás (Sem 4)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 20, "fecha": "2026-12-30", "mes": "2026-12 Diciembre", "bloque": "Dic 16-31 (Cierre Año)", "concepto": "Cuota Gerardo (50% acordado)", "categoria": "Gerardo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 21, "fecha": "2026-12-31", "mes": "2026-12 Diciembre", "bloque": "Dic 16-31 (Cierre Año)", "concepto": "Salario fin de mes", "categoria": "Caja / Ingresos", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 22, "fecha": "2026-12-31", "mes": "2026-12 Diciembre", "bloque": "Dic 16-31 (Cierre Año)", "concepto": "Cuota Camilo (quincenal)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 23, "fecha": "2026-12-31", "mes": "2026-12 Diciembre", "bloque": "Dic 16-31 (Cierre Año)", "concepto": "Apartado quincenal Gas Vanti", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 24, "fecha": "2026-12-31", "mes": "2026-12 Diciembre", "bloque": "Dic 16-31 (Cierre Año)", "concepto": "Brayan (Cuota 1 de 3)", "categoria": "Brayan", "entrada": 0.0, "salida": 333333.0, "hecho": False},

        # --- ENERO 2027 ---
        {"id": 25, "fecha": "2027-01-04", "mes": "2027-01 Enero", "bloque": "Ene 1-15 (1.ª Quincena)", "concepto": "Cuota semanal Nicolás (Sem 5)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 26, "fecha": "2027-01-11", "mes": "2027-01 Enero", "bloque": "Ene 1-15 (1.ª Quincena)", "concepto": "Cuota semanal Nicolás (Sem 6 - Cierre)", "categoria": "Nicolás", "entrada": 0.0, "salida": 300000.0, "hecho": False},
        {"id": 27, "fecha": "2027-01-15", "mes": "2027-01 Enero", "bloque": "Ene 1-15 (1.ª Quincena)", "concepto": "Salario 1.ª quincena enero", "categoria": "Caja / Ingresos", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 28, "fecha": "2027-01-15", "mes": "2027-01 Enero", "bloque": "Ene 1-15 (1.ª Quincena)", "concepto": "Cuota Camilo (15 ene)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 29, "fecha": "2027-01-15", "mes": "2027-01 Enero", "bloque": "Ene 1-15 (1.ª Quincena)", "concepto": "Brayan (Cuota 2 de 3)", "categoria": "Brayan", "entrada": 0.0, "salida": 333333.0, "hecho": False},
        {"id": 30, "fecha": "2027-01-15", "mes": "2027-01 Enero", "bloque": "Ene 1-15 (1.ª Quincena)", "concepto": "Cuota Sistecrédito", "categoria": "Sistecrédito", "entrada": 0.0, "salida": 276900.0, "hecho": False},
        {"id": 31, "fecha": "2027-01-15", "mes": "2027-01 Enero", "bloque": "Ene 1-15 (1.ª Quincena)", "concepto": "Factura Internet", "categoria": "Internet", "entrada": 0.0, "salida": 59000.0, "hecho": False},
        {"id": 32, "fecha": "2027-01-20", "mes": "2027-01 Enero", "bloque": "Ene 16-31 (2.ª Quincena)", "concepto": "Brayan (Cuota 3 de 3 - Final)", "categoria": "Brayan", "entrada": 0.0, "salida": 333334.0, "hecho": False},
        {"id": 33, "fecha": "2027-01-31", "mes": "2027-01 Enero", "bloque": "Ene 16-31 (2.ª Quincena)", "concepto": "Salario 2.ª quincena enero", "categoria": "Caja / Ingresos", "entrada": 1100000.0, "salida": 0.0, "hecho": False},
        {"id": 34, "fecha": "2027-01-31", "mes": "2027-01 Enero", "bloque": "Ene 16-31 (2.ª Quincena)", "concepto": "Cuota Camilo (31 ene)", "categoria": "Camilo", "entrada": 0.0, "salida": 400000.0, "hecho": False},
        {"id": 35, "fecha": "2027-01-31", "mes": "2027-01 Enero", "bloque": "Ene 16-31 (2.ª Quincena)", "concepto": "Recibo / apartado Gas Vanti", "categoria": "Gas / Vanti", "entrada": 0.0, "salida": 600000.0, "hecho": False},
    ]

df_mov = pd.DataFrame(st.session_state.movimientos_v2)

# KPIs superiores
total_entradas_plan = df_mov["entrada"].sum()
total_salidas_plan = df_mov["salida"].sum()
balance_proyectado = total_entradas_plan - total_salidas_plan

saldo_ejecutado = 0.0
for m in st.session_state.movimientos_v2:
    if m["hecho"]:
        saldo_ejecutado += m["entrada"] - m["salida"]

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"<div class='card-resumen'><div>💰 Caja Ejecutada (Hecho)</div><div style='font-size:1.4rem;font-weight:900;color:#4A148C;'>{formato_cop(saldo_ejecutado)}</div></div>", unsafe_allow_html=True)
with c2:
    st.markdown(f"<div class='card-resumen'><div>📥 Entradas Proyectadas</div><div style='font-size:1.4rem;font-weight:900;color:#2E7D32;'>{formato_cop(total_entradas_plan)}</div></div>", unsafe_allow_html=True)
with c3:
    st.markdown(f"<div class='card-resumen'><div>📤 Salidas Proyectadas</div><div style='font-size:1.4rem;font-weight:900;color:#C2185B;'>{formato_cop(total_salidas_plan)}</div></div>", unsafe_allow_html=True)
with c4:
    st.markdown(f"<div class='card-resumen'><div>📊 Neto Proyectado</div><div style='font-size:1.4rem;font-weight:900;color:#6A1B9A;'>{formato_cop(balance_proyectado)}</div></div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📈 Gráficos Mensuales", "📋 Tabla Interactiva", "➕ Agregar Movimiento"])

with tab1:
    resumen_mes = df_mov.groupby("mes", as_index=False)[["entrada", "salida"]].sum()
    resumen_mes["neto"] = resumen_mes["entrada"] - resumen_mes["salida"]

    col_g1, col_g2 = st.columns(2)
    with col_g1:
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(name="Entradas", x=resumen_mes["mes"], y=resumen_mes["entrada"], marker_color="#8E24AA"))
        fig_bar.add_trace(go.Bar(name="Salidas", x=resumen_mes["mes"], y=resumen_mes["salida"], marker_color="#EC407A"))
        fig_bar.update_layout(
            title="Entradas vs. Salidas por Mes",
            barmode="group",
            plot_bgcolor="rgba(255,255,255,0.85)",
            paper_bgcolor="rgba(255,255,255,0.0)",
            height=380,
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_g2:
        salidas_cat = df_mov[df_mov["salida"] > 0].groupby("categoria", as_index=False)["salida"].sum()
        fig_pie = px.pie(
            salidas_cat,
            values="salida",
            names="categoria",
            hole=0.45,
            title="Distribución de Salidas por Rubro / Persona",
            color_discrete_sequence=px.colors.sequential.RdPu_r,
        )
        fig_pie.update_layout(paper_bgcolor="rgba(255,255,255,0.0)", height=380)
        st.plotly_chart(fig_pie, use_container_width=True)

    df_ord = df_mov.sort_values("fecha").copy()
    df_ord["flujo_neto"] = df_ord["entrada"] - df_ord["salida"]
    df_ord["saldo_acumulado"] = df_ord["flujo_neto"].cumsum()
    fig_line = px.line(
        df_ord,
        x="fecha",
        y="saldo_acumulado",
        markers=True,
        hover_data=["concepto", "entrada", "salida"],
        title="Evolución del Saldo Acumulado en el Tiempo",
    )
    fig_line.update_traces(line_color="#6A1B9A", line_width=3)
    fig_line.update_layout(plot_bgcolor="rgba(255,255,255,0.85)", paper_bgcolor="rgba(255,255,255,0.0)", height=350)
    st.plotly_chart(fig_line, use_container_width=True)

    st.dataframe(
        resumen_mes.style.format({"entrada": formato_cop, "salida": formato_cop, "neto": formato_cop}),
        use_container_width=True,
    )

with tab2:
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        mes_sel = st.selectbox("Filtrar por mes", ["Todos"] + sorted(df_mov["mes"].unique().tolist()))
    with col_f2:
        bloque_sel = st.selectbox("Filtrar por bloque / fecha", ["Todos"] + df_mov["bloque"].unique().tolist())

    vista = st.session_state.movimientos_v2
    if mes_sel != "Todos":
        vista = [m for m in vista if m["mes"] == mes_sel]
    if bloque_sel != "Todos":
        vista = [m for m in vista if m["bloque"] == bloque_sel]

    h_cols = st.columns([1.2, 3.3, 1.4, 1.4, 0.9])
    headers = ["Fecha", "Concepto", "Entrada", "Salida", "Hecho"]
    for col, h in zip(h_cols, headers):
        col.markdown(f"<div class='tabla-header'>{h}</div>", unsafe_allow_html=True)

    for item in vista:
        real_idx = next(i for i, m in enumerate(st.session_state.movimientos_v2) if m["id"] == item["id"])
        cols = st.columns([1.2, 3.3, 1.4, 1.4, 0.9])
        cols[0].write(item["fecha"])
        cols[1].write(f"**{item['concepto']}** ({item['categoria']})")

        n_ent = cols[2].number_input("Ent", value=float(item["entrada"]), step=10000.0, label_visibility="collapsed", key=f"v2_ent_{item['id']}")
        if n_ent != item["entrada"]:
            st.session_state.movimientos_v2[real_idx]["entrada"] = n_ent
            st.rerun()

        n_sal = cols[3].number_input("Sal", value=float(item["salida"]), step=10000.0, label_visibility="collapsed", key=f"v2_sal_{item['id']}")
        if n_sal != item["salida"]:
            st.session_state.movimientos_v2[real_idx]["salida"] = n_sal
            st.rerun()

        n_chk = cols[4].checkbox("Hecho", value=item["hecho"], key=f"v2_chk_{item['id']}")
        if n_chk != item["hecho"]:
            st.session_state.movimientos_v2[real_idx]["hecho"] = n_chk
            st.rerun()

    csv_data = pd.DataFrame(st.session_state.movimientos_v2).to_csv(index=False).encode("utf-8-sig")
    st.download_button("⬇️ Descargar CSV para abrir en Excel", data=csv_data, file_name="finanzas_tatis_2026_2027.csv", mime="text/csv")

with tab3:
    with st.form("form_nuevo_mov"):
        st.markdown("### Registrar nuevo ingreso o pago")
        f_fecha = st.text_input("Fecha (AAAA-MM-DD)", value="2026-12-05")
        f_mes = st.selectbox("Mes", ["2026-11 Noviembre", "2026-12 Diciembre", "2027-01 Enero", "2027-02 Febrero"])
        f_bloque = st.text_input("Bloque / Quincena", value="Dic 1-14 (Viaje / Semanal)")
        f_concepto = st.text_input("Concepto", placeholder="Ej. Torta cumpleaños mamá / Abono extra Camilo")
        f_cat = st.selectbox("Categoría", ["Camilo", "Nicolás", "Brayan", "Gerardo", "Karen", "Gas / Vanti", "TC Bancolombia", "Viaje San Andrés", "Sistecrédito", "Internet", "Caja / Ingresos", "Otros"])
        c_a, c_b = st.columns(2)
        f_ent = c_a.number_input("Entrada ($)", min_value=0.0, step=10000.0, value=0.0)
        f_sal = c_b.number_input("Salida ($)", min_value=0.0, step=10000.0, value=0.0)
        enviado = st.form_submit_button("Guardar movimiento")
        if enviado and f_concepto.strip():
            nuevo_id = max(m["id"] for m in st.session_state.movimientos_v2) + 1
            st.session_state.movimientos_v2.append({
                "id": nuevo_id,
                "fecha": f_fecha,
                "mes": f_mes,
                "bloque": f_bloque,
                "concepto": f_concepto.strip(),
                "categoria": f_cat,
                "entrada": float(f_ent),
                "salida": float(f_sal),
                "hecho": False,
            })
            st.success("Movimiento agregado. Ve a la pestaña 'Tabla Interactiva' o 'Gráficos Mensuales'.")
            st.rerun()
