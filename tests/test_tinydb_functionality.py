import pytest
from tinydb import TinyDB, Query
from tinydb.table import Document

def test_tinydb():
    # 初始化数据库
    db = TinyDB(storage=None)  # 使用内存存储

    # 测试插入数据
    doc_id = db.insert({'name': 'John', 'age': 30})
    assert doc_id == 1

    # 测试插入多个数据
    db.insert_multiple([
        {'name': 'Jane', 'age': 25},
        {'name': 'Doe', 'age': 40}
    ])
    assert len(db) == 3

    # 测试查询数据
    User = Query()
    results = db.search(User.name == 'John')
    assert len(results) == 1
    assert results[0]['age'] == 30

    # 测试更新数据
    db.update({'age': 35}, User.name == 'John')
    updated = db.get(User.name == 'John')
    assert updated['age'] == 35

    # 测试删除数据
    db.remove(User.name == 'Jane')
    assert len(db) == 2

    # 测试文档 ID
    assert db.contains(doc_id=1)
    assert db.get(doc_id=1)['name'] == 'John'

    # 测试 upsert
    db.upsert({'name': 'Alice', 'age': 28}, User.name == 'Alice')
    assert len(db) == 3
    assert db.get(User.name == 'Alice')['age'] == 28

    # 测试 drop_table 和 drop_tables
    db.table('new_table').insert({'key': 'value'})
    assert 'new_table' in db.tables()
    db.drop_table('new_table')
    assert 'new_table' not in db.tables()
    db.drop_tables()
    assert len(db.tables()) == 0

    print("All tests passed!")

if __name__ == "__main__":
    test_tinydb()