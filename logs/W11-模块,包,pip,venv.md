##大白话核心：比自己造轮子，把别人写好的工具拿过来用;把大代码拆成小文件。
1，虚拟环境(venv)
-解决什么问题？隔离不同项目的依赖。项目A需要`requests 1.0`,项目B需要`requests 2.0`，不隔离就会打架。
-怎么用？终端里激活：Windows是`.\venv\Scripts\activate`(激活后终端前面会有`(.venv)`).

2,第三方库安装(pip)
-安装:`pip install requests`
-冻结依赖:`pip freeze > requirements.txt`(把当前项目用的所有库版本存下来)。
-一键安装：拿到别人的项目，运行`pip install -r requirements.txt`.

3，模块导入(import)
-导入整个文件:`import utils`(用时写`utils.函数名()`)
-导入特定函数:`from utils import parse_student_csv`(直接写`parse_stuednt_csv()`)
-!路径坑：`import`报错`ModuleNotFoundError`,通常是因为你在错误的工作目录下运行了脚本。

4，外部API调用(requests)
-发请求:`response=requests.get("网址")`或`requests.post(...)`
-状态码:`response.status_code==200`表示成功
-拿数据:`reponse.text`或`response.json()`(大模型API通常返回JSON格式).
