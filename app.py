from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Configuración de la Base de Datos
def get_db_connection():
    conn = sqlite3.connect('eventos.db')
    conn.row_factory = sqlite3.Row
    return conn

# Crear la tabla si no existe
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS inscripciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT NOT NULL,
            evento TEXT NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    # Lista de eventos ficticios para la terminación 8
    lista_eventos = [
        {'titulo': 'Bootcamp de IA', 'fecha': '10 Mayo, 2026', 'desc': 'Aprende modelos generativos desde cero.'},
        {'titulo': 'Cumbre de Ciberseguridad', 'fecha': '22 Junio, 2026', 'desc': 'Técnicas avanzadas de protección de datos.'},
        {'titulo': 'Taller de Flask & Jinja', 'fecha': '05 Julio, 2026', 'desc': 'Crea aplicaciones web dinámicas.'}
    ]
    return render_template('index.html', eventos=lista_eventos)

@app.route('/inscribir', methods=['POST'])
def inscribir():
    nombre = request.form['nombre']
    email = request.form['email']
    evento = request.form['evento']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO inscripciones (nombre, email, evento) VALUES (?, ?, ?)',
                 (nombre, email, evento))
    conn.commit()
    conn.close()
    return render_template('gracias.html', nombre=nombre, evento=evento)

@app.route('/admin')
def admin():
    conn = get_db_connection()
    participantes = conn.execute('SELECT * FROM inscripciones ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('admin.html', participantes=participantes)

if __name__ == '__main__':
    app.run(debug=True)