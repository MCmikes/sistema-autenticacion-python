import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from flask import Flask, render_template, request, redirect, session,url_for
from sistema_logs import verificar_credenciales

app = Flask(__name__)

app.secret_key = 'super_secreto_key'

@app.route('/', methods=['GET','POST'])
def login():
    error = None

    if request.method == 'POST':

        usuario = request.form['nombre']
        contrasena = request.form['contrasena']

        if verificar_credenciales(usuario, contrasena):
            session['user'] = usuario
            return redirect(url_for('perfil'))
        else:
            error = 'Credenciales inválidas'
    
    return render_template('login.html', error = error)

@app.route('/perfil')
def perfil():
    if 'user' in session:
        return render_template('perfil.html', user = session['user'])
    return redirect(url_for('login'))

if __name__ =='__main__':
    app.run(debug=True)


