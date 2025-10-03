class DevelopmentConfig:
     SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:Cats7@localhost/Mecshop'
     DEBUG = True
     CACHE_TYPE = 'SimpleCache'
     CACHE_DEFAULT_TIMEOUT = 300
     
class TestingConfig:
    pass

class ProductionConfig:
     pass
     