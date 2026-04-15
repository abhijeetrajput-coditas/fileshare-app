from flask import Flask, request, jsonify
from flask_cors import CORS
import boto3, os

app = Flask(__name__)
CORS(app)

s3 = boto3.client('s3', region_name='ap-south-1')
BUCKET = os.environ.get('UPLOAD_BUCKET')

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    s3.upload_fileobj(file, BUCKET, file.filename)
    return jsonify({'message': f'{file.filename} uploaded successfully'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
