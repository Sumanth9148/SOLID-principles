class Database:
    def connect(self):
        pass


class MySQLDatabase(Database):
    def connect(self):
        print("Connected to MySQL")


class PostgreSQLDatabase(Database):
    def connect(self):
        print("Connected to PostgreSQL")


class Application:
    def __init__(self, database: Database):
        self.database = database

    def start(self):
        self.database.connect()


db = MySQLDatabase()
app = Application(db)
app.start()


# db = PostgreSQLDatabase()
# app = Application(db)
# app.start()
