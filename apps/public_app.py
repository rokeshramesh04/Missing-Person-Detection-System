import streamlit as st
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.database import (
init_db,
insert_case,
get_all_cases,
create_user,
login_user
)

from core.face_engine import encode_face
from core.streamlit_theme import apply_theme, case_details, current_tab, info_card, page_header, stat_card

# ---------------- INIT ----------------

init_db()
st.set_page_config(page_title="Public Portal", layout="wide")
apply_theme()

if "user_logged" not in st.session_state:
    st.session_state.user_logged = False

# ---------------- LOGIN / SIGNUP PAGE ----------------

def auth_page():

    st.sidebar.markdown("### Public Portal")
    st.sidebar.caption("Choose account action")

    option = st.sidebar.radio(
    "Account",
    ["Login", "Create Account"]
)

    current_tab(option)

    if option == "Create Account":

        page_header("Create Account", "Register as a citizen to report and track missing person cases.")

        name = st.text_input("Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Create Account"):

            create_user(name, email, password)

            st.success("Account created successfully")

    else:

        page_header("User Login", "Access your reports and case status updates.")

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            user = login_user(email, password)

            if user:

                st.session_state.user_logged = True
                st.session_state.user_name = user[1]
                st.session_state.user_email = user[2]


                st.rerun()

            else:

                st.error("Invalid credentials")

# ---------------- HOME PAGE ----------------

def home_page():

    page_header(
        "Missing Person Detection System",
        f"Welcome {st.session_state.user_name}. Report cases and track status from one place."
    )

    cases = get_all_cases()
    user_cases = [c for c in cases if c[12] == st.session_state.user_email]
    found_cases = [c for c in user_cases if c[11] == "found"]

    col1, col2, col3 = st.columns(3)

    with col1:
        stat_card("Your Reports", len(user_cases), "Submitted by your account")
    with col2:
        stat_card("Active Cases", len(user_cases) - len(found_cases), "Still under watch")
    with col3:
        stat_card("Found", len(found_cases), "Marked as found")

    col1, col2 = st.columns(2)
    with col1:
        info_card(
            "Report Missing Person",
            "Submit details and a clear face photo so authorities can scan and identify faster."
        )
    with col2:
        info_card(
            "Track Your Cases",
            "Check whether a person is still missing or has been marked as found."
        )

# ---------------- REPORT CASE ----------------

def report_case():
    page_header("Report Missing Person", "Submit a missing person report with accurate details and a clear face photo.")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Missing Person Name")
        age = st.number_input("Age", 1, 120)
        gender = st.text_input("Gender")
        identification_mark=st.text_input("Identification Mark")

    with col2:
        last_seen = st.text_input("Last Seen Location")
        city = st.text_input("City")
        contact = st.text_input("Contact Number")
        description = st.text_area("Description")

    photo = st.file_uploader(
    "Upload Clear Face Photo",
    type=["jpg", "jpeg", "png"]
)

    if st.button("Submit Report"):

        if photo is None:
            st.warning("Please upload a photo")
            return

        os.makedirs("uploads", exist_ok=True)

        path = f"uploads/{photo.name}"

        with open(path, "wb") as f:
            f.write(photo.getbuffer())

        encoding = encode_face(path)

        if encoding is None:
            st.error("Face not detected clearly. Please upload a brighter front-face photo with the face larger in the image.")
            return

        reported_by = st.session_state.user_email

        insert_case(
        name,
        age,
        gender,
        identification_mark,
        last_seen,
        city,
        description,
        contact,
        path,
        encoding,
        reported_by,
        "pending"
    )

        st.success("Report submitted successfully")

# ---------------- YOUR CASES ----------------

def your_cases():

    page_header("Your Reported Cases", "Review all reports submitted from your account.")

    cases = get_all_cases()

    found_any = False

    for c in cases:

        if c[12] == st.session_state.user_email:

            found_any = True

            image_col, detail_col = st.columns([1, 3])

            with image_col:
                if c[9] and os.path.exists(c[9]):
                    st.image(c[9], width=180)
                else:
                    st.info("No photo")

            with detail_col:
                case_details(c)

    if not found_any:
        st.info("You have not reported any cases yet.")

# ---------------- EMERGENCY CONTACTS ----------------

def emergency_contacts():

    page_header("Emergency Contacts", "Use these numbers when immediate help is needed.")

    col1, col2 = st.columns(2)

    with col1:
        info_card("Police Emergency", "100")
        info_card("Women Helpline", "1091")
    with col2:
        info_card("Child Helpline", "1098")
        info_card("Ambulance", "108")

# ---------------- HELP PAGE ----------------

def help_page():

    page_header("Help", "Follow these steps to report a missing person clearly.")

    col1, col2 = st.columns(2)

    with col1:
        info_card(
            "How to Use This System",
            "Go to Report Missing Person, enter details carefully, upload a clear face photo, add contact information, and submit."
        )

    with col2:
        info_card(
            "Photo Upload Guidelines",
            "Use a recent clear front-face photo. Avoid blurry photos, sunglasses, and face coverings."
        )
# ---------------- ABOUT SYSTEM ----------------

def about_system():
    page_header("About System", "AI-supported missing person reporting and identification.")

    info_card(
        "System Purpose",
        "Citizens can report missing persons through this portal, and authorities can detect them using camera feeds and AI-based face recognition."
    )
    info_card(
        "Public Safety",
        "The system helps improve the speed of identification and supports faster follow-up when a missing person is found."
    )

# ---------------- MAIN APP ----------------

if not st.session_state.user_logged:
    auth_page()
else:

    st.sidebar.markdown("### Public Portal")
    st.sidebar.caption(f"Welcome {st.session_state.user_name}")

    menu = st.sidebar.radio(
    "Menu",
    [
        "Home",
        "Report Missing Person",
        "Your Cases",
        "Emergency Contacts",
        "Help",
        "About System",
        "Logout"
    ]
)

    current_tab(menu)

    if menu == "Home":
        home_page()

    elif menu == "Report Missing Person":
        report_case()

    elif menu == "Your Cases":
        your_cases()

    elif menu == "Emergency Contacts":
      emergency_contacts()

    elif menu == "Help":
        help_page()

    elif menu == "About System":
        about_system()

    elif menu == "Logout":

        st.session_state.user_logged = False
        st.rerun()
