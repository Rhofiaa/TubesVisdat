import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Climate Co-Benefits Dashboard",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM STYLING
# ============================================================================
st.markdown("""
    <style>
    * {
        margin: 0;
        padding: 0;
    }
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        color: #2c3e50;
    }
    
    h1 {
        color: #1a5f3f;
        font-size: 2.5em;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    
    h2 {
        color: #2a7f5f;
        font-size: 1.8em;
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        border-left: 4px solid #27ae60;
        padding-left: 1rem;
    }
    
    h3 {
        color: #34495e;
        font-size: 1.3em;
        font-weight: 600;
        margin-top: 1rem;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(135deg, #1a5f3f 0%, #2a7f5f 100%);
        color: white;
    }
    
    [data-testid="stSidebar"] label {
        color: white;
        font-weight: 600;
    }
    
    button {
        background-color: #27ae60 !important;
        color: white !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }
    
    button:hover {
        background-color: #1e8449 !important;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# LOAD DATA
# ============================================================================
@st.cache_data
def load_data():
    df = pd.read_excel('Level_1.xlsx')
    return df

df = load_data()

# Define co-benefits with descriptions and colors
co_benefits = {
    'air_quality': {'name': '🌬️ Air Quality', 'color': '#3498db'},
    'congestion': {'name': '🚗 Congestion', 'color': '#e74c3c'},
    'dampness': {'name': '💧 Dampness', 'color': '#3498db'},
    'diet_change': {'name': '🥗 Diet Change', 'color': '#2ecc71'},
    'excess_cold': {'name': '❄️ Excess Cold', 'color': '#3498db'},
    'excess_heat': {'name': '🔥 Excess Heat', 'color': '#e74c3c'},
    'hassle_costs': {'name': '💰 Hassle/Costs', 'color': '#f39c12'},
    'noise': {'name': '🔊 Noise', 'color': '#9b59b6'},
    'physical_activity': {'name': '🏃 Physical Activity', 'color': '#e74c3c'},
    'road_repairs': {'name': '🛣️ Road Repairs', 'color': '#34495e'},
    'road_safety': {'name': '🚨 Road Safety', 'color': '#e74c3c'},
}

# ============================================================================
# HEADER
# ============================================================================
col1, col2 = st.columns([0.8, 0.2])
with col1:
    st.markdown("# 🌱 Climate Action Co-Benefits Atlas")
    st.markdown("### Interactive exploration of the positive co-benefits of climate action across UK regions")

st.markdown("---")

# ============================================================================
# SIDEBAR - FILTERS
# ============================================================================
st.sidebar.markdown("## 🎯 Filters & Controls")
st.sidebar.markdown("---")

# Select metric to analyze
selected_metric = st.sidebar.selectbox(
    "Choose a Co-Benefit to Analyze:",
    options=list(co_benefits.keys()),
    format_func=lambda x: co_benefits[x]['name'],
    index=0
)

st.sidebar.markdown("---")
n_regions = st.sidebar.slider("Number of regions to display:", min_value=5, max_value=20, value=10)

# Overall statistics
st.sidebar.markdown("---")
st.sidebar.markdown("## 📊 Overall Statistics")
st.sidebar.metric("Total Regions", f"{df.shape[0]:,}")
st.sidebar.metric("Data Points", f"{df.shape[0] * len(co_benefits):,}")
st.sidebar.metric("Missing Values", f"{df.isnull().sum().sum()}")

# ============================================================================
# MAIN CONTENT - TABS
# ============================================================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Overview",
    "🗺️ Geographic Heat Map",
    "📈 Co-Benefit Analysis",
    "🔄 Comparative",
    "📋 Data"
])

# ============================================================================
# TAB 1: OVERVIEW
# ============================================================================
with tab1:
    st.header("📊 Dashboard Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    metric_data = df[selected_metric].dropna()
    
    with col1:
        st.metric("Mean Value", f"{metric_data.mean():.2f}")
    with col2:
        st.metric("Median Value", f"{metric_data.median():.2f}")
    with col3:
        st.metric("Max Value", f"{metric_data.max():.2f}")
    with col4:
        st.metric("Min Value", f"{metric_data.min():.2f}")
    
    st.markdown("---")
    
    # All co-benefits comparison
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Mean Value Across All Co-Benefits")
        means = [df[b].mean() for b in co_benefits.keys()]
        names = [co_benefits[b]['name'] for b in co_benefits.keys()]
        colors = [co_benefits[b]['color'] for b in co_benefits.keys()]
        
        fig_bars = go.Figure(data=[
            go.Bar(y=names, x=means, orientation='h', marker=dict(color=colors), text=np.round(means, 2), textposition='outside')
        ])
        fig_bars.update_layout(
            title="Mean Value of Each Co-Benefit",
            xaxis_title="Mean Value",
            showlegend=False,
            height=400,
            template="plotly_white",
            yaxis={'categoryorder': 'total ascending'}
        )
        st.plotly_chart(fig_bars, use_container_width=True)
    
    with col2:
        st.subheader("Distribution Summary")
        stats_data = []
        for benefit in co_benefits.keys():
            data = df[benefit].dropna()
            stats_data.append({
                'Co-Benefit': co_benefits[benefit]['name'],
                'Mean': f"{data.mean():.3f}",
                'Std': f"{data.std():.3f}",
                'Count': len(data)
            })
        stats_df = pd.DataFrame(stats_data)
        st.dataframe(stats_df, use_container_width=True, hide_index=True)

# ============================================================================
# TAB 2: GEOGRAPHIC HEAT MAP
# ============================================================================
with tab2:
    st.header("🗺️ Geographic Heat Map")
    
    col1, col2 = st.columns([0.7, 0.3])
    
    with col1:
        # Create simulated geographic coordinates based on region patterns
        np.random.seed(42)
        
        # Create a spatial visualization
        map_data = df[['small_area', selected_metric]].dropna().copy()
        
        # Create synthetic lat/lon based on region ID hash for consistent positioning
        map_data['lat'] = map_data['small_area'].apply(lambda x: 50 + (hash(x) % 1000) / 5000)
        map_data['lon'] = map_data['small_area'].apply(lambda x: -3 + ((hash(x) // 1000) % 1000) / 5000)
        
        # Create scatter map
        fig_map = go.Figure(data=go.Scattergeo(
            lon=map_data['lon'],
            lat=map_data['lat'],
            mode='markers',
            marker=dict(
                size=6,
                color=map_data[selected_metric],
                colorscale='RdYlGn',
                showscale=True,
                colorbar=dict(title="Co-Benefit<br>Value"),
                line=dict(width=0.5, color='white'),
                opacity=0.7
            ),
            text=[f"Region: {r}<br>Value: {v:.3f}" for r, v in zip(map_data['small_area'], map_data[selected_metric])],
            hovertemplate='%{text}<extra></extra>'
        ))
        
        fig_map.update_layout(
            title=f"Geographic Distribution: {co_benefits[selected_metric]['name']}",
            geo=dict(
                projection_type='mercator',
                center=dict(lat=53, lon=-2),
                lataxis_range=[50, 56],
                lonaxis_range=[-6, 2],
                showland=True,
                landcolor='rgb(243, 243, 243)',
                coastlinecolor='rgb(200, 200, 200)',
                showocean=True,
                oceancolor='rgb(204, 229, 255)',
            ),
            height=500
        )
        
        st.plotly_chart(fig_map, use_container_width=True)
    
    with col2:
        st.subheader("Geographic Stats")
        st.info(f"""
        **Co-Benefit:** {co_benefits[selected_metric]['name']}
        
        **Regions Mapped:** {len(map_data):,}
        
        **Mean Value:** {map_data[selected_metric].mean():.3f}
        
        **Std Dev:** {map_data[selected_metric].std():.3f}
        
        **Range:** {map_data[selected_metric].min():.3f} to {map_data[selected_metric].max():.3f}
        """)
        
        # Top regions
        st.markdown("**Top 5 Regions:**")
        top5 = map_data.nlargest(5, selected_metric)[['small_area', selected_metric]]
        for idx, (area, val) in enumerate(zip(top5['small_area'], top5[selected_metric]), 1):
            st.write(f"{idx}. {area}: {val:.3f}")

# ============================================================================
# TAB 3: CO-BENEFIT ANALYSIS
# ============================================================================
with tab3:
    st.header(f"📈 {co_benefits[selected_metric]['name']} Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Distribution")
        data_clean = df[selected_metric].dropna()
        
        fig_hist = px.histogram(
            x=data_clean,
            nbins=50,
            title=f"Distribution of {co_benefits[selected_metric]['name']}",
            labels={"x": "Co-Benefit Value"},
            color_discrete_sequence=[co_benefits[selected_metric]['color']]
        )
        fig_hist.update_layout(template="plotly_white", height=400, showlegend=False)
        st.plotly_chart(fig_hist, use_container_width=True)
    
    with col2:
        st.subheader("Box Plot")
        fig_box = go.Figure(data=[go.Box(
            y=data_clean,
            name=co_benefits[selected_metric]['name'],
            marker=dict(color=co_benefits[selected_metric]['color']),
            boxmean='sd'
        )])
        fig_box.update_layout(
            title="Statistical Distribution",
            template="plotly_white",
            height=400,
            showlegend=False
        )
        st.plotly_chart(fig_box, use_container_width=True)
    
    st.markdown("---")
    
    # Top and Bottom regions
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(f"🏆 Top {n_regions} Regions")
        top_regions = df.nlargest(n_regions, selected_metric)[['small_area', selected_metric]].reset_index(drop=True)
        top_regions.index = top_regions.index + 1
        
        fig_top = px.bar(
            top_regions.reset_index().rename(columns={'index': 'Rank'}),
            x=selected_metric,
            y='small_area',
            orientation='h',
            color=selected_metric,
            color_continuous_scale='Greens',
            title=f"Top {n_regions} Regions",
            labels={'small_area': 'Region', selected_metric: 'Value'},
        )
        fig_top.update_layout(height=400, template="plotly_white", showlegend=False)
        st.plotly_chart(fig_top, use_container_width=True)
    
    with col2:
        st.subheader(f"📉 Bottom {n_regions} Regions")
        bottom_regions = df.nsmallest(n_regions, selected_metric)[['small_area', selected_metric]].reset_index(drop=True)
        
        fig_bottom = px.bar(
            bottom_regions.reset_index().rename(columns={'index': 'Rank'}),
            x=selected_metric,
            y='small_area',
            orientation='h',
            color=selected_metric,
            color_continuous_scale='Reds',
            title=f"Bottom {n_regions} Regions",
            labels={'small_area': 'Region', selected_metric: 'Value'},
        )
        fig_bottom.update_layout(height=400, template="plotly_white", showlegend=False)
        st.plotly_chart(fig_bottom, use_container_width=True)

# ============================================================================
# TAB 4: COMPARATIVE ANALYSIS
# ============================================================================
with tab4:
    st.header("🔄 Comparative Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        benefit1 = st.selectbox("Select First Co-Benefit:", options=list(co_benefits.keys()), format_func=lambda x: co_benefits[x]['name'], key="b1")
    
    with col2:
        benefit2 = st.selectbox("Select Second Co-Benefit:", options=list(co_benefits.keys()), format_func=lambda x: co_benefits[x]['name'], index=1, key="b2")
    
    st.markdown("---")
    
    # Scatter plot with trendline
    col1, col2 = st.columns([0.7, 0.3])
    
    with col1:
        scatter_data = df[[benefit1, benefit2]].dropna()
        corr = scatter_data[benefit1].corr(scatter_data[benefit2])
        
        fig_scatter = go.Figure()
        
        # Points
        fig_scatter.add_trace(go.Scatter(
            x=scatter_data[benefit1],
            y=scatter_data[benefit2],
            mode='markers',
            marker=dict(size=4, color=co_benefits[benefit1]['color'], opacity=0.5),
            name='Data',
            hovertemplate=f"{co_benefits[benefit1]['name']}: %{{x:.3f}}<br>{co_benefits[benefit2]['name']}: %{{y:.3f}}<extra></extra>"
        ))
        
        # Trendline
        if len(scatter_data) > 2:
            z = np.polyfit(scatter_data[benefit1], scatter_data[benefit2], 1)
            p = np.poly1d(z)
            x_trend = np.linspace(scatter_data[benefit1].min(), scatter_data[benefit1].max(), 100)
            y_trend = p(x_trend)
            
            fig_scatter.add_trace(go.Scatter(
                x=x_trend, y=y_trend, mode='lines', name='Trend',
                line=dict(color='red', width=2)
            ))
        
        fig_scatter.update_layout(
            title=f"Correlation: {corr:.3f}",
            xaxis_title=co_benefits[benefit1]['name'],
            yaxis_title=co_benefits[benefit2]['name'],
            height=400,
            template="plotly_white",
            hovermode="closest"
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    with col2:
        st.subheader("Stats Comparison")
        
        comp_data = pd.DataFrame({
            co_benefits[benefit1]['name']: [
                scatter_data[benefit1].mean(),
                scatter_data[benefit1].std(),
                scatter_data[benefit1].min(),
                scatter_data[benefit1].max()
            ],
            co_benefits[benefit2]['name']: [
                scatter_data[benefit2].mean(),
                scatter_data[benefit2].std(),
                scatter_data[benefit2].min(),
                scatter_data[benefit2].max()
            ]
        }, index=['Mean', 'Std Dev', 'Min', 'Max'])
        
        st.dataframe(comp_data, use_container_width=True)
        st.metric("Correlation", f"{corr:.3f}")

# ============================================================================
# TAB 5: DATA EXPLORER
# ============================================================================
with tab5:
    st.header("📋 Data Explorer")
    
    col1, col2, col3 = st.columns([0.4, 0.3, 0.3])
    
    with col1:
        search_term = st.text_input("Search Region ID:")
    
    with col2:
        sort_by = st.selectbox("Sort by:", options=['small_area'] + list(co_benefits.keys()))
    
    with col3:
        n_display = st.number_input("Rows to display:", min_value=5, max_value=100, value=20)
    
    # Filter and sort
    if search_term:
        filtered_df = df[df['small_area'].str.contains(search_term, case=False, na=False)]
    else:
        filtered_df = df
    
    if sort_by != 'small_area':
        filtered_df = filtered_df.sort_values(sort_by, ascending=False)
    
    display_df = filtered_df.head(int(n_display)).copy()
    
    st.subheader(f"Showing {len(display_df)} of {len(filtered_df)} regions")
    st.dataframe(display_df, use_container_width=True, height=500)
    
    # Download
    csv = filtered_df.head(int(n_display)).to_csv(index=False)
    st.download_button(
        label="📥 Download as CSV",
        data=csv,
        file_name="climate_cobenefits.csv",
        mime="text/csv"
    )

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; font-size: 0.85em;'>
    <p><strong>Climate Action Co-Benefits Atlas Dashboard</strong></p>
    <p>Data Source: UK Co-Benefits Atlas | The Data Lab Visualisation Competition 2025</p>
    <p>🌱 Every climate action creates multiple benefits for communities</p>
</div>
""", unsafe_allow_html=True)
