## identitas penyanyi, genre musik, dan catatan tanggal rilis secara akurat. 
## tabel pertama tabel lagu, (ID (lagu primary key), judull lagu, tanggal rilis)
## tabel kedua tabel penyanyi ID penyanyi(primary key), Nama Penyanyi, dan Genre Musik.

import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "spotify.db"

def connect_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS lagu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judullagu VARCHAR(100) NOT NULL,
            tanggalrilis VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    conn.execute ("""
        CREATE TABLE IF NOT EXISTS penyanyi(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            namapenyanyi VARCHAR(100) NOT NULL,
            genremusik VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    conn = connect_db()
    lagu = conn.execute("SELECT * FROM lagu").fetchall()
    penyanyi = conn.execute("SELECT * FROM penyanyi").fetchall()
    conn.close()
    return render_template("index.html", lagu = lagu, penyanyi = penyanyi)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        judullagu = request.form["judullagu"]
        tanggalrilis = request.form["tanggalrilis"]
        namapenyanyi = request.form["namapenyanyi"]
        genremusik = request.form["genremusik"]

        conn = connect_db()
        conn.execute(
            "INSERT INTO lagu (judullagu, tanggalrilis) VALUES (?, ?)",
            (judullagu, tanggalrilis)
        )
        conn.execute(
            "INSERT INTO penyanyi (namapenyanyi, genremusik) VALUES (?, ?)",
            (namapenyanyi, genremusik)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    return render_template("add.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = connect_db()
    lagu = conn.execute(
        "SELECT * FROM lagu WHERE id = ?", (id,)).fetchone()
    if not lagu:
        return "Lagu tidak ditemukan", 404  

    if request.method == "POST":
        judullagu = request.form["judullagu"]
        tanggalrilis = request.form["tanggalrilis"]

        conn.execute(
            "UPDATE lagu SET judullagu = ?, tanggalrilis = ? WHERE id = ?",
            (judullagu, tanggalrilis, id)
        )
        conn.commit()
        conn.close()

    penyanyi = conn.execute(
        "SELECT * FROM penyanyi WHERE id = ?",(id,)).fetchone()
    
    if not penyanyi:
        return "Penyanyi tidak ditemukan", 404  
    
    if request.method == "POST": 
        namapenyanyi = request.form["namapenyanyi"]
        genremusik = request.form["genremusik"]
        
        conn.execute(
            "UPDATE penyanyi SET namapenyanyi = ?, genremusik = ? WHERE id = ?",
            (namapenyanyi,genremusik, id)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    conn.close()
    return render_template("edit.html", lagu=lagu, penyanyi = penyanyi )

@app.route("/delete/<int:id>")
def delete(id):
    conn = connect_db()
    conn.execute("DELETE FROM lagu WHERE id = ?", (id,))
    conn.commit()

    conn.execute("DELETE FROM penyanyi WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("index"))

"""@app.route("/edit-penyanyi/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = connect_db()
    penyanyi = conn.execute(
        "SELECT * FROM penyanyi WHERE id = ?",
        (id,)
    ).fetchone()

    if not penyanyi:
        return "penyanyi tidak ditemukan", 404

    if request.method == "POST":
        namapenyanyi = request.form["namapenyanyi"]
        genremusik = request.form["genremusik"]

        conn.execute(
            "UPDATE books SET namapenyanyi = ?, genremusik = ? WHERE id = ?",
            (namapenyanyi,genremusik, id)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    conn.close()
    return render_template("edit.html", penyanyi=penyanyi)"""


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=6767, debug=True)