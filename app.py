from flask import Flask, render_template, request
import os
from face_detect import detect_faces

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static'

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    if request.method == 'POST':
        file = request.files['image']

        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], "input.jpg")
            file.save(filepath)
            result = detect_faces(filepath)

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)
