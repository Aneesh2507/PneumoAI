import hashlib

import plotly.graph_objects as go
import streamlit as st

from app import CLASS_MAPPING_VERIFIED, CLASS_NAMES, get_model
from utils.inference import predict
from utils.preprocessing import read_image
from utils.ui import card, page_header

page_header(
    "Image analysis",
    "Chest X-ray Analysis",
    "Upload a chest X-ray to explore the output of the trained E5 research model.",
)
st.caption("Model identifier: ViT-Base/16 · E5")
st.markdown(
    '<div class="notice">This application is an academic research prototype, not a medical '
    "diagnostic device. Predictions may be incorrect and must not be used to make clinical "
    "decisions. Consult a qualified healthcare professional for medical interpretation.</div>",
    unsafe_allow_html=True,
)
if not CLASS_MAPPING_VERIFIED:
    st.markdown(
        '<div class="notice">Class order is configured as Normal (index 0), Pneumonia (index 1) '
        "from the supplied project specification; training metadata was not available to verify it.</div>",
        unsafe_allow_html=True,
    )

left, right = st.columns([1, 1], gap="large")
with left:
    st.subheader("Image input")
    st.markdown("**Upload chest X-ray**")
    st.caption("Add a clear chest X-ray image to begin an image-level analysis.")
    uploaded = st.file_uploader(
        "Choose a JPG, JPEG, or PNG file",
        type=["jpg", "jpeg", "png"],
        label_visibility="visible",
    )
    st.caption("Supported formats: JPG, JPEG, PNG · Maximum size: 10 MB")

if uploaded is not None:
    upload_key = hashlib.sha256(uploaded.getvalue()).hexdigest()
    if st.session_state.get("upload_key") != upload_key:
        st.session_state.pop("prediction", None)
        st.session_state["upload_key"] = upload_key
    try:
        image = read_image(uploaded.getvalue())
    except ValueError as exc:
        st.error(str(exc))
    else:
        with left:
            st.image(image, caption="Uploaded image", use_container_width=True)
            st.caption(f"{uploaded.name} · {image.width} × {image.height} px")
            if st.button("Start over", use_container_width=True):
                st.session_state.pop("prediction", None)
                st.session_state.pop("upload_key", None)
                st.rerun()
        with right:
            st.subheader("Analysis result")
            if "prediction" not in st.session_state and st.button(
                "Run prediction", type="primary", use_container_width=True
            ):
                try:
                    with st.spinner("Loading the E5 model and running inference..."):
                        model, device = get_model()
                        result = predict(model, device, image, CLASS_NAMES)
                except (FileNotFoundError, TypeError, RuntimeError, OSError) as exc:
                    st.error(f"Prediction could not be completed: {exc}")
                else:
                    st.session_state["prediction"] = (result, device.type)
                    st.session_state["model_loaded"] = True
                    st.rerun()
            if "prediction" in st.session_state:
                result, device_type = st.session_state["prediction"]
                st.markdown(
                    f'<div class="result-card"><div class="result-label">Predicted class</div>'
                    f'<div class="result-value">{result["label"]}</div></div>',
                    unsafe_allow_html=True,
                )
                st.caption(
                    f"Device: {device_type} · Scores are model outputs, not clinically calibrated probabilities."
                )
                chart = go.Figure(
                    go.Bar(
                        x=[value * 100 for value in result["probabilities"]],
                        y=list(CLASS_NAMES),
                        orientation="h",
                        marker_color=["#A3AAA0", "#245C45"],
                        text=[f"{value * 100:.2f}%" for value in result["probabilities"]],
                        textposition="auto",
                    )
                )
                chart.update_layout(
                    title="Model output scores",
                    xaxis_title="Softmax score (%)",
                    xaxis_range=[0, 100],
                    height=290,
                    margin=dict(l=10, r=10, t=50, b=10),
                    paper_bgcolor="white",
                    plot_bgcolor="white",
                    font=dict(color="#202820"),
                )
                st.plotly_chart(chart, use_container_width=True)
                st.caption(
                    "This is an image-level research classification output and does not replace "
                    "clinical examination, radiology review, or medical advice."
                )
            else:
                st.markdown(
                    '<div class="empty-state"><div class="empty-state-icon">◉</div>'
                    '<b>Your analysis will appear here.</b><br>Upload an image to begin.</div>',
                    unsafe_allow_html=True,
                )
else:
    with right:
        st.subheader("Analysis result")
        st.markdown(
            '<div class="empty-state"><div class="empty-state-icon">◉</div>'
            '<b>Your analysis will appear here.</b><br>Upload an image to begin.</div>',
            unsafe_allow_html=True,
        )

st.subheader("Analysis details")
details = st.columns(3)
with details[0]:
    card("Preprocessing", "Grayscale conversion, CLAHE enhancement, 224 × 224 resize, and normalization.")
with details[1]:
    card("Model", "E5 Hard-Negative-Aware Vision Transformer using the preserved research checkpoint.")
with details[2]:
    card("Output", "Binary image-level classification with Normal and Pneumonia model output scores.")
st.caption(
    "Uploaded images are processed in memory for this Streamlit session and are not saved by this application."
)
