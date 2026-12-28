#!/usr/bin/env python

from pathlib import Path

from setuptools import find_packages, setup

required = Path(__file__).with_name("requirements.txt").read_text().splitlines()

setup(
    name="unityagents",
    version="0.4.0",
    description="Unity Machine Learning Agents",
    license="Apache License 2.0",
    author="Unity Technologies",
    author_email="ML-Agents@unity3d.com",
    url="https://github.com/Unity-Technologies/ml-agents",
    packages=find_packages(exclude=["tests"]),
    python_requires=">=3.12",
    install_requires=required,
    long_description=(
        "Unity Machine Learning Agents allows researchers and developers "
        "to transform games and simulations created using the Unity Editor into environments "
        "where intelligent agents can be trained using reinforcement learning, evolutionary "
        "strategies, or other machine learning methods through a simple to use Python API."
    ),
)
