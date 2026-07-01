import streamlit as st

st.set_page_config(page_title="Hello", page_icon="👋", layout="centered")

# Theme toggle using session state
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

# Inject JS to read OS preference on first load and persist in localStorage
theme_js = """
<script>
(function() {
    var saved = localStorage.getItem('hello_theme');
    if (saved) {
        window.parent.postMessage({type: 'streamlit:setComponentValue', value: saved}, '*');
    } else {
        var prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        localStorage.setItem('hello_theme', prefersDark ? 'dark' : 'light');
    }
})();
</script>
"""

# CSS for light and dark themes
light_css = """
<style>
    .stApp { background-color: #f8f9fa; color: #212529; }
    .hello-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 3rem 2.5rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.08);
        text-align: center;
        margin-top: 2rem;
    }
    .hello-title { font-size: 3.5rem; font-weight: 800; color: #1a1a2e; margin-bottom: 0.5rem; }
    .hello-sub { font-size: 1.2rem; color: #6c757d; margin-bottom: 2rem; }
    .theme-btn { float: right; }
    header { background-color: #ffffff !important; }
</style>
"""

dark_css = """
<style>
    .stApp { background-color: #0d1117; color: #e6edf3; }
    .hello-card {
        background: #161b22;
        border-radius: 16px;
        padding: 3rem 2.5rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.4);
        text-align: center;
        margin-top: 2rem;
    }
    .hello-title { font-size: 3.5rem; font-weight: 800; color: #58a6ff; margin-bottom: 0.5rem; }
    .hello-sub { font-size: 1.2rem; color: #8b949e; margin-bottom: 2rem; }
    .theme-btn { float: right; }
    header { background-color: #161b22 !important; }
</style>
"""

# Apply theme CSS
if st.session_state.theme == "light":
    st.markdown(light_css, unsafe_allow_html=True)
else:
    st.markdown(dark_css, unsafe_allow_html=True)

# Header with theme toggle
col1, col2 = st.columns([8, 2])
with col1:
    st.markdown("### Hello App")
with col2:
    icon = "☀️" if st.session_state.theme == "dark" else "🌙"
    label = f"{icon} {'Light' if st.session_state.theme == 'dark' else 'Dark'}"
    if st.button(label, key="theme_toggle"):
        st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
        st.rerun()

st.divider()

# Main content
st.markdown(
    """
    <div class="hello-card">
        <div class="hello-title">👋 Hello, World!</div>
        <div class="hello-sub">Welcome to the Hello App — simple, clean, and ready to go.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<br>", unsafe_allow_html=True)

name = st.text_input("What's your name?", placeholder="Enter your name here...")
if name:
    st.success(f"Hello, **{name}**! Great to meet you! 🎉")
