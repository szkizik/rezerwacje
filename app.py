from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3

app = Flask(__name__)
app.secret_key = "change-me-in-production"  # ustaw bezpiecznie w produkcji
DB_PATH = "events.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/rezerwacja", methods=["POST"])
def rezerwacja():
    imie = request.form.get("imie")
    email = request.form.get("email")
    telefon = request.form.get("telefon")
    data = request.form.get("data")
    miejsce = request.form.get("miejsce")
    rodzaj = request.form.get("rodzaj")
    uwagi = request.form.get("uwagi")

    # Tworzymy tytuł wydarzenia na podstawie rodzaju i miejsca
    title = f"{rodzaj.capitalize()} – {miejsce}"

    conn = get_db_connection()
    conn.execute(
        """
        INSERT INTO events (title, start, imie, email, telefon, miejsce, rodzaj, uwagi)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (title, data, imie, email, telefon, miejsce, rodzaj, uwagi)
    )
    conn.commit()
    conn.close()

    flash("Dziękuję! Twoja rezerwacja została zapisana i pojawi się w kalendarzu.")
    return redirect(url_for("index") + "#rezerwacja")

@app.route("/api/kalendarz")
def api_kalendarz():
    conn = get_db_connection()
    events = conn.execute("SELECT id, title, start, end FROM events").fetchall()
    conn.close()

    # FullCalendar oczekuje listy obiektów JSON
    return jsonify([dict(event) for event in events])

@app.route("/dodaj_event", methods=["POST"])
def dodaj_event():
    title = request.form.get("title")
    start = request.form.get("start")
    end = request.form.get("end")

    conn = get_db_connection()
    conn.execute("INSERT INTO events (title, start, end) VALUES (?, ?, ?)", (title, start, end))
    conn.commit()
    conn.close()

    flash("Wydarzenie dodane do kalendarza!")
    return redirect(url_for("index"))

@app.route("/admin/rezerwacje")
def admin_rezerwacje():
    conn = get_db_connection()
    rezerwacje = conn.execute(
        "SELECT id, imie, email, telefon, miejsce, rodzaj, start, uwagi FROM events ORDER BY start ASC"
    ).fetchall()
    conn.close()
    return render_template("admin_rezerwacje.html", rezerwacje=rezerwacje)

@app.route("/admin/rezerwacje/delete/<int:id>", methods=["POST"])
def delete_rezerwacja(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM events WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    flash("Rezerwacja została usunięta.")
    return redirect(url_for("admin_rezerwacje"))

@app.route("/admin/rezerwacje/edit/<int:id>", methods=["GET", "POST"])
def edit_rezerwacja(id):
    conn = get_db_connection()
    if request.method == "POST":
        imie = request.form.get("imie")
        email = request.form.get("email")
        telefon = request.form.get("telefon")
        data = request.form.get("data")
        miejsce = request.form.get("miejsce")
        rodzaj = request.form.get("rodzaj")
        uwagi = request.form.get("uwagi")
        
        # Update title based on new kind and place
        title = f"{rodzaj.capitalize()} – {miejsce}"

        conn.execute(
            """
            UPDATE events 
            SET title = ?, start = ?, imie = ?, email = ?, telefon = ?, miejsce = ?, rodzaj = ?, uwagi = ?
            WHERE id = ?
            """,
            (title, data, imie, email, telefon, miejsce, rodzaj, uwagi, id)
        )
        conn.commit()
        conn.close()
        flash("Rezerwacja została zaktualizowana.")
        return redirect(url_for("admin_rezerwacje"))
    
    rezerwacja = conn.execute("SELECT * FROM events WHERE id = ?", (id,)).fetchone()
    conn.close()
    return render_template("edit_rezerwacja.html", r=rezerwacja)


if __name__ == "__main__":
    app.run(debug=True)
