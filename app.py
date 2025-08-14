from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/agreger_persons', methods=['POST'])
def agregar_persona():
    # Obtener datos del formulario
    data = {
        'documento': request.form.get('documento'),
        'nombre': request.form.get('rombre'),  # Nota: 'rombre' debe coincidir con el name del input
        'edad': request.form.get('edad')
    }
    return render_template('index.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)