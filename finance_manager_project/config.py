import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'replace_with_a_random_secret')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'mysql+mysqlconnector://root:quanganh2607@localhost/finance_manager'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
