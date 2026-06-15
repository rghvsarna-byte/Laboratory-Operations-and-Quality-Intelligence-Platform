import os
import streamlit as st
import pandas as pd

# Set page config FIRST before imports that call streamlit
st.set_page_config(
    page_title="Lab Operations & Quality Intelligence Platform",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium CSS injection for dark theme aesthetics
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Inter:wght@300;400;500;600&display=swap');
    
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #0b0c10;
        color: #c5c6c7;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        color: #ffffff;
        font-weight: 600;
    }
    
    /* Styling metric cards */
    div[data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 700;
        color: #66fcf1;
        font-family: 'Outfit', sans-serif;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.95rem;
        font-weight: 500;
        color: #a9a9a9;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Card borders and shadows */
    .metric-card-container {
        background-color: #1f2833;
        border-radius: 12px;
        padding: 24px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        transition: transform 0.2s ease, border-color 0.2s ease;
        margin-bottom: 20px;
    }
    
    .metric-card-container:hover {
        transform: translateY(-2px);
        border-color: #66fcf1;
    }
    
    /* Success/Error/Warning customizations */
    div.stAlert {
        border-radius: 8px;
        background-color: #1f2833;
        color: #ffffff;
        border-left: 5px solid #66fcf1;
    }
    
    /* Sidebar customization */
    section[data-testid="stSidebar"] {
        background-color: #151b26;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* Buttons */
    div.stButton > button {
        background-color: #66fcf1 !important;
        color: #0b0c10 !important;
        font-weight: 600 !important;
        border-radius: 6px !important;
        border: none !important;
        padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }
    div.stButton > button:hover {
        background-color: #45a29e !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 10px rgba(102, 252, 241, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# Now import data functions
from src.data_loader import check_raw_files_exist, initialize_database, load_qaqc, load_workflow, load_instruments_raw
from src.ml_model import load_saved_model, train_and_save_model

# Sidebar title and data status info
st.sidebar.title("🔬 Lab Intelligence")
st.sidebar.markdown("---")
st.sidebar.info("🤖 **Platform Status**: Operational")

# Check if data exists
files_exist, missing_files = check_raw_files_exist()

if not files_exist:
    st.error("⚠️ **Raw Data Files Missing!**")
    st.markdown(f"""
    The application could not find the required data files in the raw data directory:
    `data/raw/`
    
    **Missing Files:**
    {', '.join(missing_files)}
    
    Please ensure the following files are placed in `/Users/raghav/Desktop/revvity project/lab_intelligence_platform/data/raw/`:
    1. `data_table.csv` (QA/QC Mechanical Properties)
    2. `test_metrics.csv` (Workflow Metrics)
    3. `tests.csv` (QC Test Jobs)
    4. `instruments_downtime.csv` (Instrument Downtime records)
    """)
    st.stop()

# Initialize data and database on load
with st.spinner("Initializing laboratory database and processing datasets..."):
    try:
        initialize_database()
    except Exception as e:
        st.error(f"Failed to process and initialize the SQLite database: {e}")
        st.stop()

# Train model if not trained
model_data = load_saved_model()
if model_data is None:
    with st.spinner("Training predictive machine learning risk models on mechanical properties..."):
        try:
            df_qaqc = load_qaqc()
            model_data = train_and_save_model(df_qaqc)
        except Exception as e:
            st.error(f"Failed to train predictive model: {e}")
            st.stop()

# Load summary metrics for the main page
df_qaqc = load_qaqc()
df_workflow = load_workflow()
df_inst_raw = load_instruments_raw()

# Compute summary stats
total_qaqc_lots = len(df_qaqc)
pass_rate = (df_qaqc['overall_pass'].sum() / total_qaqc_lots * 100) if total_qaqc_lots > 0 else 0.0
total_worksheets = len(df_workflow)
total_incidents = len(df_inst_raw)

# Layout: Main header and banner
st.title("🔬 Laboratory Operations & Quality Intelligence Platform")
st.subheader("Industry-Ready Analytics, Workflow Tuning, and Predictive Risk Engine")
st.write("---")

st.markdown("""
<div style="background-color: #1f2833; padding: 20px; border-radius: 10px; border-left: 5px solid #66fcf1; margin-bottom: 25px;">
    <h4>Welcome to the Quality Intelligence & Operations Hub</h4>
    <p>This system integrates operational metrics, raw instrument downtime logs, QA/QC mechanical testing data, 
    and cross-validated predictive models to provide laboratory directors and quality engineers with real-time operational oversight 
    and preventative risk forecasting.</p>
</div>
""", unsafe_allow_html=True)

# 4 KPI cards row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card-container">
    """, unsafe_allow_html=True)
    st.metric("Total QA/QC Lots", f"{total_qaqc_lots}")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card-container">
    """, unsafe_allow_html=True)
    st.metric("Overall Pass Rate", f"{pass_rate:.1f}%")
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card-container">
    """, unsafe_allow_html=True)
    st.metric("Total Worksheets", f"{total_worksheets}")
    st.markdown("</div>", unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card-container">
    """, unsafe_allow_html=True)
    st.metric("Instrument Downtimes", f"{total_incidents}")
    st.markdown("</div>", unsafe_allow_html=True)

st.write("### 🧭 Navigation Guide")
st.markdown("""
Please use the sidebar menu to navigate between the specialized analytics modules:

1. **📊 Quality Intelligence**: Analyze Lot QA/QC results, mechanical property distributions, and SPC control charts.
2. **📈 Workflow Optimization**: Drill into worksheet turnaround times, analyst throughput, and SLA compliance metrics.
3. **⚙️ Instrument Performance**: Review machine reliability scores, capacity utilization, and preventative maintenance schedules.
4. **🔮 Predictive Risk Engine**: Run interactive mechanical property simulation queries and predict failure risk using cross-validated machine learning.
5. **🏢 Executive Dashboard**: View the unified Laboratory Health Score, high-level KPIs, and active operational risk flags.
""")

st.sidebar.markdown("---")
st.sidebar.write("### 📂 Source Files loaded:")
st.sidebar.markdown(f"""
- **Mechanical Lots**: `{total_qaqc_lots}` records
- **Worksheet Logs**: `{total_worksheets}` records
- **Downtime logs**: `{total_incidents}` records
""")
