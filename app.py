import streamlit as st

from utils.theme import load_css

from chatbot.orchestrator import AIOrchestrator
from chatbot.memory import (
    initialize_chat,
    get_messages
)

from data.loader import load_dataset
from data.validator import DataValidator

from analytics.profiler import DataProfiler
from analytics.dashboard import show_dashboard


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AI Business Intelligence Copilot",
    page_icon="🤖",
    layout="wide"
)

st.markdown(
    load_css(),
    unsafe_allow_html=True
)

# --------------------------------------------------
# Header
# --------------------------------------------------
st.title("🤖 AI Business Intelligence Copilot")

st.caption(
    "Analyze business data using AI-powered insights, charts, and natural language queries."
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
with st.sidebar:

    st.header("📂 Dataset")

    st.write("Upload a CSV or Excel dataset.")

    st.divider()

    st.subheader("💡 Example Questions")

    st.info("What is the total sales?")
    st.info("Average profit")
    st.info("Show summary")
    st.info("Show sales chart")
    st.info("Show data where Region = West")

# --------------------------------------------------
# Upload Dataset
# --------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload CSV or Excel",
    type=["csv", "xlsx"]
)

# --------------------------------------------------
# Main App
# --------------------------------------------------
if uploaded_file:

    # Validate file
    valid, message = DataValidator.validate_file(uploaded_file)

    if not valid:
        st.error(message)
        st.stop()

    # Load dataset
    df = load_dataset(uploaded_file)

    valid, message = DataValidator.validate_dataframe(df)

    if not valid:
        st.error(message)
        st.stop()

    # Dataset profile
    profiler = DataProfiler(df)
    profile = profiler.generate_profile()

    # Dashboard
    show_dashboard(profile)

    # Preview
    st.subheader("📄 Dataset Preview")

    st.dataframe(
        df,
        use_container_width=True,
        height=400
    )

    st.divider()

    st.subheader("💬 AI Business Intelligence Copilot")

    initialize_chat()

    orchestrator = AIOrchestrator(df)

    # Display previous messages
    for message in get_messages():

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User Input
    question = st.chat_input(
        "Ask anything about your dataset..."
    )

    if question:

        with st.chat_message("user"):
            st.markdown(question)

        response = orchestrator.process(question)

        with st.chat_message("assistant"):

            # -------------------------------
            # Text Response
            # -------------------------------
            if response["type"] == "text":

                st.markdown(response["data"])

            # -------------------------------
            # Chart Response
            # -------------------------------
            elif response["type"] == "chart":

                st.markdown(response["explanation"])

                st.plotly_chart(
                    response["figure"],
                    use_container_width=True
                )
                st.download_button(
                    "Download Chart (HTML)",
                    response["figure"].to_html(),
                    "chart.html",
                    mime="text/html"
                    )

            # -------------------------------
            # Analysis / Filter Response
            # -------------------------------
            elif response["type"] == "analysis":

                st.markdown(response["explanation"])

                st.divider()

                st.subheader("📊 Result")

                result = response["result"]

                if hasattr(result, "shape"):

                    st.dataframe(
                        result,
                        use_container_width=True
                    )

                    csv = result.to_csv(index=False).encode("utf-8")

                    st.download_button(
                        label="⬇ Download Result as CSV",
                        data=csv,
                        file_name="analysis_result.csv",
                        mime="text/csv"
                    )

                else:

                    st.metric(
                        "Value",
                        result
                    )

# --------------------------------------------------
# No Dataset
# --------------------------------------------------
else:

    st.info(
        "📂 Upload a CSV or Excel dataset to get started."
    )