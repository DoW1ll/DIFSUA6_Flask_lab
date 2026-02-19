import os

basedir = os.path.abspath(
    os.path.dirname(__file__)
)

# print(basedir)

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'instance', 'financial_entries_expanded.db' )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

# print(Config.SQLALCHEMY_DATABASE_URI)