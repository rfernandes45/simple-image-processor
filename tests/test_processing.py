# tests/test_processing.py

import unittest
from PIL import Image
from simpleimageprocessor import redimensionar_imagem

class TestProcessing(unittest.TestCase):

    def test_redimensionar_imagem(self):
        """Testa se a função de redimensionamento funciona corretamente."""
        # Cria uma imagem de teste em memória
        imagem_original = Image.new('RGB', (100, 200), color = 'red')
        novo_tamanho = (50, 75)
        
        # Redimensiona a imagem usando nossa função
        imagem_redimensionada = redimensionar_imagem(imagem_original, novo_tamanho)
        
        # Verifica se o novo tamanho está correto
        self.assertEqual(imagem_redimensionada.size, novo_tamanho)

if __name__ == '__main__':
    unittest.main()