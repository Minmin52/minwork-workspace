from setuptools import find_namespace_packages, setup

setup(
    name="cli-anything-vectorcraft",
    version="0.1.1",
    description="High-level editorial CLI-Anything harness for VectorCraft in coach-studio.",
    packages=find_namespace_packages(include=["cli_anything.*"]),
    include_package_data=True,
    package_data={
        "cli_anything.vectorcraft": ["skills/*.md", "README.md"],
    },
    install_requires=[
        "click>=8.1.0",
        "Pillow>=11.0.0",
        "prompt_toolkit>=3.0.40",
    ],
    entry_points={
        "console_scripts": [
            "cli-anything-vectorcraft=cli_anything.vectorcraft.vectorcraft_cli:main",
        ],
    },
    python_requires=">=3.11",
)
