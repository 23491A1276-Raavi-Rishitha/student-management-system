from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = []   # simple in-memory storage

# Home page
@app.route('/')
def index():
    return render_template('index.html', students=students)

# Add student
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        course = request.form['course']

        # duplicate check
        for s in students:
            if s['roll'] == roll:
                return "Roll number already exists! <a href='/'>Go Back</a>"

        students.append({"name": name, "roll": roll, "course": course})
        return redirect(url_for('index'))

    return render_template('add.html')


# Edit student
@app.route('/edit/<roll>', methods=['GET', 'POST'])
def edit(roll):
    student = None
    for s in students:
        if s['roll'] == roll:
            student = s

    if request.method == 'POST':
        student['name'] = request.form['name']
        student['course'] = request.form['course']
        return redirect(url_for('index'))

    return render_template('edit.html', student=student)


# Delete student
@app.route('/delete/<roll>')
def delete(roll):
    global students
    students = [s for s in students if s['roll'] != roll]
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)