"""
建造者模式实现
用于构建复杂的DatabaseConnection对象
"""

class DatabaseConnection:
    """数据库连接类 - 支持建造者模式"""
    
    def __init__(self):
        # 基本连接参数
        self.host = None
        self.port = None
        self.username = None
        self.password = None
        
        # 高级连接参数
        self.max_connections = None
        self.timeout = None
        self.enable_ssl = False
        self.ssl_cert = None
        self.connection_pool = None
        self.retry_attempts = None
        self.compression = False
        self.read_preference = None
    
    def connect(self):
        """模拟数据库连接"""
        connection_info = f"Connecting to database at {self.host}:{self.port} with username '{self.username}'"
        return connection_info
    
    def __str__(self):
        return self.connect()


class DatabaseConnectionBuilder:
    """数据库连接建造者类"""
    
    def __init__(self,host,port,username,password):
        self._config = {
            'host': host,
            'port': port,
            'username': username,
            'password': password,
        }
        
    def set_max_connections(self, max_connections):
        """设置最大连接数"""
        if max_connections is not None and max_connections <= 0:
            raise ValueError("Max connections must be positive")
        self._config['max_connections'] = max_connections
        return self
    
    def set_timeout(self, timeout):
        """设置超时时间"""
        if timeout is not None and timeout <= 0:
            raise ValueError("Connect timeout must be positive")
        self._config['timeout'] = timeout
        return self
    
    def enable_ssl(self, ssl_cert=None):
        """启用SSL"""
        self._config['enable_ssl'] = True
        self._config['ssl_cert'] = ssl_cert
        return self
    
    def set_connection_pool(self, connection_pool):
        """设置连接池"""
        self._config['connection_pool'] = connection_pool
        return self
    
    def set_retry_attempts(self, retry_attempts):
        """设置重试次数"""
        self._config['retry_attempts'] = retry_attempts
        return self
    
    def enable_compression(self):
        """启用压缩"""
        self._config['compression'] = True
        return self
    
    def set_read_preference(self, read_preference):
        """设置读取偏好"""
        self._config['read_preference'] = read_preference
        return self
    
    def build(self):
        """构建最终的数据库连接对象"""  
        return DatabaseConnection(**self._config)


# 演示建造者模式的使用
if __name__ == "__main__":
    # 创建一个数据库连接建造者
    builder = DatabaseConnectionBuilder(
        host='localhost',
        port=3306,
        username='root',
        password='password123'
    )
    
    # 使用建造者模式构建数据库连接
    connection = builder.set_max_connections(100) \
                        .set_timeout(30) \
                        .enable_ssl() \
                        .set_connection_pool('my_pool') \
                        .set_retry_attempts(3) \
                        .enable_compression() \
                        .set_read_preference('secondaryPreferred') \
                        .build()
    
    # 测试连接
    print(connection)