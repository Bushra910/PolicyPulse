import streamlit as st

APP_NAME = "PolicyPulse"  # change the app name here

# Browser tab title and page width
st.set_page_config(page_title=APP_NAME, layout="wide")


def show_landing_page():
    """Display the introduction page."""
    # Hero section
    st.title("Stay Informed When Digital Policies Change.")
    st.write(
        f"{APP_NAME} automatically monitors the policies of your favorite online "
        "services and explains important changes in simple language."
    )
    st.caption("In development: monitoring is not working yet.")

    # Two buttons side by side
    left, right, _ = st.columns([1, 1, 4])
    get_started = left.button("Get Started", type="primary")
    login = right.button("Login")
    if get_started or login:
        st.info("Registration and login will be added in Step 2.")

    # Features section
    st.header("Features")
    features = [
        ("Monitor", "Add a policy URL once and check it for changes."),
        ("Compare", "See which words were added or removed."),
        ("Understand", "Read a simple AI explanation of each change."),
    ]
    for column, (title, text) in zip(st.columns(3), features):
        with column.container(border=True):
            st.subheader(title)
            st.write(text)

    # How it works section
    st.header("How it works")
    st.markdown(
        "1. Paste the URL of a public policy page.\n"
        "2. The app saves the first version.\n"
        "3. It checks the page again later.\n"
        "4. You review any changes."
    )


show_landing_page()