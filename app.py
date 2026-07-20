import streamlit as st
from modules import about ,movies,spam
st.set_page_config(page_title="AI Project",
                   page_icon="🤖",
                   layout="wide"
                   )


st.sidebar.title("🤖 AI Project")
page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🎬 Movie Recommendation",
        "📧 Spam Classification",
        "ℹ️ About"
    ]
)

if page == "ℹ️ About":
    about.show()

elif page == "🎬 Movie Recommendation":
    movies.show()

elif page == "📧 Spam Classification":
    spam.show()

elif page == "🏠 Home":
    st.title("🤖 AI Project Hub")
    st.image("assets/home_banner.jpeg", use_container_width=True)

    st.write("Welcome to the AI Project!")
    st.markdown("""This application combines two Machine Learning models into a single platform.
            - 🎬 **Movie Recommendation System**
            - 📧 **Spam Classification System**
            Choose a project from the sidebar to get started."""
            )
    
      
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🎬 Movie Recommendation")
        st.write("""
        ✔ Find movies similar to your favourite movie.
        ✔ Uses a content-based recommendation algorithm.
        ✔ Get top movie suggestions instantly.""")

    with col2:
        st.subheader("📧 Spam Classification")
        st.write("""
        ✔ Predict whether a message is Spam or Ham.
        ✔ Built using Natural Language Processing.
        ✔ Fast and accurate predictions.""")
    
    
    st.divider()
    
    st.subheader("🛠️ Technologies Used")

    st.write("""
    - Python
    - Streamlit
    - Pandas
    - NumPy
    - Scikit-learn
    - Pickle""")
    
    st.divider()

    st.caption("Developed by Mohd Ajmal | Machine Learning Project")