import streamlit as st

from ui.layout import configure_page, render_sidebar, apply_custom_styles
from ui.components import metric_row, section_title, empty_state


def main() -> None:
    configure_page()
    apply_custom_styles()
    render_sidebar()

    st.markdown("## Dashboard")

    metric_row(
        [
            ("Monthly income", "$0"),
            ("Monthly expenses", "$0"),
            ("Net cash flow", "$0"),
            ("Savings runway", "0 months"),
        ]
    )

    section_title("Overview")
    empty_state("No budget data yet", "Add income, expenses, and savings to generate the first dashboard.")

    section_title("Next steps")
    st.markdown(
        """
        - Set up household income
        - Add fixed and variable expenses
        - Enter last month actuals
        - Build the first monthly forecast
        """
    )


if __name__ == "__main__":
    main()