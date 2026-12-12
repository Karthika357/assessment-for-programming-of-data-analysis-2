
import streamlit as st

from data_loader import (
    load_dataset,
    validate_dataset
)

from navigation import (
    render_sidebar,
    apply_filters
)

from data_overview import (
    show_data_overview
)

from visualizations import (
    show_visualizations
)


# APPLICATION CONFIGURATION

st.set_page_config(
    page_title="Hypertension Analytics",
    page_icon="??",
    layout="wide",
    initial_sidebar_state="expanded"
)


# APPLICATION STYLING

st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: rgba(128,128,128,0.08);
        border: 1px solid rgba(128,128,128,0.18);
        padding: 15px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# LOAD DATASET

try:

    df = load_dataset()

    validate_dataset(df)

except Exception as error:

    st.error(f"Dataset error: {error}")

    st.stop()

# APPLICATION HEADER

st.title(
    "?? Hypertension Risk Analytics and "
    "Decision-Support Application"
)

st.caption(
    "Population-level hypertension patterns "
    "and clinical data exploration"
)

st.warning(
    """
    This application is an educational and
    population-level decision-support resource.
    It is not intended to diagnose hypertension,
    predict individual patient risk or recommend
    medical treatment.
    """
)

# SIDEBAR AND FILTERS

filters = render_sidebar(df)

filtered_df = apply_filters(df, filters)


# SECTION 1: DATA OVERVIEW

show_data_overview(df)


# SECTION 2: INTERACTIVE VISUALISATION

st.divider()

show_visualizations(filtered_df)


# FOOTER

st.divider()

st.caption(
    """
    CMP7005 ? Programming for Data Analysis

    Limitations: Results depend on the quality and
    representativeness of the supplied dataset.
    Missing information and subgroup sizes may affect
    comparisons. Findings are descriptive, not causal,
    and must not replace professional clinical judgement.
    """
)
