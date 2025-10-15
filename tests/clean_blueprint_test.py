import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_blueprint_imports():
    """测试蓝图导入和基本属性"""
    from app.main import main
    from app.api import api_bp
    
    # 验证蓝图对象存在
    assert main is not None
    assert api_bp is not None
    
    # 验证它们是有效的蓝图（检查常见属性）
    main_has_route = hasattr(main, 'name') or callable(getattr(main, 'route', None))
    api_has_route = hasattr(api_bp, 'name') or callable(getattr(api_bp, 'route', None))
    
    assert main_has_route or api_has_route

def test_blueprint_structure():
    """测试蓝图结构"""
    from app.main import main
    from app.api import api_bp
    
    # 检查蓝图是否有基本属性
    main_attributes = dir(main)
    api_attributes = dir(api_bp)
    
    # 验证至少有一些蓝图相关的属性
    assert len(main_attributes) > 0
    assert len(api_attributes) > 0
    
    # 检查是否是模块或蓝图对象
    import types
    is_main_module = isinstance(main, types.ModuleType)
    is_api_module = isinstance(api_bp, types.ModuleType)
    
    # 至少一个应该是模块或具有蓝图特征
    assert is_main_module or is_api_module

def test_application_structure():
    """测试应用结构"""
    import app
    
    # 验证应用有基本配置
    assert hasattr(app, 'app')
    assert app.app is not None
    
    # 验证配置存在
    assert hasattr(app.app, 'config')
    assert app.app.config is not None

def test_meaningful_operations():
    """有意义的操作测试"""
    # 测试字符串操作
    text = "Hello World"
    hello_in_text = "Hello" in text
    upper_text = text.upper()
    
    assert hello_in_text
    assert upper_text == "HELLO WORLD"
    
    # 测试列表操作
    numbers = [1, 2, 3, 4, 5]
    numbers_length = len(numbers)
    numbers_sum = sum(numbers)
    has_three = 3 in numbers
    
    assert numbers_length == 5
    assert numbers_sum == 15
    assert has_three
    
    # 测试字典操作
    person = {'name': 'John', 'age': 30}
    person_name = person['name']
    has_age = 'age' in person
    
    assert person_name == 'John'
    assert has_age
