##大白话核心：用SQL语句对表进行增删改查，用Python代码去执行这些SQL。
1，连接与执行基础
-连接:`conn=sqlite3.connect("库名.db")`
-游标:`cursor=conn.cursor()`
-执行SQL:`cursor.execute("SQL语句",(参数,))`
-提交修改:`conn.commit()`(!只要是增，删，改，必须commit查不需要)。

2，建表(Create)
-`create table if not exists students (id integer primary key,name text,score integer)`
-主键:`id integer primary key`,唯一标识一行，不重复，不手动传就自动递增。
-唯一(`Qnique`):整个表里，绝对不允许出现两个相同的id。(你之前插入`id=1`报错就是这个原因)
-非空(`Not Null`):`id`这一列绝对不能是空的，必须有值。
-自动递增(Auto increment):如果你在插入数据(`insert`)时不传`id`的值，SQLite会自动帮你按`1,2,3,4...`的顺序往下排。(这就是为什么我们写`add_student`是不用传id)
-！铁律：表如果已经存在，改代码里面的`create table`是没用的，旧表结构不会变。

3，增删改查(CRUD)
-增：`insert into 表名 (列1，列2) values (?,?)`(防止SQL注入，用？站位)。
-删：`delete from 表名 where 条件`(按name删会全删，真实场景按id删)。
-改:`update 表名 set 列名=？ where 条件`
-查：`select 列名 from 表名 where 条件`

4,高级查询(排序，分组，统计)
-排序:`order by 列名 desc (降序)`/`asc`(升序，默认)
-取第一条：`limit1`(通常配合`order by score desc limit 1`找第一名)
-聚合函数:`count(*)`(行数),`avg(score)`(平均分),`max(score)`(最高分)，`分组后过滤(having)`
-分组:`group by 列名`(配合聚合函数,必须select分组列)

##代码演示：
`import sqlite3`
`with sqlite3.connect("school.db") as conn:`#连接数据库
    `cursor=conn.cursor()`
    `cursor.execute("select class_name#按班级分列,count(*)#按人数查询,avg(score)#平均分,max(score)#最大值 from students where#判断条件 age>=18 group by class_name having avg(score)>=70 order by avg(score)desc)`#根据条件查询数据库
   `rows=cursor.fetchall()`
`for row in rows:`
    `print(f"班级:{row[0]},人数:{row[1]},平均分:{row[2]:.2f},最高分:{row[3]}")`