import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(page_title="Hotel Analytics Dashboard", layout="wide")

st.title("🏨 Dashboard de Reservas de Hotel")

@st.cache_data
def load_data():
    df = pd.read_csv('data/hotel_bookings_cleaned.csv')
    df['arrival_date'] = pd.to_datetime(df['arrival_date'])
    return df

df = load_data()

# --- 2. BARRA LATERAL (Filtros Actualizados) ---
st.sidebar.header("Filtros de búsqueda")

# Filtro 1: Tipo de Hotel
hotel_type = st.sidebar.multiselect(
    "Selecciona el tipo de Hotel:",
    options=df["hotel"].unique(),
    default=df["hotel"].unique()
)

# Filtro 2: Segmento de Mercado (NUEVO)
market_seg = st.sidebar.multiselect(
    "Selecciona Segmento de Mercado:",
    options=df["market_segment"].unique(),
    default=df["market_segment"].unique()
)

# --- APLICAR FILTROS ---
df_selection = df[
    (df["hotel"].isin(hotel_type)) & 
    (df["market_segment"].isin(market_seg))
]

# --- VALIDACIÓN DE SELECCIÓN (Control de Error) ---
if df_selection.empty:
    st.warning("⚠️ Por favor, selecciona al menos un filtro en la barra lateral para visualizar los datos.")
else:
    # 3. Métricas principales (Solo se muestran si hay datos)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Reservas", f"{len(df_selection):,}")
    with col2:
        cancelaciones = df_selection['is_canceled'].sum()
        st.metric("Cancelaciones", f"{cancelaciones:,}")
    with col3:
        # Usamos round para evitar decimales infinitos
        st.metric("Promedio Lead Time", f"{int(df_selection['lead_time'].mean())} días")

    # 4. Gráficos interactivos
    st.divider()
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Reservas por Mes")
        # Ordenamos los meses para que no salgan al azar
        meses_ordenados = ["January", "February", "March", "April", "May", "June", 
                           "July", "August", "September", "October", "November", "December"]
        
        df_monthly = df_selection.groupby('arrival_date_month')['hotel'].count().reindex(meses_ordenados).reset_index()
        
        fig_reserves = px.bar(df_monthly, x='arrival_date_month', y='hotel', 
                              labels={'hotel': 'Cantidad', 'arrival_date_month': 'Mes'},
                              color_discrete_sequence=["#0083B8"])
        st.plotly_chart(fig_reserves, use_container_width=True)

    with c2:
        st.subheader("Distribución por Segmento de Mercado")
        fig_pie = px.pie(df_selection, names='market_segment', hole=0.4,
                         color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig_pie, use_container_width=True)

    # 5. Tabla adicional para mayor interactividad
    with st.expander("🔍 Ver detalles de la selección"):
        st.write(df_selection[['hotel', 'arrival_date', 'lead_time', 'adr']].head(100))