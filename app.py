import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for complaints and comments
complaints = []
comments = []

# Ensure upload folder exists
app.config['UPLOAD_FOLDER'] = 'static/uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ---------------- ROUTES ----------------

# Home - Add Complaint
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        category = request.form['category']

        image = request.files['image']
        filename = image.filename
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(image_path)

        # Save complaint in memory
        complaints.append({
            'title': title,
            'description': description,
            'category': category,
            'image': filename,
            'votes': 0
        })

        return redirect('/dashboard')

    return render_template('index.html')

# Dashboard - Show complaints
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', complaints=complaints)

# Complaint Detail Page
@app.route('/complaint/<int:id>', methods=['GET', 'POST'])
def detail(id):
    if id < len(complaints):
        complaint = complaints[id]

        if request.method == 'POST':
            comment = request.form['comment']
            comments.append({'complaint_id': id, 'comment': comment})

        complaint_comments = [c['comment'] for c in comments if c['complaint_id'] == id]

        return render_template('detail.html', complaint=complaint, comments=complaint_comments)
    else:
        return "Complaint not found", 404

# Vote System
@app.route('/vote/<int:id>')
def vote(id):
    if id < len(complaints):
        complaints[id]['votes'] += 1
        return redirect('/dashboard')
    else:
        return "Complaint not found", 404

# Run the app
if __name__ == "__main__":
    app.run(debug=True)