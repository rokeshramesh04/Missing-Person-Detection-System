import streamlit as st
import cv2
import sys
import os
import time
import html
import numpy as np

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.database import (
    init_db,
    insert_case,
    get_all_cases,
    get_face_encodings,
    update_face_encoding,
    update_status,
    delete_case,
    get_case
)
from core.face_engine import encode_face, process_frame, match_face, draw_results
from core.alert_system import generate_alert_message, send_email_alert
#---------------- INIT ----------------

init_db()

st.set_page_config(page_title="Official Portal", layout="wide")

def apply_theme():
    st.markdown(
        """
        <style>
        :root {
            --page-bg: #edf3ee;
            --panel: #fffaf0;
            --ink: #211f1b;
            --muted: #6f675d;
            --line: #e2d8c8;
            --teal: #0f766e;
            --red: #be123c;
            --gold: #b45309;
        }

        .stApp {
            background: var(--page-bg);
            color: var(--ink);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #241b2f 0%, #102820 100%);
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }

        [data-testid="stSidebar"] * {
            color: #ffffff;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: #d6d6d6;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }

        h1, h2, h3 {
            color: var(--ink);
            letter-spacing: 0;
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #ffffff;
        }

        .portal-header {
            background: linear-gradient(135deg, #fffaf0 0%, #e6f4ee 100%);
            border: 1px solid var(--line);
            border-left: 8px solid var(--teal);
            border-radius: 8px;
            padding: 1.35rem 1.45rem;
            margin-bottom: 1.35rem;
            box-shadow: 0 12px 32px rgba(23, 23, 23, 0.08);
            position: relative;
            overflow: hidden;
        }

        .portal-header::after {
            content: "";
            position: absolute;
            right: 1.25rem;
            bottom: 0.9rem;
            width: 120px;
            height: 4px;
            border-radius: 8px;
            background: linear-gradient(90deg, #047857, #ca8a04);
            opacity: 0.8;
        }

        .portal-header h1 {
            margin: 0 0 0.25rem 0;
            font-size: 2.15rem;
            font-weight: 800;
        }

        .portal-header p {
            margin: 0;
            color: var(--muted);
            font-size: 1rem;
        }

        .current-tab {
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 8px;
            color: #ffffff;
            padding: 0.75rem 0.85rem;
            margin: 0.7rem 0 1rem 0;
            box-shadow: inset 4px 0 0 var(--teal);
        }

        .current-tab span {
            display: block;
            color: #cfd8d6;
            font-size: 0.76rem;
            font-weight: 700;
            margin-bottom: 0.15rem;
            text-transform: uppercase;
        }

        .current-tab strong {
            color: #ffffff;
            font-size: 1rem;
        }

        [data-testid="stSidebar"] [role="radiogroup"] {
            display: grid;
            gap: 0.35rem;
        }

        [data-testid="stSidebar"] [role="radiogroup"] label {
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 8px;
            padding: 0.45rem 0.55rem;
        }

        [data-testid="stSidebar"] [role="radiogroup"] label:hover {
            background: rgba(255, 255, 255, 0.12);
            border-color: rgba(255, 255, 255, 0.16);
        }

        .stat-card {
            background: var(--panel);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 1.1rem;
            min-height: 112px;
            box-shadow: 0 12px 32px rgba(23, 23, 23, 0.08);
            transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
        }

        .stat-card:hover {
            transform: translateY(-2px);
            border-color: rgba(15, 118, 110, 0.35);
            box-shadow: 0 16px 38px rgba(23, 23, 23, 0.11);
        }

        .stat-label {
            color: var(--muted);
            font-size: 0.88rem;
            margin-bottom: 0.35rem;
        }

        .stat-value {
            color: var(--ink);
            font-size: 2.25rem;
            font-weight: 800;
            line-height: 1;
        }

        .stat-note {
            color: var(--teal);
            font-size: 0.9rem;
            margin-top: 0.55rem;
        }

        .case-card {
            background: var(--panel);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 1.1rem;
            margin: 0.85rem 0;
            box-shadow: 0 12px 32px rgba(23, 23, 23, 0.08);
            transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
        }

        .case-card:hover {
            transform: translateY(-2px);
            border-color: rgba(15, 118, 110, 0.35);
            box-shadow: 0 16px 38px rgba(23, 23, 23, 0.11);
        }

        .info-card {
            background: var(--panel);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 1.1rem;
            margin: 0.85rem 0;
            box-shadow: 0 12px 32px rgba(23, 23, 23, 0.08);
            transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
        }

        .info-card:hover {
            transform: translateY(-2px);
            border-color: rgba(15, 118, 110, 0.35);
            box-shadow: 0 16px 38px rgba(23, 23, 23, 0.11);
        }

        .info-card h3 {
            margin: 0 0 0.4rem 0;
            font-size: 1.2rem;
            font-weight: 800;
        }

        .info-card p {
            margin: 0;
            color: var(--muted);
            font-size: 1rem;
        }

        .case-title {
            font-size: 1.25rem;
            font-weight: 800;
            margin-bottom: 0.4rem;
        }

        .status-pill {
            display: inline-block;
            border-radius: 8px;
            padding: 0.25rem 0.65rem;
            font-size: 0.82rem;
            font-weight: 700;
            color: #ffffff;
            background: var(--gold);
            box-shadow: inset 0 -1px 0 rgba(0, 0, 0, 0.18);
        }

        .status-found {
            background: var(--teal);
        }

        .detail-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.55rem 1rem;
            margin-top: 0.8rem;
        }

        .detail-item {
            border-top: 1px solid var(--line);
            padding-top: 0.45rem;
        }

        .detail-label {
            color: var(--muted);
            font-size: 0.78rem;
            margin-bottom: 0.1rem;
        }

        .detail-value {
            color: var(--ink);
            font-weight: 650;
            overflow-wrap: anywhere;
        }

        .stButton > button {
            border-radius: 8px;
            border: 1px solid var(--teal);
            background: var(--teal);
            color: #ffffff;
            font-weight: 700;
            min-height: 2.75rem;
            box-shadow: 0 8px 18px rgba(15, 118, 110, 0.18);
        }

        .stButton > button:hover {
            border-color: var(--ink);
            background: #0b5f59;
            color: #ffffff;
            box-shadow: 0 10px 24px rgba(15, 118, 110, 0.26);
            transform: translateY(-1px);
        }

        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="select"] > div {
            border-radius: 8px;
            border-color: var(--line);
            background: #ffffff;
            box-shadow: 0 3px 12px rgba(23, 23, 23, 0.04);
        }

        div[data-baseweb="input"]:focus-within > div,
        div[data-baseweb="textarea"]:focus-within > div,
        div[data-baseweb="select"]:focus-within > div {
            border-color: var(--teal);
            box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14);
        }

        [data-testid="stImage"] img {
            border-radius: 8px;
            border: 1px solid var(--line);
            box-shadow: 0 10px 24px rgba(23, 23, 23, 0.10);
        }

        .stAlert {
            border-radius: 8px;
        }

        @media (max-width: 700px) {
            .detail-grid {
                grid-template-columns: 1fr;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def safe_text(value):
    if value is None or value == "":
        return "-"
    return html.escape(str(value))


def page_header(title, subtitle):
    st.markdown(
        f"""
        <div class="portal-header">
            <h1>{safe_text(title)}</h1>
            <p>{safe_text(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def current_tab(name):
    st.sidebar.markdown(
        f"""
        <div class="current-tab">
            <span>You are here</span>
            <strong>{safe_text(name)}</strong>
        </div>
        """,
        unsafe_allow_html=True
    )


def stat_card(label, value, note):
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">{safe_text(label)}</div>
            <div class="stat-value">{safe_text(value)}</div>
            <div class="stat-note">{safe_text(note)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def info_card(title, text):
    st.markdown(
        f"""
        <div class="info-card">
            <h3>{safe_text(title)}</h3>
            <p>{safe_text(text)}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def status_badge(status):
    css_class = "status-pill status-found" if status == "found" else "status-pill"
    label = "Found" if status == "found" else "Missing"
    return f'<span class="{css_class}">{label}</span>'


def case_details(case):
    st.markdown(
        f"""
        <div class="case-card">
            <div class="case-title">{safe_text(case[1])} {status_badge(case[11])}</div>
            <div class="detail-grid">
                <div class="detail-item"><div class="detail-label">Case ID</div><div class="detail-value">{safe_text(case[0])}</div></div>
                <div class="detail-item"><div class="detail-label">Age</div><div class="detail-value">{safe_text(case[2])}</div></div>
                <div class="detail-item"><div class="detail-label">Gender</div><div class="detail-value">{safe_text(case[3])}</div></div>
                <div class="detail-item"><div class="detail-label">City</div><div class="detail-value">{safe_text(case[6])}</div></div>
                <div class="detail-item"><div class="detail-label">Last Seen</div><div class="detail-value">{safe_text(case[5])}</div></div>
                <div class="detail-item"><div class="detail-label">Contact</div><div class="detail-value">{safe_text(case[8])}</div></div>
                <div class="detail-item"><div class="detail-label">Identification Mark</div><div class="detail-value">{safe_text(case[4])}</div></div>
                <div class="detail-item"><div class="detail-label">Description</div><div class="detail-value">{safe_text(case[7])}</div></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


apply_theme()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

#---------------- LOGIN ----------------

def login():

    page_header("Official Login", "Secure access for case registration, scanning, and status updates.")

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):

        if user == "admin" and pwd == "admin123":
            st.session_state.logged_in = True
            st.rerun()
        elif user == "sabari" and pwd == "santa123":
            st.session_state.logged_in = True
            st.rerun()

        else:
            st.error("Invalid credentials")
#---------------- DASHBOARD ----------------

def dashboard():

    cases = get_all_cases()

    page_header("Police Dashboard", "Live overview of missing person reports and recovery status.")

    pending = sum(1 for c in cases if c[11] == "pending")
    found = sum(1 for c in cases if c[11] == "found")

    col1, col2, col3 = st.columns(3)

    with col1:
        stat_card("Total Cases", len(cases), "All records in the system")
    with col2:
        stat_card("Active Missing", pending, "Cases still under watch")
    with col3:
        stat_card("Found Persons", found, "Resolved detections")

    col1, col2 = st.columns(2)

    with col1:
        info_card(
            "Camera Watch",
            "Use Scan Camera for automatic detection, case details, and email alerts when a registered face appears."
        )

    with col2:
        info_card(
            "Case Control",
            "Review reports, mark recovered persons as found, or remove closed records from View Cases."
        )
#---------------- REGISTER CASE ----------------

def register_case():

    page_header("Register Missing Person", "Add a case with a clear face photo for future camera matching.")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Name")
        age = st.number_input("Age", 1, 120)
        gender = st.text_input("Gender")
        identification_mark=st.text_input("Identification Mark")

    with col2:
        last_seen = st.text_input("Last Seen Location")
        city = st.text_input("City")
        contact = st.text_input("Contact Number")
        description = st.text_area("Description")

    photo = st.file_uploader("Upload Clear Face Photo")

    if st.button("Register"):

        if photo:

            path = f"known_faces/{photo.name}"

            with open(path, "wb") as f:
                f.write(photo.getbuffer())

            encoding = encode_face(path)

            if encoding is None:

                st.error("Face not detected clearly. Please upload a brighter front-face photo with the face larger in the image.")

            else:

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
                    "admin",
                    "pending"
                )

                st.success("Case registered successfully")

        else:

            st.warning("Upload photo")
#---------------- VIEW CASES ----------------

def view_cases():

    page_header("All Cases", "Review reports, update recovery status, or remove closed records.")

    cases = get_all_cases()

    # -------- FILTER --------
    status_filter = st.selectbox(
        "Filter by Status",
        ["All", "pending" , "found"]
    )

    for c in cases:

        if status_filter != "All" and c[11] != status_filter:
            continue
        
        image_col, detail_col = st.columns([1, 3])

        with image_col:
            if c[9] and os.path.exists(c[9]):
                st.image(c[9], width=180)
            else:
                st.info("No photo")

        with detail_col:
            case_details(c)

        col1, col2, _ = st.columns([1, 1, 4])

        # ---- MARK FOUND ----
        if col1.button(f"Mark Found {c[0]}"):
            update_status(c[0], "found")
            st.success("Status updated")
            st.rerun()

        # ---- DELETE ----
        if col2.button(f"Delete {c[0]}"):
            delete_case(c[0])
            st.warning("Case deleted")
            st.rerun()
def show_scan_result(image, known_encodings, persons):

    locations, encodings = process_frame(image)

    if len(encodings) == 0:
        st.warning("No face detected")
        st.image(image, channels="BGR")
        return None

    names = []
    matched_case = None

    for face_encoding in encodings:

        person, confidence = match_face(
            face_encoding,
            known_encodings,
            persons
        )

        if person:
            names.append(person[1])
            matched_case = get_case(person[0])
        else:
            names.append("Unknown")

    st.image(draw_results(image, locations, names), channels="BGR")

    if matched_case is None:
        st.error("No match found in database")
        return None

    st.success("Missing Person Found")

    col1, col2 = st.columns(2)

    with col1:
        if matched_case[9] and os.path.exists(matched_case[9]):
            st.image(matched_case[9], width=250)

    with col2:
        case_details(matched_case)

    return matched_case


def get_scan_data():

    known_encodings, persons = get_face_encodings()

    if len(known_encodings) == 0:
        st.warning("No registered face data found. Register a case before scanning.")
        return None, None

    return known_encodings, persons


def refresh_saved_face_encodings():

    cases = get_all_cases()
    refreshed = 0
    failed = []

    for case in cases:
        case_id = case[0]
        photo_path = case[9]

        if not photo_path or not os.path.exists(photo_path):
            failed.append(case[1])
            continue

        encoding = encode_face(photo_path)

        if encoding is None:
            failed.append(case[1])
            continue

        update_face_encoding(case_id, encoding)
        refreshed += 1

    return refreshed, failed


#---------------- SCAN CAMERA ----------------
def scan_camera():

    page_header("Scan Camera", "Automatic watch mode for detection, details, and email alerts.")
    st.info("Start scanning. When a registered person comes in front of the camera, details are shown and the email alert is sent automatically.")

    known_encodings, persons = get_scan_data()

    if known_encodings is None:
        return

    if "camera_scanning" not in st.session_state:
        st.session_state.camera_scanning = False

    if "camera_alerted_cases" not in st.session_state:
        st.session_state.camera_alerted_cases = {}

    location = st.text_input("Location Detected", "Trichy Central Bus Stand")

    col1, col2 = st.columns(2)

    if col1.button("Start Camera Scan"):
        st.session_state.camera_scanning = True
        st.rerun()

    if col2.button("Stop Camera Scan"):
        st.session_state.camera_scanning = False

        if "camera_capture" in st.session_state:
            st.session_state.camera_capture.release()
            del st.session_state.camera_capture

        st.rerun()

    if not st.session_state.camera_scanning:
        st.warning("Camera scan is stopped.")
        return

    if "camera_capture" not in st.session_state:
        st.session_state.camera_capture = cv2.VideoCapture(0)

    cap = st.session_state.camera_capture

    if not cap.isOpened():
        st.session_state.camera_scanning = False
        st.error("Cannot access the camera.")
        return

    ret, image = cap.read()

    if not ret or image is None:
        st.error("Failed to capture a camera frame.")
        time.sleep(0.5)
        st.rerun()
        return

    matched_case = show_scan_result(image, known_encodings, persons)

    if matched_case is not None:
        case_id = matched_case[0]
        now = time.time()
        last_alert_time = st.session_state.camera_alerted_cases.get(case_id, 0)

        if last_alert_time == 0:
            st.success(generate_alert_message(matched_case[1], location))

            try:
                send_email_alert(matched_case, location)
                st.session_state.camera_alerted_cases[case_id] = now
                st.success("Email alert sent automatically")
            except Exception as exc:
                st.error(f"Email alert failed: {exc}")
        else:
            st.info("Email already sent for this person.")

    time.sleep(1)
    st.rerun()


#  ---------------- FIND PERSON ----------------

def find_person():

    page_header("Find Missing Person", "Search a person by uploading a photo or taking a camera snapshot.")

    known_encodings, persons = get_face_encodings()

    with st.expander("Face accuracy tools"):
        st.caption("Use this after improving or replacing saved case photos.")
        if st.button("Refresh saved face data"):
            refreshed, failed = refresh_saved_face_encodings()
            st.success(f"Refreshed {refreshed} saved face record(s).")
            if failed:
                st.warning("Could not refresh: " + ", ".join(failed))
            st.rerun()

    option = st.radio(
        "Scan Method",
        ["Upload Photo", "Use Camera"]
    )

    image = None

    if option == "Upload Photo":

        uploaded = st.file_uploader(
            "Upload Face Photo",
            type=["jpg","jpeg","png"]
        )

        if uploaded is not None:
            image = cv2.imdecode(
                np.frombuffer(uploaded.read(), np.uint8),
                cv2.IMREAD_COLOR
            )

    elif option == "Use Camera":

        captured = st.camera_input("Take Photo")

        if captured is not None:
            image = cv2.imdecode(
                np.frombuffer(captured.read(), np.uint8),
                cv2.IMREAD_COLOR
            )


    if image is not None:

        st.image(image, channels="BGR")

        locations, encodings = process_frame(image)

        if len(encodings) == 0:

            st.warning("No face detected")

        else:

            match_found = False

            for face in encodings:

                person, confidence = match_face(
                    face,
                    known_encodings,
                    persons
                )

                if person:

                    match_found = True

                    case = get_case(person[0])

                    st.success("Missing Person Found")

                    col1, col2 = st.columns(2)

                    with col1:
                        if os.path.exists(case[9]):
                            st.image(case[9], width=250)

                    with col2:
                        case_details(case)

            if not match_found:
                st.error("No match found in database")

             
#  ---------------- MAIN APP ----------------
if not st.session_state.logged_in:

     login()

else:

    st.sidebar.markdown("### Official Portal")
    st.sidebar.caption("Missing person detection system")

    menu = st.sidebar.radio(
    "Menu",
    [
        "Dashboard",
        "Register Case",
        "View Cases",
        "Scan Camera",
        "Find Person",
        "Logout"
    ]
)

    current_tab(menu)

    if menu != "Scan Camera" and "camera_capture" in st.session_state:
        st.session_state.camera_scanning = False
        st.session_state.camera_capture.release()
        del st.session_state.camera_capture

    if menu == "Dashboard":
        dashboard()

    elif menu == "Register Case":
        register_case()

    elif menu == "View Cases":
        view_cases()

    elif menu == "Scan Camera":
        scan_camera()

    elif menu == "Find Person":
        find_person()

    elif menu == "Logout":

       st.session_state.logged_in = False
       st.rerun()
