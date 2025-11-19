#!/usr/bin/env python3
"""Setup configuration for map-scraper package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="map-scraper",
    version="0.1.0",
    author="Map Scraper Contributors",
    author_email="",
    description="An open-source tool for extracting business and contact information from map services",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/map-scraper",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
        "requests>=2.28.0",
        "beautifulsoup4>=4.11.0",
        "selenium>=4.0.0",
        "pydantic>=1.10.0",
        "python-dotenv>=0.20.0",
        "aiohttp>=3.8.0",
        "tqdm>=4.64.0",
    ],
    entry_points={
        "console_scripts": [
            "map-scraper=map_scraper.cli:main",
        ],
    },
    include_package_data=True,
    keywords="scraper map business google-maps openstreetmap contact extraction",
)
