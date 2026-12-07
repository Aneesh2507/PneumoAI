import streamlit as st
from utils.ui import card, page_header

page_header("Research protocol", "Methodology", "A concise view of the E1–E5 experimental progression.")

steps = [
    "Dataset",
    "Preprocessing",
    "ViT Backbone",
    "E1 Baseline",
    "E2 Augmentation",
    "E3 Class Weighting",
    "E4 SupCon",
    "E5 Hard-Negative Fine-Tuning",
    "Independent Test Evaluation",
]
st.markdown(
    '<div class="progression">'
    + "→".join(
        f'<span class="progression-step{" active" if index == len(steps) else ""}">'
        f"{index:02d} · {step}</span>"
        for index, step in enumerate(steps, 1)
    )
    + "</div>",
    unsafe_allow_html=True,
)

st.subheader("Method components")
components = st.columns(3)
for column, title, body in zip(
    components,
    ["Dataset and splitting", "Image preprocessing", "Model architecture"],
    [
        "A public chest X-ray dataset is split into training, validation, and an independent test set.",
        "Grayscale conversion, CLAHE enhancement, resize to 224 × 224, and normalization.",
        "Grayscale two-class ViT-Base/16 used for the E5 experiment.",
    ],
):
    with column:
        card(title, body)

more_components = st.columns(3)
for column, title, body in zip(
    more_components,
    ["Training strategy", "Hard-negative selection", "Evaluation metrics"],
    [
        "Augmentation, class weighting, supervised contrastive learning, and hard-negative-aware fine-tuning.",
        "Difficult Normal training images are selected from E3 Pneumonia scores and used during E5 fine-tuning.",
        "Independent-test accuracy, precision, recall, specificity, F1-score, and ROC-AUC.",
    ],
):
    with column:
        card(title, body)

st.subheader("Hard-negative analysis")
st.write(
    "Hard negatives are difficult Normal training examples that E3 assigned comparatively "
    "high Pneumonia probabilities. Selection used training images, not independent test images."
)
columns = st.columns(5)
for column, label, value in zip(
    columns,
    [
        "Normal training images",
        "Selected hard negatives",
        "Percentage selected",
        "Minimum probability",
        "Maximum probability",
    ],
    ["1,079", "215", "19.93%", "0.3180", "0.7117"],
):
    with column:
        st.metric(label, value)
st.metric("Mean pneumonia probability among selected hard negatives", "0.4080")

st.info(
    "The deployed inference pipeline uses grayscale conversion, CLAHE (clip limit 2.0, "
    "8×8 tiles), 224×224 resize, and mean 0.5 / standard deviation 0.5 normalization. "
    "The original training source was not present in this workspace, so these values remain "
    "an explicit assumption from the supplied project specification."
)
