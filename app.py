from flask import Flask, render_template, request, redirect, url_for, session
import random
import string
import os

app = Flask(__name__)
app.secret_key = 'your_super_secret_key'  # Needed for session handling

guests = {}

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Admin login
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        password = request.form.get('password')
        if password == 'csc240':
            session['admin'] = True
            return redirect(url_for('admin'))
        else:
            return render_template('admin_login.html', error='Incorrect password')
    return render_template('admin_login.html')

# Admin dashboard (generate code)
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))

    if request.method == 'POST':
        name = request.form.get('name')
        guest_id = ''.join(random.choices(string.digits, k=4))
        redeem_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        guests[redeem_code] = {'name': name, 'id': guest_id}
        return render_template('admin.html', success=True, name=name, guest_id=guest_id, redeem_code=redeem_code)
    return render_template('admin.html')

# Redeem page
@app.route('/redeem', methods=['GET', 'POST'])
def redeem():
    if request.method == 'POST':
        code = request.form.get('code')
        guest = guests.get(code)
        if guest:
            return redirect(url_for('qr', code=code))
        else:
            return render_template('redeem.html', error='Invalid code')
    return render_template('redeem.html')

# QR page (shows QR with name + id, but only displays code on the page)
@app.route('/qr/<code>')
def qr(code):
    guest = guests.get(code)
    if not guest:
        return redirect(url_for('redeem'))
    name = guest['name']
    guest_id = guest['id']
    return render_template('qr.html', code=code, name=name, guest_id=guest_id)

if __name__ == '__main__':
    app.run(debug=True)
