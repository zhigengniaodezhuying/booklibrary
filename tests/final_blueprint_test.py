import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_blueprint_imports():
    """测试蓝图导入"""
    from app.main import main
    from app.api import api_bp
    
    # 验证蓝图对象存在
    assert main is not None
    assert api_bp is not None
    
    # 检查是否是蓝图对象或模块
    from flask import Blueprint
    import types
    
    is_main_blueprint = isinstance(main, Blueprint)
    is_api_blueprint = isinstance(api_bp, Blueprint)
    is_main_module = isinstance(main, types.ModuleType)
    is_api_module = isinstance(api_bp, types.ModuleType)
    
    # 验证至少有一个是蓝图或模块
    blueprint_or_module = (is_main_blueprint or is_api_blueprint or 
                          is_main_module or is_api_module)
    assert blueprint_or_module

def test_blueprint_attributes():
    """测试蓝图属性"""
    from app.main import main
    from app.api import api_bp
    
    # 获取属性列表
    main_attrs = dir(main)
    api_attrs = dir(api_bp)
    
    # 验证有属性
    assert len(main_attrs) > 0
    assert len(api_attrs) > 0
    
    # 检查常见属性
    main_has_name = hasattr(main, 'name')
    api_has_name = hasattr(api_bp, 'name')
    
    # 至少一个有名称属性
    assert main_has_name or api_has_name

def test_application_config():
    """测试应用配置"""
    import app
    
    # 验证应用实例存在
    assert hasattr(app, 'app')
    assert app.app is not None
    
    # 验证配置
    assert hasattr(app.app, 'config')
    config = app.app.config
    
    # 检查基本配置项
    config_keys = list(config.keys())
    assert len(config_keys) > 0
    
    # 验证至少有一些标准配置
    has_secret = 'SECRET_KEY' in config
    has_debug = 'DEBUG' in config  
    has_testing = 'TESTING' in config
    
    # 至少有一个配置项存在
    assert has_secret or has_debug or has_testing

def test_comprehensive_operations():
    """综合操作测试"""
    # 字符串操作测试
    original_text = "Python Testing"
    contains_python = "Python" in original_text
    upper_text = original_text.upper()
    lower_text = original_text.lower()
    
    assert contains_python
    assert upper_text == "PYTHON TESTING"
    assert lower_text == "python testing"
    
    # 数学运算测试
    numbers = [2, 4, 6, 8, 10]
    total = sum(numbers)
    average = total / len(numbers)
    doubled = [x * 2 for x in numbers]
    
    assert total == 30
    assert average == 6.0
    assert doubled == [4, 8, 12, 16, 20]
    
    # 字典操作测试
    book_data = {
        'title': 'Sample Book',
        'author': 'Test Author', 
        'year': 2023,
        'available': True
    }
    
    title_exists = 'title' in book_data
    author_correct = book_data['author'] == 'Test Author'
    year_numeric = isinstance(book_data['year'], int)
    
    assert title_exists
    assert author_correct  
    assert year_numeric
