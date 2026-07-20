import streamlit as st
import pickle

def show():

    st.title("📧 Spam Classification")
    st.image("assets/spam_banner.jpeg", use_container_width=True)
    #st.image("assets/spam_banner.jpeg", use_container_width=True)

    st.write("Enter an SMS or message below to check whether it is Spam or Ham.")

    st.divider()

    model = pickle.load(open("models/model.pkl", "rb"))
    vectorizer = pickle.load(open("models/vectorizer.pkl", "rb"))

    message = st.text_area(
        "✉️ Enter your message",
        height=180,
        placeholder="Type your message here..."
    )

    if st.button("🔍 Predict"):

        if message.strip() == "":
            st.warning("Please enter a message.")
            return

        transformed_message = vectorizer.transform([message])

        prediction = model.predict(transformed_message)[0]

        st.divider()

        st.subheader("Prediction")

        if prediction == 1:
            st.error("🚫 Spam Message")
        else:
            st.success("✅ Not Spam (Ham)")