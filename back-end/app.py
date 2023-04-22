from flask import Flask
from main import *
from main.models.models import *
from main.api import blueprint


@app.route('/user/register')
def user_register():
    pass
app.register_blueprint(blueprint)

if __name__ == '__main__':
    app.run()




# 1 建数据库 导入数据库
# 2  分模块
# 3 api  api路径 /user/regsiter   /user/login
# 4 写逻辑
# 5  swagger .doc

# 1.初始化 python3 app.py create_all
# 2.运行后端  python3 app.py run
# 3. 删除数据  python3 app.py drop_all


