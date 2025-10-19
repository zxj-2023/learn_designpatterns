"""
策略模式实现
"""
from abc import ABC, abstractmethod

class ProcessStrategy(ABC):
    @abstractmethod
    def process_file(self, file_path):
        pass

class ExcelProcessStrategy(ProcessStrategy):
    def process_file(self, file_path):
        print(f'Processing excel file: {file_path}')
    
class CsvProcessStrategy(ProcessStrategy):
    def process_file(self, file_path):
        print(f'Processing csv file: {file_path}')
        
class TxtProcessStrategy(ProcessStrategy):
    def process_file(self, file_path):
        print(f'Processing txt file: {file_path}')
        

# 2. 工厂函数：根据文件扩展名返回对应的处理器（鸭子类型的“调度器”）
def get_file_processor(file_type: str):
    processors = {
        "xlsx": ExcelFileProcessor(),
        "csv": CsvFileProcessor(),
        "txt": TxtFileProcessor(),
    }
    if file_type not in processors:
        raise ValueError(f"Unsupported file type: {file_type}")
    return processors[file_type]


# 3. 主处理器类：只负责协调，不包含具体逻辑
class FileProcessor:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.file_type = file_path.split('.')[-1]
        # 通过工厂获取处理器（鸭子类型：只要它有 process_file 方法就行）
        self.processor = get_file_processor(self.file_type)
    
    def process_file(self):
        # 调用处理器的方法 —— 不关心它是什么类型，只关心它“像鸭子”
        self.processor.process_file(self.file_path)