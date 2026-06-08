from flask import Flask, request,render_template
app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def calculadora():
    montante = None
    if request.method == 'POST':
        principal = float(request.form['principal'])
        taxa = float(request.form['taxa'])
        tempo = float(request.form['tempo'])

        montante = principal * (1 + taxa / 100) ** tempo

    return render_template('form.html', montante=montante)
if __name__ == '__main__':
    app.run(debug=True)