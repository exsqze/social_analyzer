from setuptools import setup, find_packages

setup(
    name="social_analyzer",
    version="1.0.0",
    description="A tool for analyzing trends in esports",
    author="Samsonov Maxym",
    
    packages=find_packages(),
    
    install_requires=[
        "pandas",
        "matplotlib",
        "seaborn"
    ],
    
    entry_points={
        'console_scripts': [
            'run-analyzer=social_analyzer.__main__:main',
        ],
    },
)