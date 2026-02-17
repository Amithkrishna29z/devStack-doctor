from setuptools import setup, find_packages

setup(
     name="devdoctor",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "click",
        "psutil",
    ],
    entry_points={
        "console_scripts":[
            "devdoctor=devdoctor.main:cli",
        ],
    },
)