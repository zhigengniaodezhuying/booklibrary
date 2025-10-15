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

def test_book_model_instantiation():
    """测试Book模型实例化（不触发数据库）"""
    from app.models import Book
    
    # 测试Book实例化 - 只设置基本属性，不触发数据库操作
    book = Book()
    book.title = "Python Programming"
    book.author = "John Doe" 
    book.isbn = "1234567890"
    book.publisher = "Test Publisher"
    book.pubdate = "2023-01-01"
    
    assert book.title == "Python Programming"
    assert book.author == "John Doe"
    assert book.isbn == "1234567890"

def test_model_class_properties():
    """测试模型类属性"""
    from app.models import Book, User
    
    # 测试Book类属性
    book_columns = [col.name for col in Book.__table__.columns]
    assert 'title' in book_columns
    assert 'author' in book_columns
    assert 'isbn' in book_columns
    
    # 测试User类属性
    user_columns = [col.name for col in User.__table__.columns]
    assert 'name' in user_columns
    assert 'email' in user_columns

def test_model_methods_exist():
    """测试模型方法存在"""
    from app.models import Book, User
    
    # 检查Book方法
    assert hasattr(Book, 'can_borrow') or hasattr(Book, 'can_borrow_number')
    
    # 检查User方法  
    assert hasattr(User, 'verify_password') or hasattr(User, 'borrowing')
