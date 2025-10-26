from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ppplot",
    version="0.1.0",
    author="ppplot contributors",
    description="A ggplot2-like plotting library for Python using Plotly backend",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[
        "plotly>=5.0.0",
        "pandas>=1.0.0",
    ],
)
