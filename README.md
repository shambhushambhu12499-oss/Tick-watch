# Tick-watch
Smart community tick surveillance and prevention system 
elif page == "AI Screening":
    st.title("🧠 AI Tick Image Screening")

    st.write(
        "Upload an image for preliminary screening."
    )

    image = st.file_uploader(
        "Upload tick photograph",
        type=["jpg", "jpeg", "png"],
        key="ai_image"
    )

    if image:
        st.image(
            image,
            caption="Uploaded photograph",
            width=350
        )

        st.subheader("Screening Status")
        st.info("Image uploaded successfully.")

        if st.button("Start AI Screening"):
            st.warning(
                "AI model is not connected yet. "
                "The image is ready for model integration."
            )

        st.caption(
            "This prototype does not provide a "
            "confirmed tick identification."
        )
