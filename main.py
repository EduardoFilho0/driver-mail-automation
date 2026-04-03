import pyautogui
import time
import pandas as pd
import pyperclip
import os

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True  # mover mouse para o canto interrompe script

# =========================
# FUNÇÃO DE CLIQUE COM LIMITE
# =========================


def clicar_imagem(imagem, cliques=1, tentativas=50, deslocar=False, confidence=0.5):
    """
    Clica em uma imagem na tela.
    - cliques=1: clique simples
    - cliques=2: duplo clique
    - deslocar=True: desloca 20px para não abrir arquivo
    - tentativas: número máximo de tentativas
    - confidence: confiança para localizar imagem (0.0 a 1.0)
    """
    tent = 0
    while tent < tentativas:
        pos = pyautogui.locateCenterOnScreen(imagem, confidence=confidence)
        if pos:
            x, y = pos
            if deslocar:
                x += 20
            if cliques == 2:
                pyautogui.doubleClick(x, y)
            else:
                pyautogui.click(x, y)
            return True
        tent += 1
        time.sleep(1)
    raise Exception(f"Não encontrou a imagem: {imagem}")


# =========================
# 1. Abrir navegador Edge
# =========================
pyautogui.press("win")
pyautogui.write("edge")
pyautogui.press("enter")
time.sleep(5)
pyautogui.hotkey("win", "up")  # maximizar

# =========================
# 2. Acessar Google Drive
# =========================
link = "https://drive.google.com/drive/folders/149xknr9JvrlEnhNWO49zPcw0PW5icxga"
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(10)  # esperar Drive carregar

# =========================
# 3. Abrir pasta EXPORTAR (duplo clique)
# =========================
clicar_imagem("imagens/exportar_drive.png", cliques=2, tentativas=50)
time.sleep(10)  # esperar a pasta carregar completamente

# =========================
# 4. Selecionar arquivo VENDAS usando apenas a seta direita
# =========================
pyautogui.press("right")  # seleciona o arquivo
time.sleep(1)

# =========================
# 5. Clicar botão DOWNLOAD (PNG com confidence)
# =========================
clicar_imagem("imagens/download_vendas.png",
              cliques=1, tentativas=50, confidence=0.8)
time.sleep(10)  # esperar download

# =========================
# 6. Processar Excel
# =========================
downloads = os.path.join(os.path.expanduser("~"), "Downloads")
caminho = os.path.join(downloads, "Vendas - Dez.xlsx")
tabela = pd.read_excel(caminho)

faturamento = tabela["Valor Final"].sum()
qtde = tabela["Quantidade"].sum()

# Formatação brasileira
faturamento_formatado = (
    f"{faturamento:,.2f}"
    .replace(",", "X")
    .replace(".", ",")
    .replace("X", ".")
)

print("Faturamento:", faturamento_formatado)
print("Quantidade:", qtde)

# =========================
# 7. Enviar E-mail
# =========================
pyautogui.hotkey("ctrl", "t")
pyautogui.write("mail.google.com")
pyautogui.press("enter")
time.sleep(15)

clicar_imagem("imagens/escrever_email.png", tentativas=20, confidence=0.5)
time.sleep(5)

pyautogui.write("eduardocomex2015+codigo@gmail.com")
pyautogui.press("tab", presses=2)

pyperclip.copy("Relatório de Vendas")
pyautogui.hotkey("ctrl", "v")
pyautogui.press("tab")

texto = f"""
Prezados,

Segue o relatório de vendas.

Faturamento: R${faturamento_formatado}
Quantidade de produtos vendidos: {qtde}

At.te,
"""

pyperclip.copy(texto)
pyautogui.hotkey("ctrl", "v")

clicar_imagem("imagens/enviar_email.png", tentativas=20, confidence=0.8)

print("E-mail enviado com sucesso!")
