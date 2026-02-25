import streamlit as st
from PIL import Image
from disease_info import disease_solutions, get_treatment
import os
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AgroDetect AI | Plant Disease Detection",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD CUSTOM CSS ----------------
css_path = os.path.join(os.path.dirname(__file__), "style.css")
with open(css_path, encoding='utf-8') as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- SIDEBAR NAVIGATION ----------------
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <img src="https://img.icons8.com/color/96/000000/leaf.png" width="64">
        <h2 class="sidebar-title">AgroDetect AI</h2>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")

    page = st.radio(
        "Navigation",
        ["🏠 Home", "🔍 Diagnostic Tool", "📚 Disease Library", "📈 System Info"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.info("💡 **Tip:** Clear, well-lit photos yield higher prediction accuracy.")

# ================================================================
#                        PAGE: HOME
# ================================================================
if page == "🏠 Home":
    st.markdown("""
    <div class="hero-section">
        <div class="hero-badge">🌿 AI-Powered Plant Pathology</div>
        <h1 class="hero-title">Empowering Agriculture<br>with Artificial Intelligence</h1>
        <p class="hero-subtitle">
            Detect plant diseases instantly from a single leaf photo.
            Powered by deep learning with industry-leading accuracy.
        </p>
        <div class="hero-stats">
            <div class="hero-stat">
                <span class="hero-stat-value">99.57%</span>
                <span class="hero-stat-label">Accuracy</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">38</span>
                <span class="hero-stat-label">Disease Classes</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">87K+</span>
                <span class="hero-stat-label">Training Images</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="eco-card">
            <div class="feature-icon">🚀</div>
            <h3>Instant Diagnosis</h3>
            <p>Upload a leaf photo and get AI-powered results in seconds. Our MobileNetV2 model is optimized for both speed and precision.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="eco-card">
            <div class="feature-icon">💊</div>
            <h3>Treatment Plans</h3>
            <p>Every detection comes with expert-curated treatment recommendations — actionable steps to protect and save your crops.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="eco-card">
            <div class="feature-icon">📊</div>
            <h3>Extensive Dataset</h3>
            <p>Trained on 87,000+ images from the Plant Village dataset covering Apple, Tomato, Potato, Corn, Grape, and 8 more crops.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="eco-card" style="text-align: center; margin-top: 12px;">
        <h3>🚀 Get Started</h3>
        <p>Navigate to the <strong>Diagnostic Tool</strong> in the sidebar to upload a leaf photo. Or explore the <strong>Disease Library</strong> to learn about common plant pathologies.</p>
    </div>
    """, unsafe_allow_html=True)

# ================================================================
#                    PAGE: DIAGNOSTIC TOOL
# ================================================================
elif page == "🔍 Diagnostic Tool":
    st.markdown("""
    <div class="section-header">
        <div class="section-icon">🔍</div>
        <h2>Plant Diagnostic Tool</h2>
    </div>
    """, unsafe_allow_html=True)

    col_upload, col_preview = st.columns([1, 1])

    with col_upload:
        st.markdown("##### 📤 Upload a Leaf Image")
        uploaded_file = st.file_uploader(
            "Drag and drop or click to browse (JPG, PNG)",
            type=["jpg", "png", "jpeg"],
            label_visibility="collapsed"
        )
        


    # Handle both real uploads and sample triggers
    final_image_data = uploaded_file if uploaded_file else st.session_state.get('uploaded_file')

    if final_image_data:
        image = Image.open(final_image_data)
        with col_preview:
            st.markdown("##### 🖼️ Preview")
            st.image(image, caption="Uploaded Specimen", use_container_width=True)

        if st.button("🚀 Analyze Plant Health"):
            with st.spinner("🧬 AI analyzing leaf patterns..."):
                try:
                    from utils.predictor import predict, processor
                    from utils.image_comparison import find_similar_images

                    time.sleep(1.5)

                    label, confidence, top3 = predict(image)

                    st.toast("Analysis Complete!", icon="✅")

                    res_col1, res_col2 = st.columns([1, 1])

                    with res_col1:
                        # Diagnosis result card
                        conf_color = "#66bb6a" if confidence > 0.8 else "#ffb74d" if confidence > 0.5 else "#ef5350"
                        st.markdown(f"""
                        <div class="result-diagnosis">
                            <h3>🎯 DIAGNOSIS</h3>
                            <div class="result-label">{label}</div>
                            <p style="color: #a5d6a7; margin-bottom: 8px;">
                                Confidence: <strong style="color: {conf_color};">{confidence:.2%}</strong>
                            </p>
                            <div class="confidence-bar-bg">
                                <div class="confidence-bar-fill" style="width: {confidence*100}%;"></div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                    with res_col2:
                        st.markdown('<div class="eco-card">', unsafe_allow_html=True)
                        st.markdown("##### 📊 Top Predictions")
                        for pred_label, pred_conf in top3:
                            st.markdown(f"""
                            <div class="prediction-item">
                                <span>{pred_label}</span>
                                <span style="font-weight: 700; color: #81C784 !important;">{pred_conf:.1%}</span>
                            </div>
                            """, unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)

                    # Treatment Section
                    solution = get_treatment(label)
                    st.markdown(f"""
                    <div class="treatment-card">
                        <h3>💊 Treatment Recommendation</h3>
                        <p>{solution}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    # Similar Images
                    with st.expander("📸 Dataset Reference (Similar Cases)"):
                        with st.spinner("Finding similar cases in dataset..."):
                            similar_images = find_similar_images(image, label, processor)
                            if similar_images:
                                s_cols = st.columns(len(similar_images))
                                for idx, sim_img in enumerate(similar_images):
                                    with s_cols[idx]:
                                        st.image(sim_img['path'], caption=f"Confidence: {sim_img['similarity']:.1%}", use_container_width=True)
                            else:
                                st.write("No matching cases found in current reference set.")

                except Exception as e:
                    st.error(f"Prediction Error: {e}")
                    st.info("Verify that the model weights are correctly placed in the `model/` directory.")

# ================================================================
#                    PAGE: DISEASE LIBRARY
# ================================================================
elif page == "📚 Disease Library":
    st.markdown("""
    <div class="section-header">
        <div class="section-icon">📚</div>
        <h2>Disease Library</h2>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<p style="color: #a5d6a7 !important; margin-bottom: 20px;">Browse common plant diseases and their recommended treatments.</p>', unsafe_allow_html=True)

    search_q = st.text_input("🔍 Search Diseases", placeholder="e.g. Tomato, Blight, Healthy...")

    filtered_diseases = {k: v for k, v in disease_solutions.items() if search_q.lower() in k.lower()}

    if not filtered_diseases:
        st.warning("No diseases match your search criteria.")
    else:
        sorted_keys = sorted(filtered_diseases.keys())

        for d_name in sorted_keys:
            with st.expander(f"🌿 {d_name}"):
                st.markdown(f"**Treatment Protocol:**")
                st.write(filtered_diseases[d_name])
                if "Healthy" in d_name:
                    st.markdown('<span class="badge-healthy">✅ Healthy — No action required</span>', unsafe_allow_html=True)
                else:
                    st.markdown('<span class="badge-attention">⚠️ Requires attention</span>', unsafe_allow_html=True)

# ================================================================
#                    PAGE: SYSTEM INFO
# ================================================================
elif page == "📈 System Info":
    st.markdown("""
    <div class="section-header">
        <div class="section-icon">📈</div>
        <h2>System Metrics</h2>
    </div>
    """, unsafe_allow_html=True)

    m_col1, m_col2, m_col3 = st.columns(3)

    with m_col1:
        st.metric("Model Precision", "99.57%")
        st.caption("Validation Accuracy")

    with m_col2:
        st.metric("Dataset Size", "87,867")
        st.caption("Total Training Images")

    with m_col3:
        st.metric("Model Size", "14.3 MB")
        st.caption("MobileNetV2 Weights")

    st.markdown("---")

    st.markdown("""
    <div class="eco-card">
        <h3>🛠️ Hardware Utilization</h3>
        <p>Model is currently running on <strong style="color: #81C784 !important;">CPU (x64 Optimization Active)</strong></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="eco-card">
        <h3>🌾 Supported Crops</h3>
        <p>Apple · Tomato · Potato · Corn · Grape · Cherry · Peach · Pepper · Blueberry · Raspberry · Soybean · Squash · Strawberry</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div class="app-footer">
    <p>AgroDetect AI v2.2.0 · Built for Agricultural Sustainability · Powered by MobileNetV2</p>
</div>
""", unsafe_allow_html=True)
