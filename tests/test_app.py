from pathlib import Path

from streamlit.testing.v1 import AppTest


def find(elements, label):
    return next(element for element in elements if element.label == label)


def test_demo_search_clear():
    app = AppTest.from_file(Path(__file__).parents[1] / "app.py", default_timeout=20).run()
    assert not app.exception
    find(app.button, "Load demo memories").click().run()
    assert not app.exception
    assert app.metric[0].value == "8"
    find(app.text_input, "Search memories").set_value("inspection")
    find(app.button, "Retrieve memories").click().run()
    assert not app.exception
    assert any("Supplier inspection plan" in item.value for item in app.text)
    find(app.checkbox, "Confirm clear all session memories").check().run()
    find(app.button, "Clear all").click().run()
    assert app.metric[0].value == "0"


def test_add_custom_memory():
    app = AppTest.from_file(Path(__file__).parents[1] / "app.py", default_timeout=20).run()
    find(app.text_input, "Memory title").set_value("Custom memory")
    find(app.text_area, "Memory content").set_value("Alpha beta gamma")
    find(app.button, "Save memory").click().run()
    assert not app.exception
    assert app.metric[0].value == "1"
    find(app.text_input, "Search memories").set_value("gamma")
    find(app.button, "Retrieve memories").click().run()
    assert any("Alpha beta gamma" in item.value for item in app.text)
