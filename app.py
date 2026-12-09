
import streamlit as st
from modules.allergen_explorer import show_allergen_explorer

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="ImmunoHub",
    page_icon="🧬",
    layout="wide"
)

# -----------------------------
# DARK THEME
# -----------------------------

st.markdown("""
<style>
.stApp {
    background-color: #101B2A;
    color: #E8F0F7;
}

.main-title {
    font-size: 52px;
    font-weight: 800;
    color: #F0F6FC;
    text-align: center;
    margin-top: 35px;
}

.tagline {
    font-size: 21px;
    color: #55D6BE;
    text-align: center;
    margin-bottom: 12px;
}

.description {
    font-size: 16px;
    color: #B8C8D8;
    text-align: center;
    max-width: 750px;
    margin: auto;
}

.section-title {
    color: #F0F6FC;
    font-size: 27px;
    font-weight: 700;
    text-align: center;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #19283A;
    border: 1px solid #30465D;
    border-radius: 14px;
    padding: 15px;
}

.stButton > button {
    background-color: #19A995;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #148B7C;
    color: white;
}

hr {
    border-color: #30465D;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# NAVIGATION
# -----------------------------

if "current_page" not in st.session_state:
    st.session_state.current_page = "home"


# -----------------------------
# ALLERGEN EXPLORER PAGE
# -----------------------------

if st.session_state.current_page == "allergen":

    if st.button("← Back to Home"):
        st.session_state.current_page = "home"
        st.rerun()

    show_allergen_explorer()


# -----------------------------
# HOMEPAGE
# -----------------------------

else:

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
    Educational information only. ImmunoHub cannot diagnose allergy, predict reaction severity or determine whether a food is safe. 
    Seek medical advice for personal concerns.
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.markdown(
        '<div class="section-title">Explore ImmunoHub</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        with st.container(border=True):

            st.markdown("## 🔬 Allergen Explorer")

            st.write(
                "Discover allergen sources, associated proteins, "
                "protein families and the science behind allergic reactions."
            )

            if st.button(
                "Explore Allergens",
                use_container_width=True
            ):
                st.session_state.current_page = "allergen"
                st.rerun()

    with col2:
        with st.container(border=True):

            st.markdown("## 💉 Vaccine Timeline Planner")

            st.write(
                "Explore vaccine-related information, "
                "immunisation concepts and vaccine timelines."
            )

            st.info("Coming Soon!")

    st.divider()

    st.markdown("""
    <div style="text-align:center; color:#8298AD; padding:10px;">
    ImmunoHub | An Educational Project by Biotechnology Students
    </div>
    """, unsafe_allow_html=True)




