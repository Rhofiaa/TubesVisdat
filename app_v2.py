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

# Define co-benefits with descriptions
co_benefits = {
    'air_quality': {
        'name': 'Air Quality',
        'description': 'Reduced air pollution and improved respiratory health',
        'color': '#3498db'
    },
    'congestion': {
        'name': 'Congestion',
        'description': 'Less traffic congestion and improved mobility',
        'color': '#e74c3c'
    },
    'dampness': {
        'name': 'Dampness',
        'description': 'Reduced dampness in homes improving living conditions',
        'color': '#3498db'
    },
    'diet_change': {
        'name': 'Diet Change',
        'description': 'Healthier diet promoting sustainable consumption',
        'color': '#2ecc71'
    },
    'excess_cold': {
        'name': 'Excess Cold',
        'description': 'Better thermal comfort and reduced excess cold exposure',
        'color': '#3498db'
    },
    'excess_heat': {
        'name': 'Excess Heat',
        'description': 'Heat mitigation reducing excess heat stress',
        'color': '#e74c3c'
    },
    'hassle_costs': {
        'name': 'Hassle/Costs',
        'description': 'Cost savings and reduced financial burden',
        'color': '#f39c12'
    },
    'noise': {
        'name': 'Noise',
        'description': 'Reduced noise pollution improving quality of life',
        'color': '#9b59b6'
    },
    'physical_activity': {
        'name': 'Physical Activity',
        'description': 'Increased physical activity promoting better health',
        'color': '#e74c3c'
    },
    'road_repairs': {
        'name': 'Road Repairs',
        'description': 'Improved road infrastructure and safety',
        'color': '#34495e'
    },
    'road_safety': {
        'name': 'Road Safety',
        'description': 'Enhanced road safety reducing accidents',
        'color': '#e74c3c'
    }
}

# ============================================================================
# HEADER
# ============================================================================
col1, col2 = st.columns([0.8, 0.2])
with col1:
    st.markdown("# Climate Action Co-Benefits Atlas")
    st.markdown("### Interactive exploration of the positive co-benefits of climate action across UK regions")

st.markdown("---")

# ============================================================================
# SIDEBAR - FILTERS
# ============================================================================
st.sidebar.markdown("## Filters and Controls")
st.sidebar.markdown("---")

# Select metric to analyze
selected_metric = st.sidebar.selectbox(
    "Choose a Co-Benefit to Analyze:",
    options=list(co_benefits.keys()),
    format_func=lambda x: co_benefits[x]['name'],
    index=0
)

# Show description
st.sidebar.markdown(f"**Description:** {co_benefits[selected_metric]['description']}")
st.sidebar.markdown("---")

# Statistics range
show_top_bottom = st.sidebar.checkbox("Show Top/Bottom Regions", value=True)
n_regions = st.sidebar.slider("Number of regions to display:", min_value=5, max_value=20, value=10)

# Overall statistics
st.sidebar.markdown("---")
st.sidebar.markdown("## Overall Statistics")
st.sidebar.metric("Total Regions", f"{df.shape[0]:,}")

# ============================================================================
# MAIN CONTENT - TABS
# ============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "Individual Co-Benefit",
    "All Co-Benefits",
    "Comparative Analysis",
    "Data Explorer"
])

