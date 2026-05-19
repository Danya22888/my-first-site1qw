import random
from flask import Flask, render_template, request

app = Flask(__name__)

PREDICTIONS = [
    "Сегодня отличный день для написания кода! 💻",
    "Вас ждет неожиданный успех в проекте! 🚀",
    "Сделайте перерыв и выпейте чаю ☕",
    "Ошибки в коде — это просто опыт. У вас всё получится! 💪",
    "Скоро вы освоите Python на полную мощность! 🐍",
]

@app.route('/', methods=['GET', 'POST'])
def home():
    user_name = None
    if request.method == 'POST':
        user_name = request.form.get('username')
    random_prediction = random.choice(PREDICTIONS)
    return render_template('index.html', text_prediction=random_prediction, name=user_name)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contacts')
def contacts():
    return render_template('contacts.html')

if __name__ == '__main__':
    app.run(debug=True)
