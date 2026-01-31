#!/usr/bin/env python3
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="git-lazy",
    version="1.0.0",
    author="Your Name",
    author_email="your@email.com",
    description="一键完成 git add + commit + push",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/git-lazy",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Version Control :: Git",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "git-lazy=git_lazy.cli:main",
            "gl=git_lazy.cli:main",  # 短命令别名
        ],
    },
    keywords="git, cli, automation, lazy, commit, push",
)
