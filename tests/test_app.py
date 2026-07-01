import importlib
import sys
import types


def test_streamlit_importable():
    import streamlit
    assert streamlit is not None


def test_app_file_exists():
    import os
    assert os.path.exists("app.py"), "app.py must exist"


def test_requirements_file_exists():
    import os
    assert os.path.exists("requirements.txt"), "requirements.txt must exist"


def test_dockerfile_exists():
    import os
    assert os.path.exists("Dockerfile"), "Dockerfile must exist"


def test_app_contains_hello():
    with open("app.py") as f:
        content = f.read()
    assert "Hello" in content, "app.py should contain 'Hello'"


def test_app_contains_theme_toggle():
    with open("app.py") as f:
        content = f.read()
    assert "theme" in content.lower(), "app.py should include theme toggle logic"
