import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Tick Watch",
    page_icon="🐾",
    layout="wide"
)

if "reports" not in st.session_state:
    st.session_state.reports = [
        {
            "location": "Community Park",
            "status": "Needs inspection",
            "date": "Sample data"
        },
        {
            "location": "Main Street",
            "status": "Under review",
            "date": "Sample data"
        }
    ]

st.sidebar.title("🐾 TICK WATCH")
st.sidebar.caption("Community Tick Monitoring")

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Report Observation",
        "AI Screening",
        "Hotspot Monitoring",
        "Sensor Monitoring"
    ]
)

if page == "Dashboard":
    st.title("🐾 Tick Watch Dashboard")
    st.write("Smart Community Tick Surveillance System")

    total = len(st.session_state.reports)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Reports", total)
    col2.metric("Needs Inspection", sum(
        r["status"] == "Needs inspection"
        for r in st.session_state.reports
    ))
    col3.metric("Monitoring System", "Online")

    st.subheader("Recent Community Reports")

    for report in st.session_state.reports:
        st.write("📍", report["location"])
        st.caption(
            report["date"] + " | " + report["status"]
        )
        st.divider()

elif page == "Report Observation":
    st.title("Submit a Community Report")

    with st.form("report_form"):
        location = st.text_input(
            "Location",
            placeholder="Enter area or street name"
        )

        description = st.text_area(
            "Observation",
            placeholder="Describe what was observed"
        )

        photo = st.file_uploader(
            "Upload photograph",
            type=["jpg", "jpeg", "png"]
        )

        submitted = st.form_submit_button(
            "Submit Report"
        )

        if submitted:
            if location.strip() and description.strip():
                st.session_state.reports.append({
                    "location": location,
                    "status": "Needs inspection",
                    "date": datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    )
                })

                st.success("Report submitted successfully!")

                if photo:
                    st.image(photo, caption="Uploaded observation")
            else:
                st.warning("Please enter location and description.")

elif page == "AI Screening":
    st.title("AI Image Screening")
    st.write("Upload an image for future AI-based tick classification.")

    image = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    if image:
        st.image(image, caption="Uploaded image")
        st.info(
            "Image received. AI classification model "
            "will be integrated in the next development phase."
        )

elif page == "Hotspot Monitoring":
    st.title("Community Hotspot Monitoring")
    st.write("Locations with reported observations")

    for report in st.session_state.reports:
        st.write("📍", report["location"])
        st.write("Status:", report["status"])
        st.divider()

    st.info(
        "Interactive geographical mapping will be "
        "added in the next phase."
    )

elif page == "Sensor Monitoring":
    st.title("Environmental Sensor Monitoring")

    st.write("ESP32 sensor connection")

    st.metric("Temperature", "Waiting for ESP32")
    st.metric("Humidity", "Waiting for ESP32")

    st.info(
        "Connect the ESP32 to display live environmental readings."
    )

st.sidebar.divider()
st.sidebar.caption("Tick Watch | Project Prototype 2026")
elif page == "AI Screening":
    st.title("AI Tick Screening")
    st.write("Upload a photograph of a dog for screening.")

    image = st.file_uploader(
        "Upload dog photograph",
        type=["jpg", "jpeg", "png"],
        key="ai_image"
    )

    if image is not None:
        st.image(image, caption="Uploaded dog photograph")

        if st.button("Start AI Screening"):
            st.warning(
                "AI model is not connected yet. "
                "This is a prototype screening interface."
            )
