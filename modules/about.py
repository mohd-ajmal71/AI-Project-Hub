import streamlit as st

def show():

    st.title("ℹ️ About")

    st.write("""
    ## AI Project Hub

    This application combines two Machine Learning projects into a single Streamlit application.

    ### 🎬 Movie Recommendation System
    - Recommends movies similar to the one selected by the user.
    - Uses content-based filtering with cosine similarity.

    ### 📧 Spam Classification
    - Classifies SMS messages as Spam or Ham (Not Spam).
    - Uses Natural Language Processing (NLP) and a trained Machine Learning model.

    ---
    ### 🛠️ Technologies Used

    - Python
    - Streamlit
    - Scikit-learn
    - Pandas
    - NumPy
    - Pickle

    ---
    ### 🎯 Purpose

    This project demonstrates the integration of multiple Machine Learning models into a single interactive web application with a simple and user-friendly interface.
    """)

    st.info("Developed as a Machine Learning portfolio project.")