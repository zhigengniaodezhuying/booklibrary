import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_module_imports():
    """测试所有模块导入"""
    # 测试主应用导入
    import app
    assert app is not None
    
    # 测试模型导入
    from app import models
    assert models is not None
    
    # 测试模型类导入
    from app.models import Book, User, Role, Log, Comment, Tag
    assert Book is not None
    assert User is not None
    assert Role is not None
    assert Log is not None
    assert Comment is not None
    assert Tag is not None

def test_model_instantiation():
    """测试模型实例化"""
    from app.models import Book, User
    
    # 测试Book实例化
    book = Book()
    book.title = "Python Programming"
    book.author = "John Doe"
    book.isbn = "1234567890"
    
    assert book.title == "Python Programming"
    assert book.author == "John Doe"
    assert book.isbn == "1234567890"
    
    # 测试User实例化
    user = User()
    user.name = "test_user"
    user.email = "user@example.com"
    user.major = "Computer Science"
    
    assert user.name == "test_user"
    assert user.email == "user@example.com"
    assert user.major == "Computer Science"

def test_model_relationships():
    """测试模型关系"""
    from app.models import Book, User, Log
    
    # 创建关联对象
    user = User()
    user.name = "Reader User"
    
    book = Book()
    book.title = "Sample Book"
    
    # 测试日志关系（如果适用）
    log = Log(user, book)
    assert log.user == user
    assert log.book == book
    assert log.returned == 0
