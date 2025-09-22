from setuptools import setup, find_packages

setup(
    name="memprofiler",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[],
    author="Prasanna Hegde",
    author_email="prasann.h89@gmail.com",
    description="A Python decorator to profile function execution time and memory usage",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/HegdePrasanna/memprofiler",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
)