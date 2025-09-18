"""Script para leitura de imagem, visualização e análise de histograma."""
# Importa a API pyplot do Matplotlib para visualização
import matplotlib.pyplot as plt
# Importa OpenCV (cv2) para processamento de imagens
import cv2

# Lê a imagem do disco (raw string evita interpretações de escape como \U)
img = plt.imread(r'C:\Users\bruno\Desktop\COMPUTER VISION\PIXEL_INTESITY\DATASET\005.jpg')
# Exibe a imagem (Matplotlib espera cores em RGB)
plt.imshow(img)
# Define um título simples para a figura
plt.title("teste inicial")
# Mostra a janela/figura (bloqueia até fechar, dependendo do backend)
plt.show()

# grayscale & histogram

# Converte a imagem para escala de cinza (usa conversão BGR→GRAY do OpenCV)
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Cria um layout 1x2 e mostra a imagem em cinza no primeiro painel
plt.subplot(1,2,1), plt.imshow(g, cmap='gray'), plt.axis("off"), plt.title("Grayscale")
# No segundo painel, plota o histograma dos níveis de cinza (256 bins)
plt.subplot(122), plt.hist(g.ravel(),256,[0,256],color='k'), plt.title("Gray Histogram")
# Exibe a figura com a imagem em cinza e seu histograma
plt.show()

# RGB Histograms
# Para cada canal (R, G, B), calcula e plota o histograma correspondente
for i,c in enumerate(('r','g','b')):
    # Calcula histograma do canal i com 256 bins no intervalo [0,256]
    plt.plot(cv2.calcHist([img],[i],None,[256],[0,256]), color=c)
# Ajusta título e rótulos dos eixos do gráfico de histogramas RGB
plt.title("RGB Histograms"), plt.xlabel("Intensity"), plt.ylabel("Frequency")
# Mostra o gráfico com os três histogramas sobrepostos
plt.show()