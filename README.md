# AI-Driven Laboratory Operations and Quality Intelligence Platform

An industry-ready, multi-page Streamlit analytics application and quality risk forecasting system built on top of real laboratory data. It integrates quality control data, worksheet execution metrics, equipment downtime events, and cross-validated predictive models into a unified, dark-themed operations dashboard.

---

## 🚀 Key Features

1. **📊 Quality Intelligence Dashboard**: Analyzes mechanical test results (Lot IDs 1111–1136), mechanical property distributions (histogram overlay + subplots), and statistical process control (SPC) chart trends for Yield Strength and UTS.
2. **📈 Workflow Optimization Dashboard**: Filters and aggregates worksheet turnaround times, analyst completion volumes, approver throughput, and SLA compliance metrics under sidebar criteria.
3. **⚙️ Instrument Performance Dashboard**: Tracks equipment incident volumes, calculates reliability scores and capacity utilization, displays strip timelines, and alerts on overdue maintenance flags.
4. **🔮 Predictive Quality Risk Engine**: Trains cross-validated classifiers (Logistic Regression, Random Forest, SVM) on mechanical property characteristics and provides interactive sliders to simulate failure probabilities and risk tiers.
5. **🏢 Executive Decision Support Dashboard**: Monitors an aggregated Laboratory Health Score, highlights cross-department scorecard metrics, alerts on threshold violations, and surfaces at-risk records.

---

## 🛠️ Technology Stack

- **Frontend/UI**: [Streamlit](https://streamlit.io/) (Multi-page configuration)
- **Data Engineering**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Visualizations**: [Plotly Express & Plotly Graph Objects](https://plotly.com/python/) (dark-themed UI)
- **Database Engine**: [SQLite3](https://www.sqlite.org/) (embedded relational engine)
- **Machine Learning**: [Scikit-learn](https://scikit-learn.org/) (StandardScaler, StratifiedKFold cross-validation)

---

## 📁 Directory Structure

```
lab_intelligence_platform/
├── app.py                      # Main landing page & application router
├── requirements.txt            # Package dependencies
├── README.md                   # Platform documentation
├── data/
│   ├── raw/                    # Raw source CSV/TXT files
│   │   ├── data_table.csv          # QA/QC mechanical properties
│   │   ├── test_metrics.csv        # Workflow worksheet metrics
│   │   ├── tests.csv               # QC test job records
│   │   └── instruments_downtime.csv# Instrument downtime incident logs
│   └── processed/
│       └── merged_dataset.csv  # Representative processed lot features
├── database/
│   └── lab_intelligence.db     # SQLite relational database
├── models/
│   └── quality_risk_model.pkl  # Trained ML model scaler and metrics
├── pages/                      # Multi-page files automatically loaded by Streamlit
│   ├── 1_Quality_Intelligence.py
│   ├── 2_Workflow_Optimization.py
│   ├── 3_Instrument_Performance.py
│   ├── 4_Predictive_Risk_Engine.py
│   └── 5_Executive_Dashboard.py
└── src/                        # Modular backend python scripts
    ├── data_loader.py          # SQLite connections, safe CSV reading, caching
    ├── data_cleaner.py          # Data cleansing and KPI derivation rules
    ├── feature_engineering.py   # Feature extraction and scaling pipelines
    ├── ml_model.py             # Stratified K-Fold CV training, selection, saving
    ├── kpi_calculator.py       # Global cross-module KPI compilers
    └── visualizations.py       # Reusable Plotly chart configs (dark palette)
```

---

## ⚙️ Setup & Installation

### 1. Prerequisite Dependencies
Make sure you have Python 3.9+ installed. Clone or copy this directory to your workstation.

### 2. Install Python Packages
Navigate to the project root and install the dependencies listed in `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 3. Place Data Files
Ensure that the following raw files exist in the `data/raw/` folder (these are already copied and converted to `.csv` headers from the raw source `.txt` files in the workspace):
- `data/raw/data_table.csv`
- `data/raw/test_metrics.csv`
- `data/raw/tests.csv`
- `data/raw/instruments_downtime.csv`

### 4. Run the Streamlit Application
Launch the platform from the project directory:
```bash
streamlit run app.py
```

Streamlit will open the application in a new browser window (usually at `http://localhost:8501`).

---

## 🛢️ Database Schema & SQLite Layout

During the first run, the data ingestion pipeline loads all cleaned records into SQLite (`database/lab_intelligence.db`). Five tables are created:

1. **`qaqc_results`**: Mechanical parameters (`ys_avg`, `uts_avg`, etc.), pass/fail indicators, `lot_quality_index`, and `risk_tier`.
2. **`workflow_metrics`**: Worksheet details, analyst, approver, parsed execution & approval durations (`execution_time_hrs`, `approval_time_hrs`), and SLA metrics.
3. **`test_jobs`**: QC job requests, locations (cleaned location tags), durations, rush priority flags, and pass flags.
4. **`instruments_raw`**: Chronological downtime occurrence timestamp and the count of jobs affected.
5. **`instruments_summary`**: Aggregated per-machine metrics including total incidents, estimated downtime hours, capacity utilization %, reliability %, and maintenance alerts.

---

## 🔮 Machine Learning Pipeline Details

The mechanical testing dataset is highly representative but compact (**36 lots**). To maximize reliability:
- Features include 8 metrics: Average and standard deviation values for Yield Strength, UTS, Elongation at Break, and Izod Impact Resistance.
- Target is `overall_pass` (1 = Pass, 0 = Fail).
- The pipeline scales all features with a `StandardScaler`.
- It performs **5-Fold Stratified Cross-Validation** on three classifiers:
  1. **Logistic Regression** ($C=1.0$)
  2. **Random Forest** (50 trees, max depth 3)
  3. **Support Vector Machine (SVC)** (RBF kernel, probability enabled)
- Metrics computed include Mean Accuracy, Mean F1, and Mean ROC-AUC.
- The model with the highest **Mean ROC-AUC** is selected, refit on the full scaled dataset, and saved along with the scaler in `models/quality_risk_model.pkl`.
- Interactive slider predictions utilize this saved artifact to simulate new physical batches dynamically.
