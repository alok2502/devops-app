from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>DevOps App v3</h1><p>Fully automated CI/CD to Kubernetes!</p>'

@app.route('/health')
def health():
    return {'status': 'healthy', 'version': '1.0'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
