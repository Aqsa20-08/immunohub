

import streamlit as st
import pandas as pd
from pathlib import Path


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DATA_FOLDER = Path(__file__).resolve().parent.parent / "data"


@st.cache_data
def load_data():

    triggers = pd.read_csv(DATA_FOLDER / "triggers.csv")
    families = pd.read_csv(DATA_FOLDER / "families.csv")

    return triggers, families


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def display_value(value):

    if pd.isna(value) or str(value).strip() == "":
        return "Information currently unavailable."

    return str(value)


# ==========================================
# DISCLAIMER
# ==========================================

def show_allergen_disclaimer():

    st.warning(
        """
        **Important Disclaimer**

        Educational information only. ImmunoHub cannot diagnose
        allergy, predict reaction severity or determine whether a
        food is safe. Seek medical advice for personal concerns.
        """
    )


# ==========================================
# ALLERGEN EXPLORER
# ==========================================

def show_allergen_explorer():

    st.title("🔬 Allergen Explorer")

    st.write(
        "Explore allergen sources, associated proteins, "
        "protein families and their biological functions."
    )

    st.divider()

    # --------------------------------------
    # LOAD DATABASE
    # --------------------------------------

    try:

        triggers, families = load_data()

        required_trigger_columns = [
            "trigger",
            "allergen",
            "trigger_type",
            "family_id",
            "possible_reaction_pattern",
            "plain_explanation",
            "important_caution"
        ]

        required_family_columns = [
            "family_id",
            "family_name",
            "what_it_does"
        ]

        missing_trigger_columns = [
            col for col in required_trigger_columns
            if col not in triggers.columns
        ]

        missing_family_columns = [
            col for col in required_family_columns
            if col not in families.columns
        ]

        if missing_trigger_columns or missing_family_columns:

            st.error(
                "The database structure does not match the "
                "expected format."
            )

            if missing_trigger_columns:
                st.write(
                    "Missing trigger columns:",
                    missing_trigger_columns
                )

            if missing_family_columns:
                st.write(
                    "Missing family columns:",
                    missing_family_columns
                )

            return

    except Exception as error:

        st.error(f"Unable to load the database: {error}")
        return

    # --------------------------------------
    # DATABASE SEARCH
    # --------------------------------------

    st.subheader("Search the Allergen Database")

    search_query = st.text_input(
        "Search for a food, allergen or protein",
        placeholder="Example: Apple, Peanut, Mal d 1..."
    )

    if search_query and search_query.strip():

        query = search_query.strip().lower()

        searchable_columns = [
            "trigger",
            "allergen",
            "trigger_type"
        ]

        matches = triggers[
            triggers[searchable_columns]
            .fillna("")
            .astype(str)
            .apply(
                lambda column: column.str.lower().str.contains(
                    query,
                    regex=False
                )
            )
            .any(axis=1)
        ]

        if matches.empty:

            st.info(
                "No matching entries were found in our current "
                "database. This does not mean that the allergen "
                "or biological relationship does not exist."
            )

        else:

            st.success(
                f"Found {len(matches)} matching database entries."
            )

            for _, item in matches.iterrows():

                trigger_name = display_value(item["trigger"])
                allergen_name = display_value(item["allergen"])

                with st.expander(
                    f"{trigger_name} — {allergen_name}"
                ):

                    st.markdown("#### Allergen Information")

                    st.write(
                        "**Source:**",
                        trigger_name
                    )

                    st.write(
                        "**Associated allergen protein:**",
                        allergen_name
                    )

                    st.write(
                        "**Trigger type:**",
                        display_value(item["trigger_type"])
                    )

                    st.divider()

                    st.markdown("#### Biological Information")

                    st.write(
                        "**Possible reaction pattern:**",
                        display_value(
                            item["possible_reaction_pattern"]
                        )
                    )

                    st.write(
                        "**About this protein:**",
                        display_value(
                            item["plain_explanation"]
                        )
                    )

                    # --------------------------
                    # PROTEIN FAMILY
                    # --------------------------

                    family = families[
                        families["family_id"].astype(str)
                        == str(item["family_id"])
                    ]

                    if not family.empty:

                        family = family.iloc[0]

                        st.divider()

                        st.markdown("#### Protein Family")

                        st.write(
                            "**Family name:**",
                            display_value(family["family_name"])
                        )

                        st.write(
                            "**Biological function:**",
                            display_value(family["what_it_does"])
                        )

                    # --------------------------
                    # SCIENTIFIC CAUTION
                    # --------------------------

                    st.divider()

                    st.markdown("#### Important Scientific Caution")

                    st.caption(
                        display_value(item["important_caution"])
                    )

    else:

        st.info(
            "Search for a food, allergen or protein to explore "
            "the scientific information available in our database."
        )

    st.divider()

    # --------------------------------------
    # EXPLORATION PATHWAYS
    # --------------------------------------

    st.subheader("Explore Allergens")

    col1, col2 = st.columns(2, gap="large")

    with col1:

        with st.container(border=True):

            st.markdown("### 🌿 Explore by Sources")

            st.write(
                "Discover allergens through foods, plants, "
                "pollen and other biological sources."
            )

            st.button(
                "Explore Sources",
                key="source_button",
                use_container_width=True,
                disabled=True
            )

    with col2:

        with st.container(border=True):

            st.markdown("### 🧬 Explore by Symptoms")

            st.write(
                "Learn about symptoms and allergens reported "
                "in scientific literature."
            )

            st.button(
                "Explore Symptoms",
                key="symptom_button",
                use_container_width=True,
                disabled=True
            )

    # --------------------------------------
    # EDUCATIONAL DISCLAIMER
    # --------------------------------------

    st.divider()

    show_allergen_disclaimer()
