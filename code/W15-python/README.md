## 想修改/扩展项目

### 换模型
改`client.chat.completions.create`里的`model`参数（注意有两处需要换。）

### 新增一个工具
需要改三处：
- 写一个本地函数
- 给`tools`工具说明列表里加一条说明
- 在`if function_name == ...`加一个分支，来调用函数