import requests
from io import BytesIO
from PIL import Image
import matplotlib.pyplot as plt

def exibir_logo_android_por_link(url_imagem):
    """
    Baixa uma imagem de uma URL e a exibe usando Matplotlib.

    Args:
        url_imagem (str): O link direto para a imagem.
    """
    try:
        # 1. Fazer a requisição HTTP para obter o conteúdo da imagem
        print(f"Baixando imagem de: {url_imagem}")
        response = requests.get(url_imagem)
        response.raise_for_status()  # Levanta exceção para códigos de status ruins (4xx ou 5xx)

        # 2. Abrir a imagem com Pillow a partir do conteúdo binário
        imagem_bytes = BytesIO(response.content)
        img = Image.open(imagem_bytes)

        # 3. Exibir a imagem usando Matplotlib
        print("Exibindo o logo do Android...")
        
        # Cria a figura e os eixos
        fig, ax = plt.subplots()
        
        # Plota a imagem
        ax.imshow(img)
        
        # Remove os eixos (ticks e labels) para uma visualização limpa
        ax.axis('off') 
        
        plt.title('Logo do Android')
        plt.show()

    except requests.exceptions.RequestException as e:
        print(f"Erro ao baixar a imagem: Verifique o link e a conexão. Detalhe: {e}")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

# --- URL do Logo do Android (Exemplo) ---
# Você pode substituir este link por outro que direcione a uma imagem PNG/JPG.
# Exemplo de URL para o logo do Android (Wikimedia Commons)
ANDROID_LOGO_URL = "https://logos-world.net/wp-content/uploads/2021/08/Android-Logo-2008-2014.png"

# Executar a função
if __name__ == "__main__":
    exibir_logo_android_por_link(ANDROID_LOGO_URL)