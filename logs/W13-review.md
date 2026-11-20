#W13项目实战：数据清洗模块
##这个项目是做什么的
本项目是用于演示python工程化开发。主要功能是读取外部`students.csv`文件，清洗其中的脏数据（去除空格，处理异常标点），并将其转换为标准的字典列表。
###文件结构
-`main.py`:程序主入口，负责调用工具并打印结果。
-`utils.py`:工具模块话，包含核心的数据清洗函数`parse_student_csv`。
-`students.csv`：测试用的原始脏数据文件。
-`reqyurements.txt`:项目依赖清单。
###如何运行
1，确保再`W13-project-demo`目录下打开中端。
2，运行`python main.py`。

###学到了什么
-掌握了跨文件导入模块（`form import`）。
-掌握了`FileNotFoundError`,`IndexError`的排查与异常处理。
-掌握了使用`if`增加代码`安全气囊`的健壮性写法。