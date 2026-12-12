
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


# Variables excluded because they are directly
# associated with the hypertension outcome.

EXCLUDED = [
    "Hypertension",
    "Systolic_BP_mmHg",
    "Diastolic_BP_mmHg",
    "BP_Category",
    "Patient_ID",
    "Record_ID"
]


def show_visualizations(df):

    st.header("2. Interactive Visualisation")

    st.write(
        """
        Explore how demographic, lifestyle and clinical
        characteristics vary across the hypertension
        groups. The visualisations update according
        to the selected population filters.
        """
    )

    if df.empty:

        st.warning(
            "No records match the selected filters."
        )
        return

    # Selected population summary
    st.subheader("Selected Population")

    total = len(df)

    yes = (
        df["Hypertension"].astype(str) == "Yes"
    ).sum()

    percentage = yes / total * 100

    c1, c2, c3 = st.columns(3)

    c1.metric("Selected Records", f"{total:,}")
    c2.metric("Labelled Hypertension", f"{yes:,}")
    c3.metric("Labelled Yes (%)", f"{percentage:.1f}%")

    st.divider()

    # Age comparison
    st.subheader("Age Comparison")

    fig = px.box(
        df,
        x="Hypertension",
        y="Age",
        color="Hypertension",
        points="outliers",
        title="Age by Hypertension Label"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Selectable variables
    st.divider()

    st.subheader("Explore Individual Characteristics")

    available = [
        col for col in df.columns
        if col not in EXCLUDED
    ]

    numeric = [
        col for col in available
        if pd.api.types.is_numeric_dtype(df[col])
    ]

    categorical = [
        col for col in available
        if col not in numeric
    ]

    if not available:
        st.info("No eligible variables are available.")
        return

    default = "BMI" if "BMI" in available else available[0]

    selected = st.selectbox(
        "Select a characteristic",
        available,
        index=available.index(default)
    )

    plot_df = df[
        [selected, "Hypertension"]
    ].copy()

    plot_df = plot_df.replace(
        "Not recorded",
        np.nan
    ).dropna()

    if plot_df.empty:
        st.warning("No observations available for this variable.")

    elif selected in numeric:

        chart = st.radio(
            "Chart type",
            ["Histogram", "Box Plot"],
            horizontal=True
        )

        if chart == "Histogram":

            fig = px.histogram(
                plot_df,
                x=selected,
                color="Hypertension",
                barmode="overlay",
                opacity=0.65,
                marginal="box",
                title=f"{selected} Distribution"
            )

        else:

            fig = px.box(
                plot_df,
                x="Hypertension",
                y=selected,
                color="Hypertension",
                points="outliers",
                title=f"{selected} by Hypertension Label"
            )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        summary = (
            plot_df.groupby("Hypertension")[selected]
            .agg(["count", "mean", "median", "std"])
            .reset_index()
        )

        st.write("Group Summary Statistics")

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

    else:

        summary = (
            plot_df.assign(
                Labelled_Yes=(
                    plot_df["Hypertension"].astype(str)
                    == "Yes"
                ).astype(int)
            )
            .groupby(selected)
            .agg(
                Records=("Labelled_Yes", "count"),
                Labelled_Yes=("Labelled_Yes", "sum")
            )
            .reset_index()
        )

        summary["Labelled Yes (%)"] = (
            summary["Labelled_Yes"]
            / summary["Records"] * 100
        )

        fig = px.bar(
            summary,
            x=selected,
            y="Labelled Yes (%)",
            color="Labelled Yes (%)",
            text="Labelled Yes (%)",
            title=f"Hypertension Labels by {selected}"
        )

        fig.update_traces(
            texttemplate="%{text:.1f}%",
            textposition="outside"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

    # BMI and waist circumference
    if (
        "BMI" in df.columns
        and "Waist_Circumference_cm" in df.columns
    ):

        st.divider()

        st.subheader(
            "BMI and Waist Circumference"
        )

        scatter = df[
            [
                "BMI",
                "Waist_Circumference_cm",
                "Hypertension"
            ]
        ].copy()

        scatter = scatter.replace(
            "Not recorded",
            np.nan
        ).dropna()

        if not scatter.empty:

            fig = px.scatter(
                scatter,
                x="BMI",
                y="Waist_Circumference_cm",
                color="Hypertension",
                opacity=0.65,
                title="BMI versus Waist Circumference"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # Correlation heatmap
    st.divider()

    st.subheader("Correlation Heatmap")

    numeric_columns = [
        col for col in numeric
        if col in df.columns
    ]

    if len(numeric_columns) >= 2:

        correlation = (
            df[numeric_columns]
            .corr(method="pearson")
        )

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation Between Numeric Variables"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "At least two numeric variables are required."
        )

    # Download filtered records
    st.divider()

    st.subheader("Download Filtered Data")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Filtered CSV",
        data=csv,
        file_name="hypertension_filtered_data.csv",
        mime="text/csv"
    )

    st.caption(
        "These visualisations show descriptive associations. "
        "They do not demonstrate causation or provide "
        "individual clinical predictions."
    )
