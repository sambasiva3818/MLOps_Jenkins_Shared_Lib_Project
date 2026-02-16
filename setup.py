from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name='mlops_jenkins_shared_lib_project',
    version='0.1',
    packages=find_packages(),
    install_requires=requirements,
    description='A shared library for MLOps Jenkins CI/CD project',
    author='Sambasiva'
)