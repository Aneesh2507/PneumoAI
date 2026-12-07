import streamlit as st
from utils.ui import page_header

page_header("Project context", "About the Project", "Research scope, contribution, and limitations.")

st.markdown(
    '<div class="card"><h3>Improving Pneumonia Detection from Chest X-Ray Images Using '
    "Vision Transformers and Hard-Negative-Aware Learning</h3>"
    '<p>An academic investigation into whether hard-negative-aware fine-tuning can reduce '
    "false-positive predictions for difficult Normal images while retaining high recall.</p></div>",
    unsafe_allow_html=True,
)

st.markdown(
    """
### Problem statement
Pneumonia classification from chest X-rays can be affected by false-positive predictions,
especially for difficult Normal images. This project investigates whether hard-negative-aware
fine-tuning can reduce those false positives while retaining high recall.

### Aim and objectives
- Compare a baseline Vision Transformer with progressively refined training strategies.
- Study whether difficult Normal examples can improve specificity during fine-tuning.
- Report the recorded independent-test metrics without presenting them as clinical evidence.

### Dataset and model
The project uses a public chest X-ray dataset and a grayscale, two-class
`vit_base_patch16_224.augreg_in21k` architecture. The E1–E5 progression explores baseline
classification, augmentation, class weighting, supervised contrastive learning, and
hard-negative-aware fine-tuning.

### Research contribution
The project studies a practical hard-negative-aware fine-tuning strategy. It does not claim
that the concept is entirely novel or clinically validated.

### Experimental progression
E1 Baseline → E2 Augmentation → E3 Class Weighting → E4 SupCon → E5 Hard Negatives.

### Limitations and future work
- One public dataset and no external hospital validation.
- No clinical evaluation or prospective testing.
- Potential generalization limitations across devices, populations, and acquisition protocols.
- Hard-negative selection uses in-sample E3 predictions.
- Further reproducibility, calibration, and external validation are required.

### Safety
This is an academic research prototype, not a medical device. It must not be used to diagnose
or rule out pneumonia. Predictions may be incorrect; seek qualified healthcare advice.
"""
)
