"""
数据库配置文件
包含所有数据库连接的配置信息
"""

# 数据库配置字典
DATABASE_CONFIGS = {
    'main': {
        'host': 'localhost',
        'port': 3306,
        'username': 'root',
        'password': 'password123'
    },
    'analytics': {
        'host': '192.168.1.1',
        'port': 5432,
        'username': 'admin',
        'password': 'securepass'
    },
    'cache': {
        'host': '10.0.0.1',
        'port': 27017,
        'username': 'cacheuser',
        'password': 'cachepass'
    }
}

# 可以添加其他配置相关的常量
DEFAULT_TIMEOUT = 30
MAX_CONNECTIONS = 100