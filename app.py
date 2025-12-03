import streamlit as st
from image_features import extract_text_from_image
from match import get_best_tags

# Tag set to match against
DEFAULT_TAGS = [
    "shoes", "sneakers", "fashion", "electronics", "laptop",
    "phone", "clothing", "sports", "soccer", "luxury",
    "vintage", "collectible", "gaming", "camera",
    "kitchen", "home decor"
]

# ---- PAGE CONFIG ----
st.set_page_config(
    page_title="AUTOTAGGER AI",
    page_icon="📌",
    layout="centered",
)

# ---- CUSTOM CSS ----
st.markdown("""
<style>
/* Make background gradient */
body {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
}

/* Center main container with a glass look */
.block-container {
    max-width: 750px !important;
    padding-top: 40px;
}

/* Glass effect card */
.glass-card {
    background: rgba(255,255,255,0.08);
    padding: 25px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.2);
}

/* Fancy tags */
.tag {
    display: inline-block;
    padding: 8px 16px;
    margin: 5px;
    border-radius: 20px;
    background: linear-gradient(135deg,#6a11cb,#2575fc);
    color: white;
    font-weight: 600;
}

/* Title glow */
h1 {
    text-align: center;
    color: white !important;
    text-shadow: 0px 0px 15px #6a11cb;
}

h3, h4, p, label {
    color: #e2e2e2 !important;
}
</style>
""", unsafe_allow_html=True)

# ---- SIDEBAR ----
st.sidebar.title(" Settings")
st.sidebar.write("Customize tags used for matching:")

custom_tags = st.sidebar.text_area(
    "Add custom tags (comma-separated):",
    placeholder="e.g., automotive, engine, iphone, toyota"
)

# Merge custom tags with default tags
TAG_LIST = DEFAULT_TAGS.copy()
if custom_tags.strip():
    extra = [t.strip() for t in custom_tags.split(",") if t.strip()]
    TAG_LIST.extend(extra)

st.sidebar.success(f"Using **{len(TAG_LIST)}** tags for matching.")

# ---- MAIN TITLE ----
st.markdown("<h1> AUTOTAGGER AI</h1>", unsafe_allow_html=True)
st.markdown("""
<div class='glass-card'>
<h3>Upload an image and AUTOTAGGER will suggest the best AI-powered tags.</h3>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---- IMAGE UPLOAD ----
uploaded = st.file_uploader(" Upload an image", type=["jpg", "jpeg", "png"])

if uploaded:
    st.image(uploaded, caption="Uploaded Image", use_column_width=True)
    st.write("")

    with st.spinner(" Analyzing image & generating tags..."):
        # Extract basic info (placeholder OCR)
        description = extract_text_from_image(uploaded)

        # Run matching
        results = get_best_tags(description, TAG_LIST, top_k=5)

    # ---- OUTPUT ----
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### Image Description")
    st.write(description)

    st.markdown("###  Top Suggested Tags")

    for tag, score in results:
        st.markdown(f"<span class='tag'>{tag}</span>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

else:
    st.markdown("<p style='text-align:center;'>Upload an image to begin.</p>", unsafe_allow_html=True)
