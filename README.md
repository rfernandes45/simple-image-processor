SimpleImageProcessor
Um pacote simples e educacional para realizar operações básicas de processamento de imagens em Python. Este projeto utiliza as bibliotecas Pillow e NumPy para fornecer uma interface fácil de usar para manipulação de imagens.

Sobre o Projeto
O SimpleImageProcessor foi criado para demonstrar como estruturar, desenvolver e distribuir um pacote Python. Ele oferece um conjunto de funções básicas para tarefas comuns de processamento de imagem, servindo como um ótimo ponto de partida para projetos mais complexos.

Funcionalidades
Conversão para escala de cinza.

Redimensionamento de imagens para um tamanho específico.

Aplicação de filtro de desfoque (Blur Gaussiano).

Ajuste de brilho e contraste.

Funções utilitárias para carregar e salvar imagens facilmente.

Instalação
Para instalar o pacote, certifique-se de ter o Python 3.8+ e o pip. Depois, execute o seguinte comando no seu terminal:

pip install simpleimageprocessor

(Nota: Este comando funcionaria se o pacote estivesse publicado no PyPI. Para instalar localmente a partir do código-fonte, navegue até a pasta raiz do projeto e use pip install . ou pip install -e . para o modo de desenvolvimento.)

O pacote requer as bibliotecas Pillow e NumPy, que serão instaladas automaticamente.

Como Usar
Aqui está um exemplo básico de como carregar uma imagem, aplicar algumas transformações e salvar os resultados em novos arquivos.

import simpleimageprocessor as simp

# 1. Defina os caminhos para sua imagem de entrada e para os arquivos de saída
caminho_entrada = 'caminho/para/sua/imagem.jpg' # Lembre-se de alterar este caminho
caminho_saida_cinza = 'resultado_cinza.jpg'
caminho_saida_pequena = 'resultado_pequeno.jpg'
caminho_saida_viva = 'resultado_viva.jpg'

# 2. Carregar a imagem
print(f"Carregando imagem de: {caminho_entrada}")
img_original = simp.carregar_imagem(caminho_entrada)

if img_original:
    # 3. Aplicar transformações e salvar os resultados

    # Converter para escala de cinza
    print("Convertendo para escala de cinza...")
    img_cinza = simp.para_escala_de_cinza(img_original)
    simp.salvar_imagem(img_cinza, caminho_saida_cinza)

    # Redimensionar a imagem original para 128x128 pixels
    print("Redimensionando a imagem...")
    img_pequena = simp.redimensionar_imagem(img_original, tamanho=(128, 128))
    simp.salvar_imagem(img_pequena, caminho_saida_pequena)

    # Aumentar o contraste e o brilho
    print("Ajustando brilho e contraste...")
    img_viva = simp.ajustar_brilho_contraste(img_original, brilho=20, contraste=1.3)
    simp.salvar_imagem(img_viva, caminho_saida_viva)

    print("\nImagens processadas com sucesso!")

    Funções Disponíveis (API)
simp.carregar_imagem(caminho): Carrega uma imagem do caminho especificado. Retorna um objeto de imagem do Pillow.

simp.salvar_imagem(imagem, caminho_saida): Salva um objeto de imagem no caminho especificado.

simp.para_escala_de_cinza(imagem): Converte a imagem para tons de cinza.

simp.redimensionar_imagem(imagem, tamanho): Redimensiona a imagem. O tamanho deve ser uma tupla (largura, altura).

simp.aplicar_blur(imagem, raio=2): Aplica um desfoque gaussiano. O raio controla a intensidade do desfoque.

simp.ajustar_brilho_contraste(imagem, brilho=0, contraste=1.0): Ajusta o brilho (valores positivos clareiam, negativos escurecem) e o contraste (valores > 1.0 aumentam, < 1.0 diminuem).