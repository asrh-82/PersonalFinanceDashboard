import streamlit as st


def section_title(title: str) -> None:
    st.markdown(f"### {title}")


def metric_row(metrics: list[tuple[str, str]]) -> None:
    columns = st.columns(len(metrics))

    for column, (label, value) in zip(columns, metrics):
        column.metric(label=label, value=value)


def empty_state(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="empty-card">
            <div class="empty-card-title">{title}</div>
            <p class="empty-card-body">{body}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )