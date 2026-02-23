from flask import Flask, render_template, request, redirect, url_for
from config import Config
from models import db, FinancialEntry, FinancialNote

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# db paleidimo, lenteliu sukurimo kodas
with app.app_context():
    db.create_all()


################################
# CRUD app
################################

################################
# R read
################################

@app.route("/")
def show_all_rows():  # standartiskai reikia rasyti home vietoj show_all_rows
    """
    List view -  sąrašo rodinys
    """
    search_text = request.args.get('paieska')
    if search_text:
        all_rows = FinancialEntry.query.filter(FinancialEntry.vartotojas.ilike("%" + search_text + "%")).all()
    else:
        all_rows = FinancialEntry.query.all()
    return render_template("index.html", all_rows=all_rows)


@app.route("/entries/<int:entry_id>", methods=['POST', 'GET'])
def show_one_entry(entry_id):
    """
     Detail view - vienos eilutės(vieno vartotojo)
     rodinys
     """
    one_entry_row = FinancialEntry.query.get(entry_id)
    if not one_entry_row:
        return f"Įrašas, kurio id {entry_id} neegzistuoja"
    if request.method == 'POST':
        pastaba = request.form.get('pastaba')
        turinys = request.form.get('turinys')
        svarbumo_lygis = request.form.get('svarbumo_lygis')
        if pastaba and turinys and svarbumo_lygis:
            financial_note = FinancialNote(pastaba=pastaba, turinys=turinys, svarbumo_lygis=svarbumo_lygis)
            financial_note.financial_entry = one_entry_row
            db.session.add(financial_note)
            db.session.commit()
    return render_template("show_one_entry.html", one_entry_row=one_entry_row)


################################
# C Create
################################

@app.route("/new", methods=["GET", "POST"])
def create_new_entry():
    if request.method == "GET":
        return render_template("create_new_entry.html")
    elif request.method == "POST":
        vartotojas = request.form.get("vartotojas")
        turtas = request.form.get("turtas")
        skola = request.form.get("skola")
        pajamos = request.form.get("pajamos")
        investicija = request.form.get("investicija")
        islaidos = request.form.get("islaidos")
        if vartotojas and turtas and skola and pajamos and investicija and islaidos:
            new_entry = FinancialEntry(
                vartotojas=vartotojas,
                turtas=float(turtas),
                skola=float(skola),
                pajamos=float(pajamos),
                investicija=float(investicija),
                islaidos=float(islaidos)
            )
            db.session.add(new_entry)
            db.session.commit()
    return redirect(url_for("show_all_rows"))  # show_all_rows - homepage funkcijos pavadinimas


################################
# U update
################################

@app.route("/entries/update/<int:entry_id>", methods=["GET", "POST"])
def update_entry(entry_id):
    one_entry_row = FinancialEntry.query.get(entry_id)
    if not one_entry_row:
        return f"Įrašas, kurio id {entry_id} neegzistuoja"

    if request.method == "GET":
        return render_template("edit_entry.html", one_entry_row=one_entry_row)

    elif request.method == "POST":
        vartotojas = request.form.get("vartotojas")
        turtas = float(request.form.get("turtas") or 0)
        skola = float(request.form.get("skola") or 0)
        pajamos = float(request.form.get("pajamos") or 0)
        investicija = float(request.form.get("investicija") or 0)
        islaidos = float(request.form.get("islaidos") or 0)
        if vartotojas:
            one_entry_row.vartotojas = vartotojas
            one_entry_row.turtas = turtas
            one_entry_row.skola = skola
            one_entry_row.pajamos = pajamos
            one_entry_row.investicija = investicija
            one_entry_row.islaidos = islaidos
            db.session.commit()
    return redirect(url_for("show_all_rows"))


################################
# D delete
################################

@app.route("/entries/delete/<int:entry_id>", methods=["POST"])
def delete_entry(entry_id):
    one_entry_row = FinancialEntry.query.get(entry_id)
    if one_entry_row:
        db.session.delete(one_entry_row)
        db.session.commit()
    return redirect(url_for("show_all_rows"))


if __name__ == '__main__':
    app.run(port=5011)
