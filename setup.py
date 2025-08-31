# setup.py

from setuptools import setup, find_packages

setup(
    name='simpleimageprocessor',
    version='0.1.0',
    author='Seu Nome',
    author_email='seu.email@exemplo.com',
    description='Um pacote simples para processamento de imagens em Python.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/seu-usuario/simpleimageprocessor', # URL do seu repositório
    packages=find_packages(),
    install_requires=[
        'Pillow>=9.0.0',
        'numpy>=1.21.0',
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
)