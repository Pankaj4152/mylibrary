from setuptools import setup, find_packages

setup(
    name="my_lib",
    version="0.1.0",
    description="A modular Python library for ML, NLP, and Image Processing",
    author="LAAS Team",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "numpy>=1.24,<2.0",
        "pandas>=1.5,<2.2",
        "scikit-learn>=1.3,<1.5",
        "matplotlib>=3.7,<3.9",
        "seaborn>=0.12,<0.13",
        "nltk>=3.8,<4.0",
        "spacy>=3.7,<3.9",
        "opencv-python>=4.8,<5.0",
        "Pillow>=10.0,<11.0"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
)
