
import streamlit as st

st.set_page_config(
    page_title="NeuroVision AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #080d1b 0%, #0b1224 50%, #10162b 100%);
    color: #f1f5f9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

[data-testid="stSidebar"] {
    background: #0b1120;
    border-right: 1px solid #1e293b;
}

.hero {
    background: linear-gradient(120deg, #111c35, #172044);
    border: 1px solid #26365d;
    border-radius: 24px;
    padding: 32px;
    margin-bottom: 28px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.25);
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin-bottom: 8px;
    background: linear-gradient(90deg, #ffffff, #7dd3fc, #a5b4fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: #a5b4fc;
    font-size: 15px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    margin: 20px 0 14px 0;
    color: #e2e8f0;
}

.metric-card {
    background: linear-gradient(145deg, #111a2e, #141e35);
    border: 1px solid #263552;
    border-radius: 18px;
    padding: 22px;
    min-height: 125px;
}

.metric-label {
    color: #94a3b8;
    font-size: 13px;
    margin-bottom: 10px;
}

.metric-value {
    color: #e0f2fe;
    font-size: 28px;
    font-weight: 800;
}

.metric-note {
    color: #64748b;
    font-size: 12px;
    margin-top: 6px;
}

.upload-card {
    background: #10192c;
    border: 1px solid #263552;
    border-radius: 20px;
    padding: 24px;
}

.stButton > button {
    background: linear-gradient(90deg, #06b6d4, #6366f1);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.75rem 1.5rem;
    font-weight: 700;
    width: 100%;
    transition: 0.25s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(99,102,241,0.25);
    color: white;
}

.info-box {
    background: #10192c;
    border: 1px solid #263552;
    border-radius: 16px;
    padding: 18px;
    color: #cbd5e1;
}

.small-muted {
    color: #94a3b8;
    font-size: 13px;
}

div[data-testid="stFileUploader"] {
    background: #0c1426;
    border: 1px dashed #334155;
    border-radius: 14px;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## 🧠 NeuroVision AI")
    st.caption("AGE-AWARE MRI ANALYSIS")

    st.markdown("---")

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "🔬 MRI Analysis",
            "📊 Model Insights",
            "ℹ️ About Project"
        ]
    )

    st.markdown("---")
    st.markdown("### Model Status")
    st.success("Interface Ready")
    st.info("AI Model Connected • Age-Aware U-Net")

    st.markdown("---")
    st.caption("Academic Research Project")
    st.caption("AI • Deep Learning • Explainable AI")


# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <div class="hero-title">NeuroVision AI</div>
    <div class="hero-subtitle">
        Age-Aware Brain Tumour Detection using MRI Analysis
    </div>
    <br>
    <p style="color:#cbd5e1; font-size:15px;">
        Explore brain MRI segmentation through deep learning,
        age-aware analysis, and explainable AI visualizations.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------- DASHBOARD ----------
if page == "🏠 Dashboard":

    st.markdown('<div class="section-title">Project Overview</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("🧠", "AI Model", "Age-Aware U-Net", "Deep learning segmentation"),
        ("👤", "Age Input", "Age in Years", "Patient-specific input"),
        ("🔍", "Explainability", "Grad-CAM", "Visual attention map"),
        ("📡", "System Status", "Ready", "Interface initialized")
    ]

    for col, item in zip([c1, c2, c3, c4], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{item[0]} {item[1]}</div>
                <div class="metric-value">{item[2]}</div>
                <div class="metric-note">{item[3]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">What can NeuroVision AI do?</div>',
                unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="info-box">
            <h3>🔬 MRI Segmentation</h3>
            <p>Analyze MRI images and visualize predicted tumour regions.</p>
            <p class="small-muted">Multi-class segmentation using U-Net architecture.</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="info-box">
            <h3>✨ Explainable AI</h3>
            <p>Explore Grad-CAM visualizations to understand model attention.</p>
            <p class="small-muted">Designed to support model interpretability.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🚀 Open MRI Analysis"):
        st.session_state["page_request"] = "🔬 MRI Analysis"
        st.info("Select MRI Analysis from the sidebar to continue.")



# ---------- MRI ANALYSIS ----------
elif page == "🔬 MRI Analysis":

    import io
    import os
    import sys
    import numpy as np
    import matplotlib.pyplot as plt

    PROJECT_DIR = str(
        os.path.dirname(os.path.abspath(__file__))
    )

    DEFAULT_NPZ_PATH = os.path.join(
        PROJECT_DIR,
        "brain_tumor_training_data.npz"
    )

    if PROJECT_DIR not in sys.path:
        sys.path.insert(0, PROJECT_DIR)

    from prediction_utils import load_age_aware_model, predict_mri, generate_gradcam

    st.markdown(
        '<div class="section-title">MRI Analysis Workspace</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-box">
        Upload a prepared 4-channel MRI NPZ file and enter the patient's age
        to generate an age-aware tumour segmentation.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1.4])

    with col1:
        st.markdown("### Patient Information")

        age = st.number_input(
            "Patient Age (years)",
            min_value=0.0,
            max_value=120.0,
            value=10.0,
            step=1.0
        )

        st.caption(
            "Age is normalized internally using the model's training statistics."
        )

        st.markdown("### MRI Upload")

        input_mode = st.radio(
            "Choose MRI input type",
            [
                "Drive / NPZ dataset",
                "Upload 4 MRI images",
                "Upload MRI ZIP"
            ],
            key="mri_input_mode"
        )

        selected_index = 0
        mri_array = None
        ground_truth = None
        file_error = None

        if input_mode == "Drive / NPZ dataset":

            uploaded_file = st.file_uploader(
                "Choose a prepared MRI NPZ file",
                type=["npz"],
                help=(
                    "The file must contain a 128×128×4 MRI array "
                    "under the key 'mri' or 'X'."
                ),
                key="npz_uploader"
            )

            if uploaded_file is not None or os.path.exists(DEFAULT_NPZ_PATH):
                try:
                    npz_source = (
                        io.BytesIO(uploaded_file.getvalue())
                        if uploaded_file is not None
                        else DEFAULT_NPZ_PATH
                    )

                    npz_data = np.load(
                        npz_source,
                        allow_pickle=False
                    )

                    if "mri" in npz_data.files:
                        mri_data = np.asarray(npz_data["mri"])

                        if mri_data.ndim == 4:
                            if mri_data.shape[0] == 1:
                                mri_array = mri_data[0]
                            else:
                                selected_index = st.number_input(
                                    "MRI sample index",
                                    min_value=0,
                                    max_value=int(mri_data.shape[0] - 1),
                                    value=0,
                                    step=1,
                                    key="mri_sample_index"
                                )
                                mri_array = mri_data[int(selected_index)]

                        elif mri_data.ndim == 3:
                            mri_array = mri_data

                    elif "X" in npz_data.files:
                        X_data = npz_data["X"]

                        if X_data.ndim == 4:
                            selected_index = st.number_input(
                                "MRI sample index",
                                min_value=0,
                                max_value=int(X_data.shape[0] - 1),
                                value=0,
                                step=1,
                                key="mri_sample_index"
                            )

                            mri_array = np.asarray(
                                X_data[int(selected_index)]
                            )

                            if "Y" in npz_data.files:
                                ground_truth = np.asarray(
                                    npz_data["Y"][int(selected_index)]
                                )

                        elif X_data.ndim == 3:
                            mri_array = np.asarray(X_data)

                            if "Y" in npz_data.files:
                                ground_truth = np.asarray(npz_data["Y"])

                        else:
                            raise ValueError(
                                "The X array must have shape "
                                "(128,128,4) or (N,128,128,4)."
                            )

                    else:
                        raise ValueError(
                            "NPZ must contain an array named 'mri' or 'X'."
                        )

                    npz_data.close()

                    if mri_array is not None and mri_array.shape != (128, 128, 4):
                        raise ValueError(
                            f"Expected MRI shape (128,128,4), "
                            f"received {mri_array.shape}."
                        )

                    if uploaded_file is not None:
                        st.success("Uploaded 4-channel MRI loaded successfully.")
                    else:
                        st.success("Drive dataset loaded successfully.")

                except Exception as error:
                    file_error = str(error)
                    st.error(f"Could not read MRI file: {file_error}")

        elif input_mode == "Upload MRI ZIP":

            import sys

            if PROJECT_DIR not in sys.path:
                sys.path.insert(0, PROJECT_DIR)

            from zip_mri_loader import load_mri_from_zip

            st.markdown("### Upload MRI ZIP")

            st.info(
                "Upload one ZIP containing T1c, T1n, "
                "T2f/FLAIR and T2w images."
            )

            uploaded_zip = st.file_uploader(
                "Choose MRI ZIP file",
                type=["zip"],
                key="mri_zip_uploader"
            )

            if uploaded_zip is not None:
                try:
                    mri_array = load_mri_from_zip(uploaded_zip)

                    st.success(
                        "All four MRI modalities loaded successfully!"
                    )

                    st.write("MRI input shape:", mri_array.shape)

                except Exception as error:
                    mri_array = None
                    st.error(f"ZIP processing failed: {error}")

            else:
                st.info("Please upload your MRI ZIP file.")

        else:
            st.warning(
                "Experimental input: upload four MRI images from the same "
                "patient and same slice. JPG/PNG preprocessing may differ "
                "from the original training data."
            )

            from PIL import Image

            t1c_file = st.file_uploader(
                "1. Upload T1c image",
                type=["jpg", "jpeg", "png"],
                key="upload_t1c"
            )

            t1n_file = st.file_uploader(
                "2. Upload T1n image",
                type=["jpg", "jpeg", "png"],
                key="upload_t1n"
            )

            t2f_file = st.file_uploader(
                "3. Upload T2f / FLAIR image",
                type=["jpg", "jpeg", "png"],
                key="upload_t2f"
            )

            t2w_file = st.file_uploader(
                "4. Upload T2w image",
                type=["jpg", "jpeg", "png"],
                key="upload_t2w"
            )

            image_files = [
                t1c_file,
                t1n_file,
                t2f_file,
                t2w_file
            ]

            if all(image_file is not None for image_file in image_files):
                try:
                    processed_channels = []

                    for image_file in image_files:
                        image = Image.open(image_file).convert("L")

                        image = image.resize(
                            (128, 128),
                            Image.Resampling.BILINEAR
                        )

                        image_array = np.asarray(
                            image,
                            dtype=np.float32
                        ) / 255.0

                        processed_channels.append(image_array)

                    mri_array = np.stack(
                        processed_channels,
                        axis=-1
                    ).astype(np.float32)

                    st.success(
                        "All four MRI images loaded and combined successfully."
                    )

                    st.caption(
                        "Channel order: T1c, T1n, T2f (FLAIR), T2w"
                    )

                except Exception as error:
                    mri_array = None
                    st.error(f"Could not process uploaded images: {error}")

            else:
                st.info("Please upload all four MRI modality images.")

        st.markdown("<br>", unsafe_allow_html=True)

        predict_button = st.button(
            "🧠 Analyze MRI",
            use_container_width=True
        )

    with col2:
        st.markdown("### MRI Analysis Results")

        if predict_button:
            if mri_array is None:
                if not os.path.exists(DEFAULT_NPZ_PATH) and uploaded_file is None:
                    st.warning("The MRI dataset was not found in Google Drive.")
                else:
                    st.error("The MRI file does not contain a valid MRI array.")

            else:
                try:
                    with st.spinner("Loading model and analyzing MRI..."):

                        @st.cache_resource
                        def get_model():
                            return load_age_aware_model()

                        model = get_model()

                        result = predict_mri(
                            model=model,
                            mri_array=mri_array,
                            age_years=float(age)
                        )

                        predicted_mask = result["mask"]

                        gradcam_heatmap = generate_gradcam(
                            model=model,
                            mri_array=mri_array,
                            age_years=float(age)
                        )

                    st.success("MRI segmentation completed!")

                    metric1, metric2 = st.columns(2)

                    metric1.metric(
                        "Patient Age",
                        f"{age:.1f} years"
                    )

                    metric2.metric(
                        "Predicted Tumour Pixels",
                        f"{result['tumour_pixels']:,}"
                    )

                    # Additional tumour statistics
                    total_pixels = predicted_mask.size
                    tumour_percentage = (
                        np.count_nonzero(predicted_mask > 0)
                        / total_pixels
                    ) * 100

                    metric3, metric4 = st.columns(2)

                    metric3.metric(
                        "Predicted Image Area",
                        f"{tumour_percentage:.2f}%"
                    )

                    metric4.metric(
                        "MRI Image Dimensions",
                        "128 × 128"
                    )

                    st.markdown("#### Predicted Class Distribution")

                    class_counts = {
                        f"Class {label}": int(
                            np.count_nonzero(predicted_mask == label)
                        )
                        for label in np.unique(predicted_mask)
                        if label != 0
                    }

                    if class_counts:
                        st.bar_chart(class_counts)
                    else:
                        st.info("No foreground segmentation pixels predicted.")

                    # MRI modality previews
                    st.markdown("#### MRI Modality Previews")

                    modality_names = [
                        "T1c",
                        "T1n",
                        "T2f / FLAIR",
                        "T2w"
                    ]

                    modality_columns = st.columns(4)

                    for index, modality in enumerate(modality_names):
                        with modality_columns[index]:
                            st.image(
                                mri_array[:, :, index],
                                caption=modality,
                                clamp=True,
                                use_container_width=True
                            )

                    st.markdown("#### Segmentation Visualization")

                    fig, axes = plt.subplots(
                        1, 4,
                        figsize=(20, 5)
                    )

                    mri_display = mri_array[:, :, 0]

                    axes[0].imshow(
                        mri_display,
                        cmap="gray"
                    )
                    axes[0].set_title("MRI Input")

                    axes[1].imshow(
                        predicted_mask,
                        cmap="nipy_spectral",
                        vmin=0,
                        vmax=4
                    )
                    axes[1].set_title("Predicted Segmentation")

                    axes[2].imshow(
                        mri_display,
                        cmap="gray"
                    )
                    axes[2].imshow(
                        predicted_mask,
                        cmap="nipy_spectral",
                        alpha=0.45,
                        vmin=0,
                        vmax=4
                    )
                    axes[2].set_title("Tumour Overlay")

                    # Grad-CAM explanation
                    axes[3].imshow(
                        mri_display,
                        cmap="gray"
                    )

                    axes[3].imshow(
                        gradcam_heatmap,
                        cmap="jet",
                        alpha=0.45
                    )

                    axes[3].set_title("Grad-CAM Explanation")

                    for ax in axes:
                        ax.axis("off")

                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close(fig)

                    # Downloadable prediction report
                    import sys

                    if PROJECT_DIR not in sys.path:
                        sys.path.insert(0, PROJECT_DIR)

                    from pdf_report_generator import generate_prediction_pdf

                    st.markdown("### Download Prediction Report")

                    try:
                        pdf_bytes = generate_prediction_pdf(
                            age=float(age),
                            result=result,
                            mri_array=mri_array,
                            predicted_mask=predicted_mask,
                            gradcam_heatmap=gradcam_heatmap
                        )

                        # Save PDF directly to Google Drive
                        from pathlib import Path
                        reports_dir = Path(PROJECT_DIR) / "generated_reports"
                        reports_dir.mkdir(parents=True, exist_ok=True)

                        saved_pdf_path = reports_dir / "NeuroVision_MRI_Prediction_Report.pdf"
                        saved_pdf_path.write_bytes(pdf_bytes)

                        st.success("PDF report Google Drive mein save ho gayi!")
                        st.info(f"Saved at: {saved_pdf_path}")

                        import base64
                        import streamlit.components.v1 as components

                        pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

                        download_html = f"""
                        <div style="padding:8px 0;">
                          <a href="data:application/pdf;base64,{pdf_base64}"
                             download="NeuroVision_MRI_Prediction_Report.pdf"
                             style="
                               display:block;
                               width:100%;
                               box-sizing:border-box;
                               padding:12px;
                               background:#ff4b4b;
                               color:white;
                               text-align:center;
                               text-decoration:none;
                               border-radius:8px;
                               font-weight:600;
                               font-family:Arial,sans-serif;
                             ">
                             📄 Download MRI Prediction Report
                          </a>
                        </div>
                        """

                        components.html(download_html, height=65)

                    except Exception as pdf_error:
                        st.error(
                            f"Could not generate PDF report: {pdf_error}"
                        )

                    if ground_truth is not None:
                        if ground_truth.shape == (128, 128):

                            gt_tumour = ground_truth > 0
                            pred_tumour = predicted_mask > 0

                            intersection = np.sum(
                                gt_tumour & pred_tumour
                            )

                            gt_pixels = np.sum(gt_tumour)
                            pred_pixels = np.sum(pred_tumour)

                            dice = (
                                2.0 * intersection
                                / (gt_pixels + pred_pixels + 1e-7)
                            )

                            st.metric(
                                "Ground-Truth Binary Tumour Dice",
                                f"{dice:.4f}"
                            )

                            st.caption(
                                "Dice is shown only when a matching "
                                "ground-truth mask is present."
                            )

                    st.info(
                        "This is an academic research prototype. "
                        "It is not a medical diagnosis."
                    )

                except Exception as error:
                    st.error(f"Prediction failed: {error}")

        else:
            st.markdown("""
            <div class="info-box" style="text-align:center; padding:50px 20px;">
                <div style="font-size:55px;">🧠</div>
                <h3 style="color:#cbd5e1;">MRI Visualization Area</h3>
                <p class="small-muted">
                    Original MRI • Predicted Mask • Tumour Overlay
                </p>
            </div>
            """, unsafe_allow_html=True)

            st.warning(
                "Upload a prepared 4-channel MRI NPZ file "
                "and click Analyze MRI to run the model."
            )




# ---------- MODEL INSIGHTS ----------
elif page == "📊 Model Insights":

    st.markdown(
        '<div class="section-title">Model Performance Insights</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-box">
        Comparative evaluation of Standard U-Net, Age-Aware U-Net,
        and Improved Age-Aware U-Net using patient-wise validation results.
    </div>
    """, unsafe_allow_html=True)

    # Overall binary tumour Dice comparison
    st.markdown("### Overall Model Comparison")

    c1, c2, c3 = st.columns(3)

    values = [
        ("Standard U-Net", "0.7163", "Mean Patient Dice"),
        ("Age-Aware U-Net", "0.7645", "Mean Patient Dice"),
        ("Improved Age-Aware", "0.7443", "Mean Patient Dice")
    ]

    for col, item in zip([c1, c2, c3], values):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{item[0]}</div>
                <div class="metric-value">{item[1]}</div>
                <div class="metric-note">{item[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <h3>Key Observation</h3>
        <p>
        Age-Aware U-Net achieved a mean patient-wise binary tumour
        Dice score of 0.7645, compared with 0.7163 for Standard U-Net.
        This represents an improvement of 4.82 percentage points
        in this validation experiment.
        </p>
        <p class="small-muted">
        These results represent the current validation experiment,
        not independent external testing.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Binary Dice chart
    st.markdown("### Binary Tumour Dice Comparison")

    import pandas as pd

    dice_data = pd.DataFrame({
        "Mean Patient Dice": [0.7163, 0.7645, 0.7443]
    }, index=[
        "Standard U-Net",
        "Age-Aware U-Net",
        "Improved Age-Aware U-Net"
    ])

    st.bar_chart(dice_data)

    # Age group comparison
    st.markdown("---")
    st.markdown("### Age-Group-Wise Performance")

    age_data = pd.DataFrame({
        "Standard U-Net": [0.6489, 0.7101, 0.7743, 0.7753],
        "Age-Aware U-Net": [0.7039, 0.7701, 0.8072, 0.7741],
        "Improved Age-Aware": [0.6819, 0.7451, 0.7976, 0.7389]
    }, index=["Below 6", "6–12", "12–18", "18+"])

    st.dataframe(
        age_data.style.format("{:.4f}"),
        use_container_width=True
    )

    st.bar_chart(age_data)

    st.caption(
        "Patient counts: Below 6 = 6, 6–12 = 10, "
        "12–18 = 7, 18+ = 1. The 18+ result is exploratory "
        "because it contains only one patient."
    )

    # Multi-class performance
    st.markdown("---")
    st.markdown("### Multi-Class Segmentation Performance")

    multiclass_data = pd.DataFrame({
        "Macro Dice": [0.3991, 0.4776, 0.4443],
        "Macro IoU": [0.2660, 0.3258, 0.2915]
    }, index=[
        "Standard U-Net",
        "Age-Aware U-Net",
        "Improved Age-Aware U-Net"
    ])

    st.dataframe(
        multiclass_data.style.format("{:.4f}"),
        use_container_width=True
    )

    st.bar_chart(multiclass_data)

    # Research interpretation
    st.markdown("---")
    st.markdown("### Research Interpretation")

    st.markdown("""
    <div class="info-box">
        <h4>1. Binary Segmentation</h4>
        <p>
        Age-Aware U-Net achieved the highest mean patient-wise
        binary tumour Dice score among the three evaluated models.
        </p>

        <h4>2. Age-Group Analysis</h4>
        <p>
        Age-Aware U-Net showed higher Dice scores than Standard U-Net
        in the below-6, 6–12, and 12–18 groups. The 18+ group had
        only one patient, so its result should be interpreted cautiously.
        </p>

        <h4>3. Multi-Class Segmentation</h4>
        <p>
        Age-Aware U-Net also achieved the highest macro Dice and
        macro IoU among the evaluated models.
        </p>

        <h4>4. Important Limitation</h4>
        <p>
        These findings are based on the current validation experiment.
        Further evaluation on independent patients and external datasets
        is required before drawing broader conclusions.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ---------- ABOUT ----------
elif page == "ℹ️ About Project":

    st.markdown('<div class="section-title">About NeuroVision AI</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <h3>Project Title</h3>
        <p>AI-Based Brain Tumour Detection using Age-Aware MRI Analysis</p>

        <h3>Project Domain</h3>
        <p>Artificial Intelligence • Deep Learning • Medical Image Analysis</p>

        <h3>Core Technologies</h3>
        <p>Python, TensorFlow, Keras, Streamlit, OpenCV, Grad-CAM</p>

        <h3>Research Objective</h3>
        <p>
        To explore whether incorporating patient age into a deep learning
        segmentation model can improve brain tumour MRI segmentation,
        while providing visual explanations of model attention.
        </p>

        <br>
        <p class="small-muted">
        This is an academic research prototype and is not intended
        for clinical diagnosis or treatment decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ---------- FOOTER ----------
st.markdown("""
<br><br>
<div style="text-align:center; color:#64748b; font-size:12px;">
    NeuroVision AI • Academic Research Prototype<br>
    Age-Aware MRI Analysis • Explainable AI
</div>
""", unsafe_allow_html=True)
