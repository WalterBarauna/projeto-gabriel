from setuptools import setup, find_packages

setup(
    name="carrinho-compras-teste",
    version="1.0.0",
    description="Sistema educacional de carrinho de compras para ensino de teste de software",
    author="Projeto Educacional Senac",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "pytest>=7.0.0",
        "hypothesis>=6.0.0",
        "pytest-cov>=4.0.0"
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Education",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)