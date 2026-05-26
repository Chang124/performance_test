from setuptools import setup, find_packages

setup(
    name="pm_test",
    version="1.0.0",
    description="Automated Testing Framework for Incident Management System",
    author="Nguyen Quynh Trang",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "pytest>=7.0",
        "pytest-html>=3.0",
        "mongoengine>=0.24.0",
        "elasticsearch>=7.17,<8.0",
        "requests>=2.28",
        "python-dotenv>=1.0",
        "bson>=0.5",
    ],
)