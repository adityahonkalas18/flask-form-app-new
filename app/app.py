from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# DB connection config
db_config = {
    'host': 'db',
    'user': 'root',
    'password': 'example',
    'database': 'form_db'
}

@app.route('/')
def form():
    return '''
        <h2>User Form</h2>
        <form method="POST" action="/submit">
            Name: <input type="text" name="name" required><br><br>
            Address: <input type="text" name="address" required><br><br>
            Age: <input type="number" name="age" required><br><br>
            <input type="submit" value="Submit">
        </form>
    '''

@app.route('/submit', methods=["POST"])
def submit():
    name = request.form['name']
    address = request.form['address']
    age = request.form['age']

    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, address, age) VALUES (%s, %s, %s)",
        (name, address, age)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
