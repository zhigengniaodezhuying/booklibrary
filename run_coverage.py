import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 导入所有需要的模块
import app
from app import models
from app.models import Book, User, Role, Log, Comment, Tag
from app import db_fill
from app.main import main
from app.api import api_bp

# 创建实例
book = Book()
user = User()
role = Role()

print('所有模块导入成功')
