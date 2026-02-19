from app import app, db, FinancialEntry, FinancialNote
import datetime

ENTRIES = [
    {"vartotojas": "Aurimas Valančius", "turtas": 0, "skola": 0, "pajamos": 3300, "investicija": 500, "islaidos": 1000},
    {"vartotojas": "Gabija Žilinskaitė", "turtas": 120000, "skola": 30000, "pajamos": 1800, "investicija": 0,
     "islaidos": 800},
    {"vartotojas": "Dovydas Martynavičius", "turtas": 0, "skola": 10000, "pajamos": 0, "investicija": 1500,
     "islaidos": 350},
    {"vartotojas": "Eglė Stankutė", "turtas": 80000, "skola": 0, "pajamos": 2200, "investicija": 0, "islaidos": 930},
    {"vartotojas": "Karolina Petrova", "turtas": 0, "skola": 1200, "pajamos": 2000, "investicija": 700,
     "islaidos": 850},
    {"vartotojas": "Tadas Lukšas", "turtas": 15000, "skola": 0, "pajamos": 600, "investicija": 300, "islaidos": 370},
    {"vartotojas": "Rūta Grigaitė", "turtas": 90000, "skola": 20000, "pajamos": 2500, "investicija": 0,
     "islaidos": 1070},
    {"vartotojas": "Mantas Ežerskis", "turtas": 0, "skola": 8000, "pajamos": 400, "investicija": 2000, "islaidos": 350},
    {"vartotojas": "Viktorija Juodvalkė", "turtas": 0, "skola": 1500, "pajamos": 2700, "investicija": 1000,
     "islaidos": 1150},
    {"vartotojas": "Andrius Vaitiekūnas", "turtas": 130000, "skola": 0, "pajamos": 900, "investicija": 600,
     "islaidos": 1300},
]


def populate():
    # Optional: clear old data
    # db.session.query(FinancialEntry).delete()
    financial_entry_rows = []
    for data in ENTRIES:
        entry = FinancialEntry(
            vartotojas=data["vartotojas"],
            turtas=data["turtas"],
            skola=data["skola"],
            pajamos=data["pajamos"],
            investicija=data["investicija"],
            islaidos=data["islaidos"],
            # ivedimo_data=datetime.datetime.now()
        )
        financial_entry_rows.append(entry)

    entry1: FinancialEntry = financial_entry_rows[0]
    entry1.financial_notes.extend([
        FinancialNote(pastaba="Mėnesio peržiūra", turinys="Peržiūrėti visas savo išlaidas.", svarbumo_lygis=3,
                      sukurta=datetime.datetime.now()),
        FinancialNote(pastaba="Prenumeratos", turinys="Atsisakyti nereikalingų prenumeratų.", svarbumo_lygis=2,
                      sukurta=datetime.datetime.now()),
        FinancialNote(pastaba="Taupymo planas", turinys="Atidėti 10% pajamų kiekvieną mėnesį.", svarbumo_lygis=4,
                      sukurta=datetime.datetime.now()),
    ])
    entry2: FinancialEntry = financial_entry_rows[1]
    entry2.financial_notes.extend([
        FinancialNote(pastaba="Investavimo idėja", turinys="Pasidomėti ETF fondais.", svarbumo_lygis=4,
                      sukurta=datetime.datetime.now()),
        FinancialNote(pastaba="Rizikos įvertinimas", turinys="Įvertinti portfelio diversifikaciją.", svarbumo_lygis=5,
                      sukurta=datetime.datetime.now()),
    ])
    entry3: FinancialEntry = financial_entry_rows[2]
    entry3.financial_notes.extend([
        FinancialNote(pastaba="Biudžeto korekcija", turinys="Padidinti maisto biudžetą.", svarbumo_lygis=2,
                      sukurta=datetime.datetime.now()),
    ])

    db.session.add_all(financial_entry_rows)
    db.session.commit()
    print("Database populated with financial entries.")


if __name__ == "__main__":
    with app.app_context():
        populate()
