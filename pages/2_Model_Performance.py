import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from utils.ui import metric_card, page_header

page_header("Evaluation dashboard", "Model Performance", "Recorded E1–E5 results from the project's independent test set.")

metrics = pd.DataFrame(
    [
        ["E1 — Baseline ViT", 78.85, 74.81, 99.74, 44.02, 85.49, 93.54],
        ["E2 — Data Augmentation", 81.73, 77.60, 99.49, 52.14, 87.19, 96.39],
        ["E3 — Class-Weighted ViT", 84.78, 80.92, 98.97, 61.11, 89.04, 96.89],
        ["E4 — ViT + SupCon", 84.29, 80.29, 99.23, 59.40, 88.76, 95.75],
        ["E5 — Hard-Negative-Aware ViT", 89.26, 86.46, 98.21, 74.36, 91.96, 97.25],
    ],
    columns=["Experiment", "Accuracy", "Precision", "Recall", "Specificity", "F1-score", "ROC-AUC"],
).set_index("Experiment")

st.subheader("E5 recorded metrics")
summary = st.columns(6)
for column, (label, value) in zip(
    summary,
    [("Accuracy", "89.26%"), ("Precision", "86.46%"), ("Recall", "98.21%"),
     ("Specificity", "74.36%"), ("F1-score", "91.96%"), ("ROC-AUC", "97.25%")],
):
    with column:
        metric_card(label, value)

st.caption("These are recorded independent-test results and do not guarantee performance on new images.")

st.subheader("Experiment comparison")
st.dataframe(
    metrics.style.format("{:.2f}%").set_properties(**{"text-align": "right"}),
    use_container_width=True,
)

left, right = st.columns(2)
with left:
    chart = px.bar(
        metrics.reset_index(),
        x="Experiment",
        y="Accuracy",
        text_auto=".2f",
        title="Accuracy comparison",
        color_discrete_sequence=["#245C45"],
    )
    chart.update_yaxes(range=[0, 100], title="Percentage", ticksuffix="%")
    chart.update_layout(template="simple_white", font=dict(color="#202820"), margin=dict(t=55, l=10, r=10, b=10))
    st.plotly_chart(chart, use_container_width=True)
with right:
    chart = px.bar(
        metrics.reset_index(),
        x="Experiment",
        y="Specificity",
        text_auto=".2f",
        title="Specificity comparison",
        color_discrete_sequence=["#92AC8E"],
    )
    chart.update_yaxes(range=[0, 100], title="Percentage", ticksuffix="%")
    chart.update_layout(template="simple_white", font=dict(color="#202820"), margin=dict(t=55, l=10, r=10, b=10))
    st.plotly_chart(chart, use_container_width=True)

long_metrics = metrics.reset_index().melt("Experiment", var_name="Metric", value_name="Percentage")
chart = px.line(
    long_metrics,
    x="Experiment",
    y="Percentage",
    color="Metric",
    markers=True,
    title="E1–E5 metric comparison",
    color_discrete_sequence=["#245C45", "#92AC8E", "#183D30", "#B77932", "#72796F", "#6F8F72"],
)
chart.update_yaxes(range=[0, 100], ticksuffix="%")
chart.update_layout(template="simple_white", font=dict(color="#202820"), margin=dict(t=55, l=10, r=10, b=10))
st.plotly_chart(chart, use_container_width=True)

st.subheader("Confusion matrices")
matrices = {
    "E3 — Class-Weighted ViT": [[143, 91], [4, 386]],
    "E4 — ViT + SupCon": [[139, 95], [3, 387]],
    "E5 — Hard-Negative-Aware ViT": [[174, 60], [7, 383]],
}
tabs = st.tabs(list(matrices))
for tab, (name, matrix) in zip(tabs, matrices.items()):
    with tab:
        figure = go.Figure(
            go.Heatmap(
                z=matrix,
                x=["Normal", "Pneumonia"],
                y=["Normal", "Pneumonia"],
                text=matrix,
                texttemplate="%{text}",
                colorscale=[[0, "#F0F3EC"], [0.5, "#B8CDB5"], [1, "#245C45"]],
                showscale=False,
            )
        )
        figure.update_layout(
            xaxis_title="Predicted class",
            yaxis_title="Actual class",
            height=350,
            template="simple_white",
            font=dict(color="#202820"),
        )
        st.plotly_chart(figure, use_container_width=True)

st.subheader("Research insight")
insight = st.columns(4)
for column, label, value in zip(
    insight,
    ["E3 false positives", "E5 false positives", "E3 specificity", "E5 specificity"],
    ["91", "60", "61.11%", "74.36%"],
):
    with column:
        metric_card(label, value)
st.markdown(
    '<div class="notice">The recorded results suggest improved specificity from E3 to E5, '
    "with a small decrease in recall. Statistical significance and external clinical validation "
    "are not claimed.</div>",
    unsafe_allow_html=True,
)
