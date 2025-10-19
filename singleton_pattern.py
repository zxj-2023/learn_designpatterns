"""
单例模式实现
基于图片中的代码结构，实现DatabaseConnection的单例模式
"""

import threading

class DatabaseConnection:
    """数据库连接单例类"""
    
    _instance = None
    _lock = threading.Lock()  # 线程锁，确保线程安全
    
    def __new__(cls, *args, **kwargs):
        """重写__new__方法实现单例模式"""
        if cls._instance is None:
            with cls._lock:  # 使用双重检查锁定
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self, host, port, username, password):
        """初始化数据库连接参数"""
        # 防止重复初始化
        if hasattr(self, '_initialized'):
            return
        
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self._initialized = True
    
    def connect(self):
        """连接数据库"""
        return f"Connecting to database at {self.host}:{self.port} with username '{self.username}'"

def client():
    db1 = DatabaseConnection(host='localhost', port=3306, username='root', password='password')
    db2 = DatabaseConnection(host='localhost', port=3306, username='root', password='password')
    print(db1 is db2)

client()