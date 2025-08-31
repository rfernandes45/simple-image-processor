# simpleimageprocessor/utils.py

from PIL import Image

def carregar_imagem(caminho_arquivo):
    """
    Carrega uma imagem a partir de um caminho de arquivo.
    Retorna um objeto de imagem do Pillow.
    """
    try:
        imagem = Image.open(caminho_arquivo)
        return imagem
    except FileNotFoundError:
        print(f"Erro: Arquivo não encontrado em '{caminho_arquivo}'")
        return None
    except Exception as e:
        print(f"Erro ao carregar a imagem: {e}")
        return None

def salvar_imagem(imagem, caminho_arquivo):
    """
    Salva um objeto de imagem do Pillow em um arquivo.
    """
    try:
        imagem.save(caminho_arquivo)
        print(f"Imagem salva com sucesso em '{caminho_arquivo}'")
    except Exception as e:
        print(f"Erro ao salvar a imagem: {e}")