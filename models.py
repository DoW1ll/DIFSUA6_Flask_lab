from flask_sqlalchemy import SQLAlchemy
import datetime

# db objektas
db = SQLAlchemy()


class FinancialEntry(db.Model):
    __tablename__ = "financial_entries"

    id = db.Column(db.Integer, primary_key=True)
    vartotojas = db.Column(db.String, nullable=False)

    # STOCK
    turtas = db.Column(db.Float, default=0)
    skola = db.Column(db.Float, default=0)

    # FLOW
    pajamos = db.Column(db.Float, default=0)
    investicija = db.Column(db.Float, default=0)  # investiciju_graza
    islaidos = db.Column(db.Float, default=0)

    last_update = db.Column(db.DateTime, default=datetime.datetime.now)
    financial_notes = db.relationship("FinancialNote", backref="financial_entry", cascade="all, delete-orphan")

    @property
    def net_worth(self):
        """Turtas - skola"""
        return self.turtas - self.skola

    @property
    def total_balance(self):
        """Pajamos + investicija - islaidos"""
        return self.pajamos + self.investicija - self.islaidos

    def __str__(self):
        return (f" {self.id} | "
                f" {self.vartotojas} |"
                f" {self.turtas} | "
                f" {self.skola} |"
                f" {self.pajamos} |"
                f" {self.investicija} |"
                f" {self.islaidos} |"
                f" {self.last_update}"
                )


class FinancialNote(db.Model):
    __tablename__ = "financial_notes"

    id = db.Column(db.Integer, primary_key=True)
    pastaba = db.Column(db.String, nullable=False)  # trumpas pavadinimas
    turinys = db.Column(db.Text)  # pilnas tekstas
    svarbumo_lygis = db.Column(db.Integer, default=1)  # 1–5
    sukurta = db.Column(db.DateTime, default=datetime.datetime.now)

    financial_entry_id = db.Column(
        db.Integer,
        db.ForeignKey("financial_entries.id"),
        nullable=False
    )

    # financial_entries susikuria automatiskai del backref prie financial_notes (class FinancialEntry)

    def __str__(self):
        return (f" {self.id} | "
                f"{self.pastaba} |"
                f"{self.turinys} |"
                f"{self.svarbumo_lygis} "
                )
