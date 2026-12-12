import streamlit as st
import pandas as pd
import plotly.express as px


def show_data_overview(df):

    st.header("1. Data Overview")

    st.write(
        """
        This section provides an overview of the patient
        population, hypertension label distribution and
        dataset quality.
        """
    )

    total = len(df)

    yes_count = (
        df["Hypertension"].astype(str) == "Yes"
    ).sum()

    no_count = (
        df["Hypertension"].astype(str) == "No"
    ).sum()

    yes_percentage = (
        yes_count / total * 100 if total else 0
    )

    # Population metrics
    st.subheader("Population Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", f"{total:,}")

    col2.metric(
        "Labelled Hypertension",
        f"{yes_count:,}"
    )

    col3.metric(
        "Labelled No Hypertension",
        f"{no_count:,}"
    )

    if df["Age"].notna().any():
        age_range = (
            f"{df['Age'].min():.0f} - "
            f"{df['Age'].max():.0f}"
        )
    else:
        age_range = "Unavailable"

    col4.metric("Age Range", age_range)

    st.divider()


    # Gender and Hypertension Distribution
    st.subheader("Population Characteristics")
    
    left, right = st.columns(2)
    
    with left:
    
        gender = (
            df["Gender"]
            .fillna("Not recorded")
            .value_counts()
            .reset_index()
        )
    
        gender.columns = ["Gender", "Records"]
    
        fig = px.pie(
            gender,
            names="Gender",
            values="Records",
            title="Gender Distribution",
            hole=0
        )
    
        fig.update_traces(
            textposition="inside",
            textinfo="label+percent+value"
        )
    
        fig.update_layout(
            height=400
        )
    
        st.plotly_chart(
            fig,
            use_container_width=True
        )
    
    with right:
    
        target = (
            df["Hypertension"]
            .value_counts()
            .reset_index()
        )
    
        target.columns = ["Label", "Records"]
    
        fig = px.pie(
            target,
            names="Label",
            values="Records",
            title="Hypertension Status Distribution",
            hole=0
        )
    
        fig.update_traces(
            textposition="inside",
            textinfo="label+percent+value"
        )
    
        fig.update_layout(
            height=400
        )
    
        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Age distribution
    st.subheader("Age Distribution")

    fig = px.histogram(
        df,
        x="Age",
        color="Hypertension",
        nbins=25,
        marginal="box",
        title="Age Distribution by Hypertension Label"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Data quality
    st.subheader("Dataset Quality")

    col1, col2, col3 = st.columns(3)

    col1.metric("Number of Columns", df.shape[1])

    col2.metric(
        "Missing Cells",
        f"{df.isnull().sum().sum():,}"
    )

    col3.metric(
        "Duplicate Rows",
        f"{df.duplicated().sum():,}"
    )

    missing = (
        df.isnull()
        .sum()
        .reset_index()
    )

    missing.columns = [
        "Variable",
        "Missing Records"
    ]

    missing = missing[
        missing["Missing Records"] > 0
    ].copy()

    if not missing.empty:

        missing["Missing Percentage"] = (
            missing["Missing Records"] / total * 100
        )

        fig = px.bar(
            missing.sort_values(
                "Missing Percentage",
                ascending=True
            ),
            x="Missing Percentage",
            y="Variable",
            orientation="h",
            title="Missing Values by Variable",
            text="Missing Percentage"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.dataframe(
            missing.sort_values(
                "Missing Records",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success("No missing values found.")

    # Dataset structure
    with st.expander("Dataset Structure and Data Types"):

        types = pd.DataFrame({
            "Variable": df.columns,
            "Data Type": df.dtypes.astype(str).values
        })

        st.dataframe(
            types,
            use_container_width=True,
            hide_index=True
        )

    # Preprocessing notes
    with st.expander("Preprocessing and Interpretation Notes"):

        st.markdown("""
        - Missing values are identified to highlight
          dataset quality issues.
        - Missing categorical values are displayed as
          Not recorded in visualisations.
        - Numeric charts use available observations.
        - Duplicate rows are reported but are not
          automatically removed by the application.
        - Percentages describe records in this dataset.
        - Results should not automatically be generalised
          to a wider clinical population.
        """)

    if "BP_Category" in df.columns:

        st.info(
            """
            BP_Category is closely associated with the
            hypertension outcome in this dataset.
            Blood-pressure measurements and BP_Category
            are therefore excluded from the explanatory
            variable analysis to avoid target leakage.
            """
        )
