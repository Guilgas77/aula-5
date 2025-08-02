#requisções para os sites 
import requests
#traduzir resposta
from bs4 import BeautifulSoup

url = "https://g1.globo.com/"

#fazendo busca do requisição http

resposta = requests.get(url)


#verificar se a requisção deu certo

if resposta.status_code == 200:
    soup = BeautifulSoup(resposta.text, "html.parser")
    print(soup)
else:
    print("Erro ao acessar o site. Código:", resposta.status_code)


noticias = soup.find_all("a", class_="feed-post-link")

print("ultimas noticias do G1")
for i, noticia in enumerate(noticias):
    print(f'{i+1}, {noticia.text}')