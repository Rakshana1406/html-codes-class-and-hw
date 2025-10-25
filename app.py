from flask import Flask, render_template, request, redirect, flash
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'secret-key'
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('june 2 hw form.html')

@app.route('/', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    position = request.form['position']
    cover = request.form['cover']
    resume = request.files['resume']

    if resume and allowed_file(resume.filename):
        filename = secure_filename(resume.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        resume.save(filepath)

        flash('Application submitted successfully!', 'success')
        return redirect('/')
    else:
        flash('Invalid file type. Please upload a PDF.', 'danger')
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
