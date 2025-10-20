from tinydb import TinyDB, Query
from tinydb.storages import JSONStorage
from tinydb.middlewares import CachingMiddleware

def main():
    # 初始化数据库
    db = TinyDB('test.json')

    # 插入数据
    db.insert({'int': 1, 'char': 'a'})
    db.insert({'int': 1, 'char': 'b'})

    # 查询数据
    User = Query()
    print("查询name为John的记录:")
    print(db.search(User.name == 'John'))

    print("查询name为John且age小于等于30的记录:")
    print(db.search((User.name == 'John') & (User.age <= 30)))

    print("查询name为John或name为Bob的记录:")
    print(db.search((User.name == 'John') | (User.name == 'Bob')))

    print("查询name不为John的记录:")
    print(db.search(~(User.name == 'John')))

    print("对age字段应用map函数查询:")
    print(db.search((User.age.map(lambda x: x + x) == 44)))

    # 表操作
    table = db.table('name')
    table.insert({'value': True})
    print("表内容:")
    print(table.all())

    # 使用中间件
    db_with_middleware = TinyDB('test_db_with_middleware.json', storage=CachingMiddleware(JSONStorage))
    db_with_middleware.insert({'key': 'value'})
    print("使用中间件的数据库内容:")
    print(db_with_middleware.all())

if __name__ == "__main__":
    main()