
import streamlit as st


def render_sidebar(df):

    st.sidebar.title("?? Hypertension Analytics")

    st.sidebar.caption(
        "Population Health Dashboard"
    )

    st.sidebar.divider()

    st.sidebar.subheader("About this Application")

    st.sidebar.write(
        """
        An educational application for exploring
        hypertension patterns across demographic,
        lifestyle and clinical characteristics.
        """
    )

    st.sidebar.info(
        "This application is not a medical diagnostic "
        "or individual prediction tool."
    )

    st.sidebar.divider()

    st.sidebar.subheader("Population Filters")

    filters = {}

    # Gender
    if "Gender" in df.columns:

        options = sorted(
            df["Gender"].dropna().astype(str).unique()
        )

        filters["Gender"] = st.sidebar.multiselect(
            "Gender",
            options,
            default=options
        )

    # Age
    if "Age" in df.columns and df["Age"].notna().any():

        minimum = int(df["Age"].min())
        maximum = int(df["Age"].max())

        if minimum < maximum:

            filters["Age"] = st.sidebar.slider(
                "Age Range (years)",
                minimum,
                maximum,
                (minimum, maximum)
            )

    # Lifestyle filters
    filter_columns = {
        "Physical_Activity": "Physical Activity",
        "Smoking_Status": "Smoking Status",
        "Family_History_HTN": "Family History"
    }

    for column, label in filter_columns.items():

        if column in df.columns:

            options = sorted(
                df[column].dropna().astype(str).unique()
            )

            filters[column] = st.sidebar.multiselect(
                label,
                options,
                default=options
            )

    st.sidebar.divider()

    st.sidebar.caption(
        "Filters apply to the interactive visualisations."
    )

    return filters


def apply_filters(df, filters):

    filtered = df.copy()

    for column, selected in filters.items():

        if column == "Age":

            filtered = filtered[
                filtered["Age"].between(
                    selected[0],
                    selected[1]
                )
            ]

        elif selected:

            filtered = filtered[
                filtered[column].astype(str).isin(
                    selected
                )
            ]

    return filtered
