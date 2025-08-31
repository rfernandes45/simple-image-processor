# simpleimageprocessor/__init__.py

# Expõe as funções principais do pacote para facilitar a importação
from .utils import carregar_imagem, salvar_imagem
from .processing import (
    para_escala_de_cinza,
    redimensionar_imagem,
    aplicar_blur,
    ajustar_brilho_contraste,
)

# Opcional: define o que `from simpleimageprocessor import *` importa
__all__ = [
    'carregar_imagem', 
    'salvar_imagem',
    'para_escala_de_cinza',
    'redimensionar_imagem',
    'aplicar_blur',
    'ajustar_brilho_contraste'
]