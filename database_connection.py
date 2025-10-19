class DatabaseConnection:
    def __init__(self, host, port, username, password):
        self.host = host
        self.port = port
        self.username = username
        self.password = password

    def connect(self):
        return f"Connecting to database at {self.host}:{self.port} with username '{self.username}'"


def client():
    main_db = DatabaseConnection('localhost', 3306, 'root', 'password123')
    analytics_db = DatabaseConnection('192.168.1.1', 5432, 'admin', 'securepass')
    cache_db = DatabaseConnection('10.0.0.1', 27017, 'cacheuser', 'cachepass')

    print(main_db.connect())
    print(analytics_db.connect())
    print(cache_db.connect())


client()