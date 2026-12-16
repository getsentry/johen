from pathlib import Path

from setuptools import find_packages, setup

setup(
    name="johen",
    version=Path("version").read_text().strip(),
    package_dir={"": "src"},
    package_data={"johen": ["py.typed"]},
    packages=find_packages(where="src"),
    python_requires=">=3.14",
    install_requires=[],
    setup_requires=[],
    classifiers=[
        "Intended Audience :: Developers",
        "Framework :: Pytest",
        "Topic :: Software Development :: Testing",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3.14",
        "Topic :: Software Development",
    ],
    entry_points={"pytest11": ["johen = johen.pytest"]},
)
