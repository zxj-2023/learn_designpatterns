class DatabaseConnection:
    def __init__(self, host, port, username, password):
        self.host = host
        self.port = port
        self.username = username
        self.password = password

    def connect(self):
        return f"Connecting to database at {self.host}:{self.port} with username '{self.username}'"


def connection_factory(db_type):
    """
    工厂函数：根据数据库类型创建相应的数据库连接
    
    Args:
        db_type (str): 数据库类型 ('main', 'analytics', 'cache')
    
    Returns:
        DatabaseConnection: 数据库连接实例
    
    Raises:
        KeyError: 当提供的数据库类型不存在时
    """
    from config import DATABASE_CONFIGS
    if db_type not in DATABASE_CONFIGS:
        raise ValueError(f"Unknown database type: {db_type}. Available types: {list(DATABASE_CONFIGS.keys())}")
    
    return DatabaseConnection(**DATABASE_CONFIGS[db_type])


# 测试工厂模式
if __name__ == "__main__":
    # 使用工厂函数创建不同类型的数据库连接
    main_db = connection_factory('main')
    analytics_db = connection_factory('analytics')
    cache_db = connection_factory('cache')
    
    # 测试连接
    print(main_db.connect())
    print(analytics_db.connect())
    print(cache_db.connect())