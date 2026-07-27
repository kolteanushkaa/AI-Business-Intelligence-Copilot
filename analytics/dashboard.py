import streamlit as st


def show_dashboard(profile):

    st.subheader("📄 Dataset Preview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Rows",
        f"{profile['rows']:,}"
    )

    c2.metric(
        "Columns",
        profile["columns"]
    )

    c3.metric(
        "Missing",
        profile["missing"]
    )

    c4.metric(
        "Duplicates",
        profile["duplicates"]
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.success("Numeric Columns")

        st.write(profile["numeric_columns"])

    with right:

        st.info("Categorical Columns")

        st.write(profile["categorical_columns"])