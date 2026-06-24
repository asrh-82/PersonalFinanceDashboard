import streamlit as st


def configure_page() -> None:
    st.set_page_config(
        page_title="Personal Finance Dashboard",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def apply_custom_styles() -> None:
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #EEF4FF 0%, #F8FAFC 100%);
            border-right: 1px solid #D7E3F8;
        }

        h2, h3 {
            letter-spacing: -0.02em;
            color: #172033;
        }

        [data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #D7E3F8;
            border-left: 4px solid #2563EB;
            border-radius: 14px;
            padding: 1rem;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.06);
        }

        [data-testid="stMetricLabel"] {
            color: #64748B;
        }

        [data-testid="stMetricValue"] {
            color: #1D4ED8;
        }

        div[data-testid="stMarkdownContainer"] p {
            color: #334155;
        }

        .empty-card {
            border: 1px solid #D7E3F8;
            border-radius: 14px;
            padding: 1.25rem;
            background: #FFFFFF;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.06);
        }

        .empty-card-title {
            font-weight: 650;
            color: #1D4ED8;
            margin-bottom: 0.25rem;
        }

        .empty-card-body {
            color: #64748B;
            margin: 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

def render_sidebar() -> None:
    with st.sidebar:
        st.markdown("### Personal Finance")
        st.caption("Dashboard")

        st.divider()

        st.markdown("**Main**")
        st.markdown("Dashboard")
        st.markdown("Setup")
        st.markdown("Budget")

        st.divider()

        st.markdown("**Analysis**")
        st.markdown("Expected vs Actual")
        st.markdown("Scenarios")
        st.markdown("Risk Simulation")