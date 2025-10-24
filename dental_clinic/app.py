from flask import Flask, render_template, request
from flask_mail import Mail, Message

app = Flask(__name__)

app.config['MAIL_SERVER'] = 'vladosstrochukk@gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'vladosstrochukk@gmail.com' 
app.config['MAIL_PASSWORD'] = 'your_app_password'     # <- заміни
app.config['MAIL_DEFAULT_SENDER'] = 'vladosstrochukk@gmail.com'  

mail = Mail(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/send-message', methods=['POST'])
def send_message():
    name = request.form['name']
    phone = request.form['phone']

    msg = Message("Новий запит із сайту", recipients=['vladosstrochukk@gmail.com'])
    msg.body = f"Ім'я: {name}\nТелефон: {phone}"

    try:
        mail.send(msg)
        return "Повідомлення успішно надіслано!"
    except Exception as e:
        print(e)
        return "Сталася помилка при надсиланні повідомлення."

if __name__ == '__main__':
    app.run(debug=True)
