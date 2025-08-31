# simpleimageprocessor/processing.py

from PIL import Image, ImageFilter
import numpy as np

def para_escala_de_cinza(imagem):
    """Converte uma imagem para escala de cinza."""
    return imagem.convert('L')

def redimensionar_imagem(imagem, tamanho):
    """
    Redimensiona uma imagem para um novo tamanho.
    Tamanho deve ser uma tupla (largura, altura).
    """
    return imagem.resize(tamanho)

def aplicar_blur(imagem, raio=2):
    """Aplica um filtro de desfoque Gaussiano."""
    return imagem.filter(ImageFilter.GaussianBlur(radius=raio))

def ajustar_brilho_contraste(imagem, brilho=0, contraste=1.0):
    """
    Ajusta o brilho e o contraste da imagem.
    - Brilho: -255 a 255
    - Contraste: valores > 1 aumentam, < 1 diminuem.
    """
    # Converte a imagem para um array NumPy para manipulação matemática
    img_np = np.array(imagem).astype('float')
    
    # Aplica a fórmula de contraste e brilho
    img_np = img_np * contraste + brilho
    
    # Garante que os valores de pixel permaneçam no intervalo válido [0, 255]
    img_np = np.clip(img_np, 0, 255)
    
    # Converte o array de volta para uma imagem Pillow
    imagem_ajustada = Image.fromarray(img_np.astype('uint8'))
    
    return imagem_ajustada