from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculocompras', methods=['GET', 'POST'])
def calculocompras():
    if request.method == 'POST':
        nombre= str(request.form['nombre'])
        edad= int(request.form['edad'])
        tarros = int(request.form['tarros'])
        preciotarro= 9000
        totaltarro= tarros*preciotarro
        if edad >= 18 and edad<=30:
            resultado = totaltarro*(15/100)
            totalPagar= totaltarro-resultado
        elif edad > 30 :
            resultado =totaltarro*(25/100)
            totalPagar = totaltarro - resultado
        else:
            resultado=0
            totalPagar = totaltarro
        return render_template('/calculocompras.html', resultado =resultado,nombre=nombre,totaltarro=totaltarro,totalPagar=totalPagar)

    return render_template('/calculocompras.html')

@app.route('/iniciosesion', methods=['GET','POST'])
def iniciosesion():
    if request.method == 'POST':
        nombre= str(request.form['nombre'])
        contraseña= str(request.form['contraseña'])
        if nombre=='juan' and contraseña=='admin' :
            resultado='Bienvenido administrador Juan'
        elif nombre=='pepe' and contraseña=='user' :
            resultado= 'Bienvenido usuario pepe'
        else:
            resultado= 'Usuario o contraseña incorrectos'
        return render_template('/iniciosesion.html', nombre=nombre,contraseña=contraseña,resultado=resultado)
    return render_template('/iniciosesion.html')



if __name__ == '__main__':
    app.run(debug=True)