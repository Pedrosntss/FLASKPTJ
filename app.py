#importa o flask - isso
from flask import Flask, render_template

#Cria a aplicação Flask - isso monta o site
app=Flask(__name__)

# O '/' significa a página principal do site (ex: https://localhost:5000/)
@app.route('/')
def pagina_inicial():
    #criação de duas variáveis para enviar o HTML
    texto_para_html = "Esta mensagem veio do macaco pyntudo🐒🍌!"
    minha_lista = ["Maçã", "Banana", "Mimosa", "Laranja"]

    #Render_template procura o arquivo dentro da pasta 'templates'
    #Os parâmetros apóes a vírgula são enviados para o HTML
    return render_template('index.html', mensagem=texto_para_html, lista_exemplo=minha_lista)

#este bloco só executa se rodarmos este arquivo diretamente
if __name__ == '__main__':
    #debug=True significa: Atualiza automaticamente quando salvamos
    #hots='0.0.0.0' permite o acesso a rede local (opcional)
    #port=5000 é a porta padrão do Flask
    app.run(debug=True, host='0.0.0.0', port=5000)

