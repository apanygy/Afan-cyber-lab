
from flask import Flask, request, redirect, session, render_template_string
import re

app = Flask(__name__)
app.secret_key = "afan-demo-secret"

STYLE = """
<style>
body{background:#07111f;color:#e5faff;font-family:Arial;margin:0}
header{background:#0b1c30;padding:22px;border-bottom:1px solid #00eaff}
h1,h2{color:#00eaff}
main{padding:20px}
.card{background:#10243a;padding:20px;margin:15px 0;border:1px solid #07566a;border-radius:12px}
input{padding:12px;width:90%;margin:8px 0}
button,.btn{background:#00cfe8;color:#00121b;padding:12px;border:0;border-radius:7px;text-decoration:none;font-weight:bold}
a{color:#00eaff}
</style>
"""

def page(content):
    return render_template_string(STYLE + """
    <header><h1>AFAN CYBER LAB</h1>
    <small>CYBERSECURITY LEARNING PLATFORM</small></header>
    <main>""" + content + "</main>")

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        if request.form.get("username") == "admin" and request.form.get("password") == "belajar123":
            session["login"] = True
            return redirect("/")
        return page("<div class='card'><h2>Login gagal!</h2><a href='/'>Coba lagi</a></div>")

    if not session.get("login"):
        return page("""
        <div class="card"><h2>LOGIN</h2>
        <form method="POST">
        <input name="username" placeholder="Username" required>
        <input name="password" type="password" placeholder="Password" required>
        <button>LOGIN</button></form></div>
        """)

    return page("""
    <h2>WELCOME, AFAN!</h2>
    <p>Status: 🟢 ONLINE</p>
    <div class="card"><h3>Password Security Lab</h3>
    <p>Latihan memeriksa kekuatan password.</p><a href="/password">BUKA LAB</a></div>
    <div class="card"><h3>Network Learning Lab</h3>
    <p>Belajar IP, DNS, dan port.</p><a href="/network">BUKA LAB</a></div>
    <div class="card"><h3>Security Simulator</h3>
    <p>Belajar konsep keamanan secara aman.</p><a href="/security">BUKA LAB</a></div>
    <div class="card"><h3>Coding Tutorial</h3>
    <p>Belajar Python dari dasar.</p><a href="/coding">BUKA LAB</a></div>
    <a href="/logout">LOGOUT</a>
    """)

@app.route("/password", methods=["GET","POST"])
def password():
    if not session.get("login"):
        return redirect("/")
    hasil = ""
    if request.method == "POST":
        p = request.form.get("password","")
        skor = sum([
            len(p) >= 12,
            bool(re.search(r"[A-Z]",p)),
            bool(re.search(r"[a-z]",p)),
            bool(re.search(r"[0-9]",p)),
            bool(re.search(r"[^A-Za-z0-9]",p))
        ])
        status = ["Sangat lemah","Lemah","Cukup","Bagus","Kuat","Sangat kuat"][skor]
        hasil = f"<h3>Hasil: {status}</h3><p>Skor: {skor}/5</p>"
    return page("""
    <div class="card"><h2>PASSWORD SECURITY LAB</h2>
    <p>Masukkan password contoh, jangan gunakan password asli.</p>
    <form method="POST">
    <input type="password" name="password" placeholder="Password contoh" required>
    <button>PERIKSA</button></form>
    """ + hasil + """
    <p><a href="/">KEMBALI</a></p></div>
    """)

@app.route("/network")
def network():
    if not session.get("login"): return redirect("/")
    return page("""
    <div class="card"><h2>NETWORK LEARNING</h2>
    <p>IP Address: alamat perangkat dalam jaringan.</p>
    <p>DNS: menerjemahkan nama domain menjadi alamat IP.</p>
    <p>Port: jalur komunikasi layanan jaringan.</p>
    <a href="/">KEMBALI</a></div>
    """)

@app.route("/security")
def security():
    if not session.get("login"): return redirect("/")
    return page("""
    <div class="card"><h2>SECURITY SIMULATOR</h2>
    <p>Pelajari cara mengenali tautan mencurigakan.</p>
    <p>Tips: periksa domain, jangan bagikan OTP, dan gunakan autentikasi dua faktor.</p>
    <a href="/">KEMBALI</a></div>
    """)

@app.route("/coding")
def coding():
    if not session.get("login"): return redirect("/")
    return page("""
    <div class="card"><h2>CODING TUTORIAL</h2>
    <p>Python adalah bahasa pemrograman.</p>
    <pre>print("Hello AFAN!")</pre>
    <p>Kode tersebut menampilkan tulisan Hello AFAN!</p>
    <a href="/">KEMBALI</a></div>
    """)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="127.0.0.1",port=5000,debug=False)

