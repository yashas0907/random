app.yaml
runtime: python39

# GAE looks for an 'app' object in main.py to start the server
entrypoint: gunicorn -b :$PORT main:app

main.py
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # render_template automatically looks in the /templates folder
    return render_template('index.html', title="Home Page")

if __name__ == '__main__':
    # Local development server
    app.run(host='127.0.0.1', port=8080, debug=True)

reqirements.txt
flask==3.0.0
gunicorn==21.2.0
