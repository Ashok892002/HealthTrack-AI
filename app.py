
import re
import streamlit as st

from src.database import (
    initialize_database,
    register_user,
    authenticate_user
)

# Configure page
st.set_page_config(
    page_title="HealthTrack AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize SQLite database
initialize_database()

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

if "user_email" not in st.session_state:
    st.session_state.user_email = ""


# Email validation
def valid_email(email):
    return re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+",
        email.strip()
    ) is not None


# Custom styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #edf5ff, #f8fbff);
}

.login-card {
    background: white;
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #e1eaf5;
}

h1, h2, h3 {
    color: #17365d;
}

[data-testid="stForm"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e1eaf5;
}
</style>
""", unsafe_allow_html=True)


# Login / Signup page
if not st.session_state.logged_in:

    left, right = st.columns([1.1, 1])

    with left:

        st.markdown("## 🩺 HealthTrack AI")

        st.title("Your health journey starts here.")

        st.write(
            "An AI-powered educational prototype for exploring "
            "symptom-based condition suggestions."
        )

        st.info(
            "This is a demonstration application using synthetic data. "
            "It does not provide medical diagnoses."
        )

        st.markdown("---")

        st.markdown("### ✨ Features")

        st.write("📊 AI-based symptom suggestions")
        st.write("📋 Prediction history")
        st.write("👤 Personal user profile")
        st.write("📥 Downloadable prediction reports")

    with right:

        st.markdown("### Welcome!")

        st.write("Sign in or create an account to continue.")

        login_tab, signup_tab = st.tabs(
            ["Login", "Sign Up"]
        )

        # ---------------- LOGIN ----------------

        with login_tab:

            with st.form("login_form"):

                st.subheader("Login to your account")

                login_email = st.text_input("Email address")

                login_password = st.text_input(
                    "Password",
                    type="password"
                )

                login_button = st.form_submit_button(
                    "Login",
                    use_container_width=True
                )

                if login_button:

                    if not login_email.strip() or not login_password:

                        st.error("Please fill in all fields.")

                    elif not valid_email(login_email):

                        st.error("Please enter a valid email address.")

                    else:

                        user = authenticate_user(
                            login_email,
                            login_password
                        )

                        if user:

                            st.session_state.user_name = user["name"]
                            st.session_state.user_email = user["email"]
                            st.session_state.logged_in = True

                            st.success("Login successful!")
                            st.rerun()

                        else:

                            st.error(
                                "Invalid email or password. "
                                "Please try again."
                            )

        # ---------------- SIGNUP ----------------

        with signup_tab:

            with st.form("signup_form"):

                st.subheader("Create your account")

                signup_name = st.text_input("Full name")

                signup_email = st.text_input("Email address")

                signup_password = st.text_input(
                    "Create password",
                    type="password"
                )

                confirm_password = st.text_input(
                    "Confirm password",
                    type="password"
                )

                signup_button = st.form_submit_button(
                    "Create Account",
                    use_container_width=True
                )

                if signup_button:

                    if not all([
                        signup_name.strip(),
                        signup_email.strip(),
                        signup_password,
                        confirm_password
                    ]):

                        st.error("Please fill in all fields.")

                    elif not valid_email(signup_email):

                        st.error("Please enter a valid email address.")

                    elif len(signup_password) < 6:

                        st.error(
                            "Password must contain at least 6 characters."
                        )

                    elif signup_password != confirm_password:

                        st.error("Passwords do not match.")

                    else:

                        success, message = register_user(
                            signup_name,
                            signup_email,
                            signup_password
                        )

                        if success:

                            st.session_state.user_name = signup_name.strip()
                            st.session_state.user_email = signup_email.strip().lower()
                            st.session_state.logged_in = True

                            st.success(message)
                            st.rerun()

                        else:

                            st.error(message)

    st.divider()

    st.caption(
        "HealthTrack AI © 2026 | Educational Prototype"
    )


# Redirect logged-in users to Dashboard
else:

    st.switch_page("pages/Dashboard.py")
