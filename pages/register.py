import streamlit as st
import pandas as pd
import os
import re


#-------------------------------------------------------------------------------------------

st.html("""
<style>
    .stMainBlockContainer {
        max-width: 70rem;
    }
</style>
""")

st.markdown(
    """
    <style>
        [data-testid="stSidebar"] {
            display: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


#-------------------------------------------------------------------------------------------

# st.image('logo.png', width=150)
st.logo('logo.png', size='large')

home_button = st.button(label='Home')
if home_button:
    st.switch_page('app.py')

st.title('New Keeper Registration')
st.write('Create your profile so teams can find and book you')
st.write('---')


def render_keeper_registration_form():

    with st.form("keeper_registration_form", clear_on_submit=True):

        c1, c2 = st.columns(2)
        with c1:
            first_name = st.text_input("First name*", max_chars=40)
        with c2:
            last_name = st.text_input("Last name*", max_chars=40)

        c3, c4 = st.columns(2)
        with c3:
            email = st.text_input("Email*", placeholder="you@example.com")
        with c4:
            phone = st.text_input("Phone", placeholder="(210) 555-0123")

        c5, c6, c7 = st.columns([1.2, 0.6, 0.8])
        with c5:
            city = st.text_input("City*", max_chars=60)
        with c6:
            state = st.selectbox(
                "State*",
                [
                    "AL","AK","AZ","AR","CA","CO","CT","DE","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD",
                    "MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC",
                    "SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"
                ],
                index=42,  # TX
            )
        with c7:
            zip_code = st.text_input("ZIP code*", max_chars=10, placeholder="78258")

        st.divider()

        c8, c9, c10 = st.columns(3)
        with c8:
            age = st.number_input("Age*", min_value=14, max_value=60, value=25, step=1)
        with c9:
            height_in = st.number_input("Height (inches)*", min_value=54, max_value=84, value=72, step=1)
        with c10:
            weight_lb = st.number_input("Weight (lb)*", min_value=90, max_value=320, value=180, step=1)

        c11, c12, c13 = st.columns(3)
        with c11:
            years_exp = st.number_input("Years of experience*", min_value=0, max_value=50, value=5, step=1)
        with c12:
            skill_level = st.selectbox("Skill level*", ["Beginner", "Intermediate", "Advanced", "Elite"], index=1)
        with c13:
            highest_play = st.selectbox(
                "Highest level of play*",
                ["High School", "Club", "College", "Semi-Pro", "Minor League", "Pro"],
                index=1
            )

        c14, c15, c16 = st.columns(3)
        with c14:
            dominant_foot = st.selectbox("Dominant foot*", ["Right", "Left"], index=0)
        with c15:
            travel_miles = st.slider("Distance willing to travel (miles)*", min_value=0, max_value=50, value=15, step=1)
        with c16:
            base_city_only = st.checkbox("Prefer games only in my city", value=False)

        st.divider()

        c17, c18, c19 = st.columns(3)
        with c17:
            availability = st.multiselect(
                "Availability*",
                ["Weeknights", "Evenings", "Weekends", "Flexible"],
                default=["Weeknights", "Weekends"]
            )
        with c18:
            night_games = st.radio("Night games?", ["Yes", "No"], horizontal=True, index=0)
        with c19:
            weekend_games = st.radio("Weekend games?", ["Yes", "No"], horizontal=True, index=0)

        bio = st.text_area(
            "Short bio",
            placeholder="Example: Former college keeper. Quick off the line, strong communicator, happy to sub last-minute.",
            height=120,
            max_chars=400,
        )

        # Optional: initial quality/trust signals
        c20, c21 = st.columns(2)
        with c20:
            has_gloves = st.checkbox("I have my own gloves", value=True)
            has_cleats = st.checkbox("I have cleats", value=True)
        with c21:
            preferred_formats = st.multiselect(
                "Preferred match formats",
                ["5v5", "7v7", "9v9", "11v11"],
                default=["7v7", "11v11"]
            )

        agree = st.checkbox("I agree to be contacted by teams through KeeperConnect*", value=False)

        submitted = st.form_submit_button("Create profile")

        if submitted:
            # --- Validation ---
            errors = []

            if not first_name.strip():
                errors.append("First name is required.")
            if not last_name.strip():
                errors.append("Last name is required.")
            if not city.strip():
                errors.append("City is required.")
            if not zip_code.strip():
                errors.append("ZIP code is required.")
            if not agree:
                errors.append("You must agree to be contacted by teams.")
            if email.strip():
                email_ok = bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email.strip()))
                if not email_ok:
                    errors.append("Please enter a valid email address.")
            else:
                errors.append("Email is required.")

            if not availability:
                errors.append("Please select at least one availability option.")

            if errors:
                st.error("Please fix the following:\n- " + "\n- ".join(errors))
                return None

            # --- Build payload (what you save to DB) ---
            payload = {
                "first_name": first_name.strip(),
                "last_name": last_name.strip(),
                "email": email.strip(),
                "phone": phone.strip() or None,
                "city": city.strip(),
                "state": state,
                "zip": zip_code.strip(),
                "age": int(age),
                "height_in": int(height_in),
                "weight_lb": int(weight_lb),
                "years_exp": int(years_exp),
                "skill_level": skill_level,
                "highest_play": highest_play,
                "dominant_foot": dominant_foot,
                "travel_miles": int(travel_miles),
                "prefer_city_only": bool(base_city_only),
                "availability": availability,  # list[str]
                "night_games": night_games,
                "weekend_games": weekend_games,
                "bio": bio.strip() or None,
                "has_gloves": bool(has_gloves),
                "has_cleats": bool(has_cleats),
                "preferred_formats": preferred_formats,  # list[str]
                # You can compute rating/games_played later from match history:
                "rating": None,
                "games_played": 0,
            }

            st.success("Profile created! 🎉")
            return payload

    return None


# Example usage on a Streamlit page:
# profile = render_keeper_registration_form()
# if profile:
#     # TODO: write to your DB (Postgres/Firebase/SQLite/etc.)
#     st.json(profile)

render_keeper_registration_form()