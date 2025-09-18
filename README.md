## Pixel Intensity - Análise de Imagens

Este projeto inclui um script para:
- Ler uma imagem do disco
- Exibir a imagem com Matplotlib
- Converter para escala de cinza e exibir seu histograma
- Calcular e plotar os histogramas por canal (R, G, B)

### Arquivo principal
- `script.py`

### Estrutura sugerida
```
PIXEL_INTESITY/
  ├─ DATASET/
  │  ├─ 001.png
  │  ├─ 002.png
  │  └─ 005.jpg
  ├─ script.py
  ├─ CONCEITO.txt
  └─ README.md
```

### Requisitos
- Python 3.8+
- Bibliotecas:
  - matplotlib
  - opencv-python (cv2)

Instalação (Windows PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install matplotlib opencv-python
```

### Como executar
A partir do diretório do projeto:
```powershell
python script.py
```
O script irá:
1. Carregar a imagem definida em `script.py` (por padrão `DATASET/005.jpg` via caminho absoluto)
2. Mostrar a imagem com o título "teste inicial"
3. Converter para escala de cinza e exibir a imagem + histograma de cinza
4. Plotar os histogramas dos canais R, G e B

### Caminho da imagem (Windows)
Evite problemas com barras invertidas usando uma das opções:
- Raw string: `r'C:\Users\...\DATASET\005.jpg'`
- Barras duplicadas: `'C\\\\Users\\\\...\\\\DATASET\\\\005.jpg'`
- Barras normais: `'C:/Users/.../DATASET/005.jpg'`

Recomendação: use caminho relativo dentro de `script.py`:
```python
from pathlib import Path
img_path = Path('DATASET/005.jpg')
```

### Cores (Matplotlib x OpenCV)
- Matplotlib espera RGB
- OpenCV (`cv2.imread`) retorna BGR
- Se usar `cv2.imread`, converta antes de `plt.imshow`:
```python
img = cv2.imread(str(img_path))
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.imshow(img)
```
No código atual, a leitura é feita com `plt.imread`, adequado ao Matplotlib.

### Problemas comuns
- Janela não abre: verifique o ambiente gráfico e erros no console.
- Caminho inválido: confira o caminho; prefira relativo à pasta do projeto.
- Pacote ausente: execute `pip install matplotlib opencv-python`.

### Licença
Uso educacional/demonstrativo.
