from setuptools import setup

setup(
    name="changeme_pass",
    version="1.0.0",
    py_modules=["changeme_pass"],
    entry_points={
        "console_scripts": [
            "changeme_pass = changeme_pass:main",
        ],
    },
)
