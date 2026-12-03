
import streamlit as st

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="ImmunoHub",
    page_icon="🧬",
    layout="wide"
)

# -----------------------------
# DARK THEME STYLING
# -----------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #101B2A;
    color: #E8F0F7;
}

/* Main title */
.main-title {
    font-size: 52px;
    font-weight: 800;
    color: #F0F6FC;
    text-align: center;
    margin-top: 35px;
}

/* Tagline */
.tagline {
    font-size: 21px;
    color: #55D6BE;
    text-align: center;
    margin-bottom: 12px;
}

/* Description */
.description {
    font-size: 16px;
    color: #B8C8D8;
    text-align: center;
    max-width: 750px;
    margin: auto;
}

/* Section heading */
.section-title {
    color: #F0F6FC;
    font-size: 27px;
    font-weight: 700;
    text-align: center;
}

/* Feature cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #19283A;
    border: 1px solid #30465D;
    border-radius: 14px;
    padding: 15px;
}

/* Card headings */
h2, h3 {
    color: #E8F0F7 !important;
}

/* General text */
.stMarkdown p {
    color: #C4D2DF;
}

/* Buttons */
.stButton > button {
    background-color: #19A995;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px;
}

.stButton > button:hover {
    background-color: #148B7C;
    color: white;
    border: none;
}

/* Divider */
hr {
    border-color: #30465D;
}

/* Info message */
div[data-testid="stAlert"] {
    background-color: #22354A;
    color: #E8F0F7;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# HEADER
# -----------------------------

st.markdown(
    '<div class="main-title">🧬 ImmunoHub</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="tagline">Explore the Science of Immunity</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="description">
An educational platform designed to make immunology,
allergen science and vaccine-related information easier to explore.
</div>
""", unsafe_allow_html=True)

st.write("")
st.divider()


# -----------------------------
# EXPLORE SECTION
# -----------------------------

st.markdown(
    '<div class="section-title">Explore ImmunoHub</div>',
    unsafe_allow_html=True
)

st.write("")

col1, col2 = st.columns(2, gap="large")


# -----------------------------
# ALLERGEN EXPLORER
# -----------------------------

with col1:
    with st.container(border=True):

        st.markdown("## 🔬 Allergen Explorer")

        st.write(
            "Discover allergen sources, associated proteins, "
            "protein families and the science behind allergic reactions."
        )

        st.write("")

        if st.button(
            "Explore Allergens",
            key="allergen_button",
            use_container_width=True
        ):
            st.session_state["current_page"] = "allergen"
            st.info("Allergen Explorer is coming next!")


# -----------------------------
# VACCINE TIMELINE PLANNER
# -----------------------------

with col2:
    with st.container(border=True):

        st.markdown("## 💉 Vaccine Timeline Planner")

        st.write(
            "Explore vaccine-related information, "
            "immunisation concepts and vaccine timelines."
        )

        st.write("")

        st.info("Coming Soon!")


# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.markdown(
    """
    <div style="
        text-align: center;
        color: #8298AD;
        font-size: 14px;
        padding: 10px;
    ">
        ImmunoHub | An Educational Project by Biotechnology Students
    </div>
    """,
    unsafe_allow_html=True
)