# ============================================================================
# TAB 1: INDIVIDUAL CO-BENEFIT ANALYSIS
# ============================================================================
with tab1:
    st.header(f"{co_benefits[selected_metric]['name']} Analysis")
    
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
    
    # Create columns for visualizations
    col1, col2 = st.columns([0.6, 0.4])
    
    with col1:
        st.subheader("Distribution")
        
        # Histogram
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Histogram(
            x=metric_data,
            nbinsx=50,
            marker=dict(
                color=co_benefits[selected_metric]['color'],
                line=dict(color='white', width=1)
            ),
            opacity=0.7,
            name=co_benefits[selected_metric]['name']
        ))
        
        fig_hist.update_layout(
            title=f"Distribution of {co_benefits[selected_metric]['name']}",
            xaxis_title="Co-Benefit Value",
            yaxis_title="Frequency",
            template="plotly_white",
            hovermode="x unified",
            height=400,
            showlegend=False
        )
        
        st.plotly_chart(fig_hist, use_container_width=True)
    
    with col2:
        st.subheader("Statistics")
        
        stats_df = pd.DataFrame({
            'Statistic': ['Count', 'Mean', 'Std Dev', 'Min', '25%', '50%', '75%', 'Max'],
            'Value': [
                metric_data.count(),
                round(metric_data.mean(), 3),
                round(metric_data.std(), 3),
                round(metric_data.min(), 3),
                round(metric_data.quantile(0.25), 3),
                round(metric_data.quantile(0.50), 3),
                round(metric_data.quantile(0.75), 3),
                round(metric_data.max(), 3)
            ]
        })
        
        st.dataframe(stats_df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Top and bottom regions
    if show_top_bottom:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(f"Top {n_regions} Regions")
            
            top_regions = df.nlargest(n_regions, selected_metric)[['small_area', selected_metric]]
            
            fig_top = go.Figure()
            fig_top.add_trace(go.Bar(
                y=top_regions['small_area'],
                x=top_regions[selected_metric],
                orientation='h',
                marker=dict(color=top_regions[selected_metric], colorscale='Greens'),
                text=top_regions[selected_metric].round(2),
                textposition='outside'
            ))
            
            fig_top.update_layout(
                height=400,
                template="plotly_white",
                showlegend=False,
                yaxis={'categoryorder': 'total ascending'}
            )
            
            st.plotly_chart(fig_top, use_container_width=True)
        
        with col2:
            st.subheader(f"Bottom {n_regions} Regions")
            
            bottom_regions = df.nsmallest(n_regions, selected_metric)[['small_area', selected_metric]]
            
            fig_bottom = go.Figure()
            fig_bottom.add_trace(go.Bar(
                y=bottom_regions['small_area'],
                x=bottom_regions[selected_metric],
                orientation='h',
                marker=dict(color=bottom_regions[selected_metric], colorscale='Reds'),
                text=bottom_regions[selected_metric].round(2),
                textposition='outside'
            ))
            
            fig_bottom.update_layout(
                height=400,
                template="plotly_white",
                showlegend=False,
                yaxis={'categoryorder': 'total ascending'}
            )
            
            st.plotly_chart(fig_bottom, use_container_width=True)

# ============================================================================
# TAB 2: ALL CO-BENEFITS OVERVIEW
# ============================================================================
with tab2:
    st.header("All Co-Benefits Overview")
    
    # Mean values for all co-benefits
    means = []
    for benefit in co_benefits.keys():
        means.append(df[benefit].mean())
    
    benefit_names = [co_benefits[b]['name'] for b in co_benefits.keys()]
    benefit_colors = [co_benefits[b]['color'] for b in co_benefits.keys()]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Average Co-Benefit Values")
        
        fig_bars = go.Figure()
        fig_bars.add_trace(go.Bar(
            y=benefit_names,
            x=means,
            orientation='h',
            marker=dict(color=benefit_colors),
            text=[f"{m:.2f}" for m in means],
            textposition='outside'
        ))
        
        fig_bars.update_layout(
            title="Mean Value of Each Co-Benefit",
            xaxis_title="Mean Value",
            yaxis_title="Co-Benefit",
            height=500,
            template="plotly_white",
            showlegend=False,
            yaxis={'categoryorder': 'total ascending'}
        )
        
        st.plotly_chart(fig_bars, use_container_width=True)
    
    with col2:
        st.subheader("Standard Deviation")
        
        stds = []
        for benefit in co_benefits.keys():
            stds.append(df[benefit].std())
        
        fig_std = go.Figure()
        fig_std.add_trace(go.Bar(
            y=benefit_names,
            x=stds,
            orientation='h',
            marker=dict(color='#95a5a6'),
            text=[f"{s:.2f}" for s in stds],
            textposition='outside'
        ))
        
        fig_std.update_layout(
            title="Variability (Std Dev) of Each Co-Benefit",
            xaxis_title="Standard Deviation",
            yaxis_title="Co-Benefit",
            height=500,
            template="plotly_white",
            showlegend=False,
            yaxis={'categoryorder': 'total ascending'}
        )
        
        st.plotly_chart(fig_std, use_container_width=True)
    
    st.markdown("---")
    
    # Box plot for all co-benefits
    st.subheader("Distribution Comparison")
    
    fig_box = go.Figure()
    for benefit in co_benefits.keys():
        fig_box.add_trace(go.Box(
            y=df[benefit].dropna(),
            name=co_benefits[benefit]['name'],
            marker=dict(color=co_benefits[benefit]['color'])
        ))
    
    fig_box.update_layout(
        title="Distribution of All Co-Benefits",
        yaxis_title="Value",
        height=400,
        template="plotly_white",
    )
    
    st.plotly_chart(fig_box, use_container_width=True)

# ============================================================================
# TAB 3: COMPARATIVE ANALYSIS
# ============================================================================
with tab3:
    st.header("Comparative Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        benefit1 = st.selectbox(
            "Select First Co-Benefit:",
            options=list(co_benefits.keys()),
            format_func=lambda x: co_benefits[x]['name'],
            index=0
        )
    
    with col2:
        benefit2 = st.selectbox(
            "Select Second Co-Benefit:",
            options=list(co_benefits.keys()),
            format_func=lambda x: co_benefits[x]['name'],
            index=1
        )
    
    st.markdown("---")
    
    # Scatter plot
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(f"Relationship Analysis")
        
        # Calculate correlation
        corr = df[benefit1].corr(df[benefit2])
        
        # Remove NaN values
        scatter_data = df[[benefit1, benefit2]].dropna()
        
        # Create scatter plot with trendline
        fig_scatter = go.Figure()
        
        fig_scatter.add_trace(go.Scatter(
            x=scatter_data[benefit1],
            y=scatter_data[benefit2],
            mode='markers',
            marker=dict(
                size=4,
                color=co_benefits[benefit1]['color'],
                opacity=0.4
            ),
            name='Data Points'
        ))
        
        # Add trendline
        if len(scatter_data) > 2:
            z = np.polyfit(scatter_data[benefit1], scatter_data[benefit2], 1)
            p = np.poly1d(z)
            x_trend = np.linspace(scatter_data[benefit1].min(), scatter_data[benefit1].max(), 100)
            y_trend = p(x_trend)
            
            fig_scatter.add_trace(go.Scatter(
                x=x_trend,
                y=y_trend,
                mode='lines',
                name='Trend',
                line=dict(color='red', width=2)
            ))
        
        fig_scatter.update_layout(
            title=f"Correlation: {corr:.3f}",
            xaxis_title=co_benefits[benefit1]['name'],
            yaxis_title=co_benefits[benefit2]['name'],
            height=400,
            template="plotly_white",
        )
        
        st.plotly_chart(fig_scatter, use_container_width=True)
        
        st.metric("Correlation Coefficient", f"{corr:.3f}")
    
    with col2:
        st.subheader("Statistical Comparison")
        
        comparison_df = pd.DataFrame({
            co_benefits[benefit1]['name']: [
                round(df[benefit1].mean(), 3),
                round(df[benefit1].std(), 3),
                round(df[benefit1].min(), 3),
                round(df[benefit1].max(), 3)
            ],
            co_benefits[benefit2]['name']: [
                round(df[benefit2].mean(), 3),
                round(df[benefit2].std(), 3),
                round(df[benefit2].min(), 3),
                round(df[benefit2].max(), 3)
            ]
        }, index=['Mean', 'Std Dev', 'Min', 'Max'])
        
        st.dataframe(comparison_df, use_container_width=True)
    
    st.markdown("---")
    
    # Combined value analysis
    st.subheader("Combined Impact")
    
    df_temp = df.dropna(subset=[benefit1, benefit2])
    df_temp['combined'] = df_temp[benefit1] + df_temp[benefit2]
    
    fig_combined = go.Figure()
    fig_combined.add_trace(go.Histogram(
        x=df_temp['combined'],
        nbinsx=50,
        marker=dict(color='#27ae60'),
        name='Combined Impact'
    ))
    
    fig_combined.update_layout(
        title="Distribution of Combined Co-Benefits",
        xaxis_title="Combined Value",
        yaxis_title="Frequency",
        template="plotly_white",
        height=400,
        showlegend=False
    )
    
    st.plotly_chart(fig_combined, use_container_width=True)

# ============================================================================
# TAB 4: DATA EXPLORER
# ============================================================================
with tab4:
    st.header("Data Explorer")
    
    col1, col2 = st.columns(2)
    
    with col1:
        search_term = st.text_input("Search Region ID:")
    
    with col2:
        sort_by = st.selectbox(
            "Sort by:",
            options=['small_area'] + list(co_benefits.keys()),
            format_func=lambda x: x if x == 'small_area' else co_benefits[x]['name']
        )
    
    st.markdown("---")
    
    # Filter data
    if search_term:
        filtered_df = df[df['small_area'].str.contains(search_term, case=False, na=False)]
    else:
        filtered_df = df
    
    # Sort
    if sort_by != 'small_area':
        filtered_df = filtered_df.sort_values(sort_by, ascending=False)
    else:
        filtered_df = filtered_df.sort_values(sort_by)
    
    # Display options
    n_display = st.slider("Rows to display:", min_value=5, max_value=100, value=20)
    
    st.subheader(f"Showing {min(n_display, len(filtered_df))} of {len(filtered_df)} regions")
    
    # Format for display
    display_df = filtered_df.head(n_display).copy()
    
    st.dataframe(display_df, use_container_width=True, height=500)
    
    st.markdown("---")
    
    # Download data
    st.subheader("Export Data")
    
    csv = filtered_df.head(n_display).to_csv(index=False)
    st.download_button(
        label="Download as CSV",
        data=csv,
        file_name="climate_cobenefits_data.csv",
        mime="text/csv"
    )

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; font-size: 0.85em; margin-top: 2rem;'>
    <p><strong>Climate Action Co-Benefits Atlas Dashboard</strong></p>
    <p>Data Source: UK Co-Benefits Atlas | Visualization for Data Lab Competition 2025</p>
    <p>Exploring the positive externalities of climate action across UK regions</p>
</div>
""", unsafe_allow_html=True)
