from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def conectar():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='', # coloque sua senha do MySQL aqui
        database='testando' # nome do seu banco
    )

@app.route('/')
def index():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM arvores")
    lista = cursor.fetchall()
    conn.close()
    return render_template('index.html', arvores=lista)

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    esp = request.form.get('especie')
    nome = request.form.get('nome_popular')
    alt = request.form.get('altura')
    
    # Pega a lista de CAPs e limita a 20 no servidor
    caps_enviados = request.form.getlist('cap[]')
    caps_filtrados = [c for c in caps_enviados if c.strip()][:20]
    string_caps = ", ".join(caps_filtrados)

    conn = conectar()
    cursor = conn.cursor()
    sql = "INSERT INTO arvores (especie, nome_popular, altura_estimada, lista_caps) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (esp, nome, alt, string_caps))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/editar/<int:id>')
def editar(id):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM arvores WHERE id = %s", (id,))
    arvore = cursor.fetchone()
    conn.close()
    
    # Converte a string do banco de volta para lista para o HTML
    caps_lista = arvore['lista_caps'].split(', ') if arvore['lista_caps'] else []
    return render_template('editar.html', arvore=arvore, caps=caps_lista)

@app.route('/atualizar/<int:id>', methods=['POST'])
def atualizar(id):
    esp = request.form.get('especie')
    nome = request.form.get('nome_popular')
    alt = request.form.get('altura')
    
    caps_enviados = request.form.getlist('cap[]')
    caps_filtrados = [c for c in caps_enviados if c.strip()][:20]
    string_caps = ", ".join(caps_filtrados)

    conn = conectar()
    cursor = conn.cursor()
    sql = "UPDATE arvores SET especie=%s, nome_popular=%s, altura_estimada=%s, lista_caps=%s WHERE id=%s"
    cursor.execute(sql, (esp, nome, alt, string_caps, id))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/deletar/<int:id>')
def deletar(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM arvores WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=8080)