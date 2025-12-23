import streamlit as st
import pandas as pd
import plotly.express as px

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="Agri-Tech Analytics Dashboard", layout="wide")

# --- 2. DATA LOADING ---
@st.cache_data
def load_data(file):
    df = pd.read_csv(file)
    df.columns = df.columns.str.strip().str.lower()
    if 'arrival_date' in df.columns:
        df['arrival_date'] = pd.to_datetime(df['arrival_date'], dayfirst=True, errors='coerce')
    return df

# --- 3. INTELLIGENT INSIGHTS ENGINE (The New Feature) ---
def generate_insights(df):
    """Generates natural language insights based on the filtered data."""
    insights = []
    
    if df.empty:
        return ["No data available to generate insights."]

    # Insight 1: Highest Priced Commodity
    max_price_row = df.loc[df['max_price'].idxmax()]
    insights.append(f"💰 **Highest Price Alert:** The most expensive item currently is **{max_price_row['commodity']}**, selling for **₹{max_price_row['max_price']:,.0f}** in the **{max_price_row['market']}** market ({max_price_row['state']}).")

    # Insight 2: Lowest Priced Commodity
    min_price_row = df.loc[df['min_price'].idxmin()]
    insights.append(f"📉 **Budget Option:** The most affordable item is **{min_price_row['commodity']}**, priced at **₹{min_price_row['min_price']:,.0f}** in **{min_price_row['market']}**.")

    # Insight 3: Most Active State (if multiple states exist)
    if df['state'].nunique() > 1:
        top_state = df['state'].value_counts().idxmax()
        count = df['state'].value_counts().max()
        insights.append(f"📍 **Market Dominance:** **{top_state}** is the most active region with **{count}** market entries reported.")

    # Insight 4: Average Market Volatility (Spread between Min and Max)
    df['spread'] = df['max_price'] - df['min_price']
    avg_spread = df['spread'].mean()
    insights.append(f"📊 **Market Stability:** The average price fluctuation (difference between min and max price) across these markets is **₹{avg_spread:,.0f}**. {'High volatility detected.' if avg_spread > 2000 else 'Markets appear relatively stable.'}")

    return insights

# --- 4. SIDEBAR & FILTERS ---
st.sidebar.header("🔍 Filter Options")
st.title("🌾 AI-Powered Precision Agriculture Dashboard")
st.markdown("Analyze crop trends, pricing variations, and market stability across India.")

uploaded_file = st.sidebar.file_uploader("Upload Market Data (CSV)", type="csv")

if uploaded_file is not None:
    raw_df = load_data(uploaded_file)
    
    # Filters
    states = ['All'] + sorted(raw_df['state'].unique().tolist())
    selected_state = st.sidebar.selectbox("Select State", states)
    
    commodities = ['All'] + sorted(raw_df['commodity'].unique().tolist())
    selected_commodity = st.sidebar.selectbox("Select Commodity", commodities)
    
    # Filter Logic
    filtered_df = raw_df.copy()
    if selected_state != 'All':
        filtered_df = filtered_df[filtered_df['state'] == selected_state]
    if selected_commodity != 'All':
        filtered_df = filtered_df[filtered_df['commodity'] == selected_commodity]

    # --- 5. DISPLAY SMART INSIGHTS (NEW SECTION) ---
    st.subheader("💡 AI Market Analysis")
    
    # Get the insights text
    insight_list = generate_insights(filtered_df)
    
    # Display them in a nice box
    with st.container():
        for i in insight_list:
            st.success(i)  # Uses a green/success box style for readability

    st.divider()

    # --- 6. KPI METRICS ---
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", len(filtered_df))
    with col2:
        st.metric("Avg Modal Price", f"₹ {filtered_df['modal_price'].mean():,.0f}")
    with col3:
        st.metric("Highest Price", f"₹ {filtered_df['max_price'].max():,.0f}")
    with col4:
        st.metric("Markets Covered", filtered_df['market'].nunique())
    
    st.divider()

    # --- 7. CHARTS ---
    tab1, tab2, tab3 = st.tabs(["📊 Price Distribution", "📈 Trends", "🌍 Geography"])
    
    with tab1:
        # Improved Histogram
        fig_hist = px.histogram(filtered_df, x="modal_price", nbins=30, 
                                title="Price Distribution Curve", 
                                color_discrete_sequence=['#2E8B57'],
                                labels={'modal_price': 'Price (INR)'})
        st.plotly_chart(fig_hist, use_container_width=True)

    with tab2:
        if 'arrival_date' in filtered_df.columns and not filtered_df['arrival_date'].isnull().all():
            daily_avg = filtered_df.groupby('arrival_date')['modal_price'].mean().reset_index()
            fig_line = px.line(daily_avg, x='arrival_date', y='modal_price', 
                               title="Average Price Trends Over Time", markers=True,
                               line_shape='spline') # Spline makes the line curvy/smooth
            st.plotly_chart(fig_line, use_container_width=True)
        else:
            st.warning("No date data available for trends.")

    with tab3:
        # Treemap for State > Market Hierarchy (Very Professional Look)
        st.subheader("Market Hierarchy")
        if not filtered_df.empty:
            fig_tree = px.treemap(filtered_df, path=['state', 'market', 'commodity'], 
                                  values='modal_price',
                                  title="Market Value Hierarchy (Click to Zoom)",
                                  color='modal_price', color_continuous_scale='RdBu')
            st.plotly_chart(fig_tree, use_container_width=True)
        else:
            st.info("No data to display hierarchy.")

    # --- 8. DATA TABLE ---
    with st.expander("📋 View Raw Data"):
        st.dataframe(filtered_df)

else:
    st.info("👈 Upload your `market_data.csv` to see the AI Insights!")