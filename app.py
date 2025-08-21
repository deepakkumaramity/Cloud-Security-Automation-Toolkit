# app.py - Flask Web Dashboard
from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Cloud Security Automation Toolkit</h1><p>Created by Deepak Kumar</p>'

if __name__ == '__main__':
    app.run(debug=True)
