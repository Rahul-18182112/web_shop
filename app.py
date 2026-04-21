from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Make sure index.html is inside a 'templates' folder
    # and style.css is inside a 'static' folder
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)