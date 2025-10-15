import sys 
import os 
sys.path.insert(0, os.path.abspath('.')) 
 
def test1(): 
    assert 1 == 1 
 
def test2(): 
    assert 2 + 2 == 4 
 
def test3(): 
    import config 
