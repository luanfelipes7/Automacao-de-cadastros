import pyautogui
import time

pyautogui.PAUSE = 1
#link disponiblizado no curso, caso queira testar em outro site, basta alterar o link e as coordenadas do clique
link ='https://dlp.hashtagtreinamentos.com/python/intensivao/login'

pyautogui.press('win')
#usar o navegador opera gx, caso queira usar outro navegador, basta alterar o nome do navegador e as coordenadas do clique
pyautogui.write('Opera GX')
pyautogui.press('enter')

pyautogui.write(link)
pyautogui.press('enter')

time.sleep(3)

pyautogui.click(x=477, y=361)
pyautogui.write('teste@gmail.com')#email de teste, caso queira testar com outro email, basta alterar o texto
pyautogui.press('tab')
pyautogui.write('sua senha muito muito muito dificilima')#senha de teste, caso queira testar com outra senha, basta alterar o texto
pyautogui.press('tab')
pyautogui.press('enter')

time.sleep(3)

import pandas as pd

tabela = pd.read_csv('produtos.csv')#arquivo de teste, caso queira testar com outro arquivo, basta alterar o nome do arquivo e o caminho
print(tabela)


for linha in tabela.index:
    # clicar no campo de código
    pyautogui.click(x=483, y=253)
    # pegar da tabela o valor do campo que a gente quer preencher
    codigo = tabela.loc[linha, "codigo"]
    # preencher o campo
    pyautogui.write(str(codigo))
    # passar para o proximo campo
    pyautogui.press("tab")
    # preencher o campo
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)
    # dar scroll de tudo pra cima
    pyautogui.scroll(5000)
    # Passo 5: Repetir o processo de cadastro até o fim