from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Rota para a página inicial com o formulário
@app.route('/index')
def index():
    """
    Renderiza a página inicial com o formulário para calcular a área de um retângulo.
    """
    return render_template('index.html')

# Rota para processar os dados do formulário
@app.route('/resultado', methods=['POST'])
def resultado():
    """
    Recebe os dados do formulário, calcula a área e exibe o resultado.
    """
    try:
        # Obtém os dados do formulário
        base = float(request.form['base'])
        altura = float(request.form['altura'])

        # Calcula a área do retângulo
        area = base * altura

        # Retorna a página de resultado com os dados e o cálculo
        return render_template('resultado.html', base=base, altura=altura, area=area)
    
    except (KeyError, ValueError):
        # Redireciona para o formulário se os dados estiverem ausentes ou forem inválidos
        return redirect(url_for('index'))

# Rota para a página do autor
@app.route('/autor')
def autor():
    """
    Renderiza a página com as informações do autor.
    """
    nome_autor = "Seu Nome Completo"
    formacoes = [
        {"curso": "Análise e Desenvolvimento de Sistemas", "instituicao": "Uniexemplo", "ano": "2023"},
        {"curso": "Pós-graduação em Engenharia de Software", "instituicao": "TecnoCampus", "ano": "2025"}
    ]
    experiencias = [
        {"funcao": "Desenvolvedor Júnior", "empresa": "Tech Solutions Ltda.", "ano": "2024 - Atualmente"},
        {"funcao": "Estagiário em TI", "empresa": "Inovações Web", "ano": "2023"}
    ]
    
    return render_template('autor.html', 
                           nome=nome_autor, 
                           formacoes=formacoes, 
                           experiencias=experiencias)

if __name__ == '__main__':
    app.run(debug=True)