import streamlit as st

from utils.model_loader import load_model
from utils.ui import apply_theme, icon_card, metric_card, sidebar_brand

st.set_page_config(
    page_title="PneumoAI | Research Assistant",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="expanded",
)

CLASS_NAMES = ("Normal", "Pneumonia")
CLASS_MAPPING_VERIFIED = False


@st.cache_resource(show_spinner=False)
def get_model():
    return load_model()


def inject_styles() -> None:
    apply_theme()


def main() -> None:
    st.markdown(
        '<div class="page-kicker">Medical imaging / Research workspace</div>'
        '<div class="header-row"><h1>PneumoAI</h1>'
        '<span class="prototype-badge">Academic research</span></div>'
        '<p>Vision Transformer-based chest X-ray classification with hard-negative-aware learning.</p>',
        unsafe_allow_html=True,
    )
    intro, visual = st.columns([1.2, 1], gap="large")
    with intro:
        st.markdown(
            '<div class="intro-panel"><h2>Explore the E5 research model</h2>'
            '<p>PneumoAI supports image-level research exploration of a hard-negative-aware '
            'Vision Transformer for Normal and Pneumonia classification.</p></div>',
            unsafe_allow_html=True,
        )
        if st.button("Analyze an X-ray", type="primary"):
            st.switch_page("pages/1_AI_Prediction.py")
    with visual:
        st.markdown(
            '<div class="card"><div class="card-icon">◉</div><h3>Image analysis workflow</h3>'
            '<p>From image upload to model output.</p>'
            '<div class="progression"><span class="progression-step">Input</span>→'
            '<span class="progression-step">CLAHE</span>→'
            '<span class="progression-step active">E5 ViT</span>→'
            '<span class="progression-step">Output</span></div></div>',
            unsafe_allow_html=True,
        )

    st.subheader("Model Performance")
    columns = st.columns(4)
    for column, (label, value) in zip(
        columns,
        [
            ("Accuracy", "89.26%"),
            ("Sensitivity", "98.21%"),
            ("Specificity", "74.36%"),
            ("ROC-AUC", "97.25%"),
        ],
    ):
        with column:
            metric_card(label, value)
    st.markdown(
        '<p class="section-caption">Recorded results from the project\'s independent test set. '
        "Performance on new images may differ.</p>",
        unsafe_allow_html=True,
    )
    if not CLASS_MAPPING_VERIFIED:
        st.markdown(
            '<div class="notice">Class order is configured as Normal (index 0), Pneumonia '
            '(index 1) from the supplied project specification. Training metadata was not '
            "available in this workspace to independently verify the mapping.</div>",
            unsafe_allow_html=True,
        )

    st.subheader("Research highlights")
    first, second, third = st.columns(3)
    with first:
        icon_card("◈", "Vision Transformer", "ViT-Base/16 pretrained backbone adapted for two-class chest X-ray classification.")
    with second:
        icon_card("⌁", "Hard-Negative Learning", "Fine-tuning designed to improve the separation of difficult Normal images from Pneumonia predictions.")
    with third:
        icon_card("▣", "Experimental Evaluation", "Five experiments compare baseline classification, augmentation, class weighting, supervised contrastive learning, and hard-negative-aware fine-tuning.")

    st.subheader("Reducing false-positive predictions")
    insight = st.columns(4)
    for column, label, value in zip(
        insight,
        ["E3 false positives", "E5 false positives", "E3 specificity", "E5 specificity"],
        ["91", "60", "61.11%", "74.36%"],
    ):
        with column:
            metric_card(label, value)
    st.caption(
        "Recorded experimental results suggest improved specificity from E3 to E5; this is not "
        "clinical validation or a claim of statistical significance."
    )

    st.subheader("Research progression")
    st.markdown(
        '<div class="progression"><span class="progression-step">E1 · Baseline</span>→'
        '<span class="progression-step">E2 · Augmentation</span>→'
        '<span class="progression-step">E3 · Class Weighting</span>→'
        '<span class="progression-step">E4 · SupCon</span>→'
        '<span class="progression-step active">E5 · Hard Negatives</span></div>',
        unsafe_allow_html=True,
    )
    st.caption("E5 is the latest recorded experiment; this does not indicate clinical approval.")


if __name__ == "__main__":
    inject_styles()
    sidebar_brand(bool(st.session_state.get("model_loaded", False)))
    navigation = st.navigation(
        {
            "Research": [
                st.Page(main, title="Overview", icon=":material/dashboard:"),
                st.Page("pages/1_AI_Prediction.py", title="AI Prediction", icon=":material/biotech:"),
            ],
            "Evaluation": [
                st.Page("pages/2_Model_Performance.py", title="Model Performance", icon=":material/analytics:"),
                st.Page("pages/3_Methodology.py", title="Methodology", icon=":material/account_tree:"),
            ],
            "Project": [
                st.Page("pages/4_About_Project.py", title="About Project", icon=":material/info:"),
            ],
        },
        position="sidebar",
    )
    navigation.run()