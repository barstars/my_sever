from flask import Flask

# PARKING
app = Flask(__name__, static_folder=None)

# Подключаем отдельные модули
import parking
import qazaqbatyr
import tests
import eprint
import finance

# Регистрируем маршруты из файлов
app.register_blueprint(parking.bp)
app.register_blueprint(qazaqbatyr.bp)
app.register_blueprint(tests.bp)
app.register_blueprint(eprint.bp)
app.register_blueprint(finance.bp)

@app.route("/")
def main():
    return '''
    <p><a href='/eprint'>eprint</a></p>
    <p><a href='/eprint/pdf'>printpdf</a></p>
    <p><a href='/finance'>finance</a></p>
    <p><a href='/tests'>tests</a></p>
    <p><a href='/qazaqbatyr'>qazaqbatyr</a></p>'''


if __name__ == '__main__':
    app.run(debug=True)
