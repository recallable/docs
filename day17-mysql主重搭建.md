mysql主重搭建

~~~
负载均衡
原理
查询，添加，修改，删除写入主库binlog  master
slave重库：
io线程读取主库binlog的变化，存入relog中继日志
sql线程，读取relog中继日志写入自己的Binlog
~~~

Mysql-master.sh

~~~
# 1. 创建数据和配置目录（确保目录权限正确）
mkdir -p /opt/mysql/master/{data,conf} /opt/mysql/slave/{data,conf}
chmod -R 777 /opt/mysql  # 临时赋予权限，生产环境需调整为合适权限

# 2. 配置主库(my.cnf)
cat > /opt/mysql/master/conf/my.cnf << 'EOF'
[mysqld]
server-id=1
log_bin=mysql-bin
binlog_do_db=testdb
binlog_ignore_db=mysql
binlog_ignore_db=information_schema
binlog_ignore_db=performance_schema
binlog_ignore_db=sys
character-set-server=utf8mb4
collation-server=utf8mb4_unicode_ci
default-time-zone = '+8:00'
EOF

# 3. 配置从库(my.cnf)
cat > /opt/mysql/slave/conf/my.cnf << 'EOF'
[mysqld]
server-id=2
relay_log=mysql-relay-bin
log_bin=mysql-bin
replicate_do_db=testdb
replicate_ignore_db=mysql
replicate_ignore_db=information_schema
replicate_ignore_db=performance_schema
replicate_ignore_db=sys
character-set-server=utf8mb4
collation-server=utf8mb4_unicode_ci
default-time-zone = '+8:00'
EOF

# 4. 启动主库容器（注意命令在同一行或正确换行）
docker run --name mysql-master -p 3306:3306 \
  -v /opt/mysql/master/data:/var/lib/mysql \
  -v /opt/mysql/master/conf:/etc/mysql/conf.d \
  -e MYSQL_ROOT_PASSWORD=123456 \
  -e MYSQL_DATABASE=testdb \
  --restart always -d mysql:8.0

# 等待主库启动
sleep 10

# 5. 启动从库容器
docker run --name mysql-slave -p 3307:3306 \
  -v /opt/mysql/slave/data:/var/lib/mysql \
  -v /opt/mysql/slave/conf:/etc/mysql/conf.d \
  -e MYSQL_ROOT_PASSWORD=123456 \
  -e MYSQL_DATABASE=testdb \
  --link mysql-master:master \
  --restart always -d mysql:8.0

# 等待从库启动
sleep 10

# 6. 配置主库同步用户
docker exec -it mysql-master mysql -u root -p123456 << 'EOF'
CREATE USER 'repl'@'%' IDENTIFIED WITH mysql_native_password BY 'repl_password';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'%';
FLUSH PRIVILEGES;
EOF

# 获取主库日志信息（手动记录这两个值）
echo "请记录以下主库日志信息："
docker exec -it mysql-master mysql -u root -p123456 -e "SHOW MASTER STATUS;"

# 7. 配置从库（需要手动输入上面获取的日志文件名和位置）
echo "请输入主库的File值（例如mysql-bin.000001）："
read master_log_file
echo "请输入主库的Position值（例如154）："
read master_log_pos

docker exec -it mysql-slave mysql -u root -p123456 << EOF
CHANGE MASTER TO
MASTER_HOST='master',
MASTER_USER='repl',
MASTER_PASSWORD='repl_password',
MASTER_PORT=3306,
MASTER_LOG_FILE='$master_log_file',
MASTER_LOG_POS=$master_log_pos;
START SLAVE;
EOF

# 8. 查看从库状态
echo "从库同步状态："
docker exec -it mysql-slave mysql -u root -p123456 -e "SHOW SLAVE STATUS\G"
    
~~~

执行命令：bash mysql-master.sh

1.使用

~~~
settings.py文件中
DATABASES = {
    # "default": {
    #     "ENGINE": "django.db.backends.sqlite3",
    #     "NAME": BASE_DIR / "db.sqlite3",
    # }
    "master": {
        "ENGINE": "django.db.backends.mysql",  # ORM的底层对接pymysql的核心引擎类
        "NAME": "2402a",  # 数据库名
        "PORT": 3306,  # 端口
        "HOST": "127.0.0.1",  # 数据库IP
        "USER": "root",  # 账号
        "PASSWORD": "mysql123",  # 密码
        "POOL_OPTIONS": {  # pool表示数据库连接池配置，主要为了节省连接数据库的开销，临时存储数据库连接对象
            "POOL_SIZE": 10,  # 默认情况下，打开的数据库连接对象的数量 [1,2,3,4,5,6,7,8,9,10]
            "MAX_OVERFLOW": 30,  # 负载情况下，允许溢出的连接数量  [11,12,13,14,15,16,17,18,19,20]
        },
    },
    "slave": {
        "ENGINE": "django.db.backends.mysql",  # ORM的底层对接pymysql的核心引擎类
        "NAME": "2402a",  # 数据库名
        "PORT": 3306,  # 端口
        "HOST": "127.0.0.1",  # 数据库IP
        "USER": "root",  # 账号
        "PASSWORD": "mysql123",  # 密码
        "POOL_OPTIONS": {  # pool表示数据库连接池配置，主要为了节省连接数据库的开销，临时存储数据库连接对象
            "POOL_SIZE": 10,  # 默认情况下，打开的数据库连接对象的数量 [1,2,3,4,5,6,7,8,9,10]
            "MAX_OVERFLOW": 30,  # 负载情况下，允许溢出的连接数量  [11,12,13,14,15,16,17,18,19,20]
        },
    }
}

手动指定
Users.objects.using('slave1').all()
Users.objects.using('master').create()

django配制主重

~~~

1. **创建数据库路由分发类**：
   在项目合适位置（如`utils`文件夹）创建`db_router.py`文件，编写如下内容实现读写分离：

```python
class MasterSlaveDBRouter(object):
    """数据库主从读写分离路由"""
    def db_for_read(self, model, **hints):
        """读操作使用从数据库"""
        return "slave" 
    def db_for_write(self, model, **hints):
        """写操作使用主数据库"""
        return "master" 
    def allow_relation(self, obj1, obj2, **hints):
        """是否允许关联操作"""
        return True
```



如果有多个从库，可随机选择从库进行读操作：

```python
import random
class MasterSlaveDBRouter(object):
    def db_for_read(self, model, **hints):
        """读操作随机选择一个从数据库"""
        return random.choice(("slave1", "slave2")) 
    def db_for_write(self, model, **hints):
        return "master" 
    def allow_relation(self, obj1, obj2, **hints):
        return True
```



1. **配置读写分离路由**：
   在`settings.py`中配置读写分离路由：

```python
DATABASE_ROUTERS = ('your_app_name.utils.db_router.MasterSlaveDBRouter') 
```

完成上述配置后，Django 就可以根据设置，自动将读操作路由到从库，写操作路由到主库，实现 MySQL 主从配置下的读写分离 。

### 2.什么时候用读写分离

```
1、 你的系统写入数据不多但是存在大量的读取数据功能。  
3、读写分离其实是个比较低端的处理读取并发量的操作，因为还是有对数据库的访问 操作的，但是读写分离相对于其它处理方式而言的好处在于时效性比较高和对系统要求 比较低。 
4、读写分离在效率上是低于页面静态化和缓存服务的，但是好处是不用改动系统代码， 因为都是连接数据库。
5、数据量大的情况下使用的技术不是读写分离，是分表和分库，或者使用分布式存储 引擎，读写分离不能解决数据量大的问题。 
6、系统写入操作并发量大不适合使用读写分离，至于需要什么技术看你的具体业务需 求，而且大量写入操作本身就是个难以处理的大数据问题，但是读写分离从一定程度上 减轻写入操作的负担。
```

### 3.MySQL主从复制原理

```
1. master 将操作语句记录到 binlog 日志中
2. slave 服务器会在一定时间间隔内对 master 二进制日志进行探测其是否发生改变，如 果发生改变
3. slave 开启两个线程:IO 线程和 SQL 线程
  1)IO 线程:负责读取 master 的 binlog 内容到中继日志 relay log 里;
  2)SQL 线程:负责从 relay log 日志里读出 binlog 内容，并更新到 slave 的数据库里
  (保证数据一致)

这里有一个非常重要的一点，就是从库同步主库数据的过程是串行化的， 也就是说主库上并行的操作，在从库上会串行执行。所以这就是一个非常重要 的点了，由于从库从主库拷贝日志以及串行执行 SQL 的特点，在高并发场景 下，从库的数据一定会比主库慢一些，是有延时的。所以经常出现，刚写入主 库的数据可能是读不到的，要过几十毫秒，甚至几百毫秒才能读取到。

如果主库突然宕机，然后恰好数据还没同步到从库，那么有些数据可能在从库上是没有的，有些数据可能就丢失了。所以 MySQL 实际上在这一块有两个机制，一个是半同步复制，用来解决主库数据丢失问题;一个是并行复制，用来解决主从同步延时问题。这个所谓半同步复制，也叫 semi-sync 复制，指的就是主库写入 binlog 日志之后，就会强制立即将数据同步到从库，从库将日志写入自己本地 的 relay log 之后，接着会返回一个 ack 给主库，主库接收到至少一个从库 的 ack 之后才会认为写操作完成了。所谓并行复制，指的是从库开启多个线程，并行读取 relay log 中不同库 的日志，然后并行重放不同库的日志，这是库级别的并行。
```

### 4.解决主从复制延迟有几种常见的方法

```
1. 写操作后的读操作指定发给数据库主服务器
例如，注册账号完成后，登录时读取账号的读操作也发给数据库主服务器。这种方式和业务 强绑定，对业务的侵入和影响较大，如果哪个新来的程序员不知道这样写代码，就会导致一 个 bug。关键业务读写操作全部指向主机，非关键业务采用读写分离
例如，对于一个用户管理系统来说，注册 + 登录的业务读写操作全部访问主机，用户的介 绍、爱好、等级等业务，可以采用读写分离，因为即使用户改了自己的自我介绍，在查询时 却看到了自我介绍还是旧的，业务影响与不能登录相比就小很多，还可以忍受。

2. 读从机失败后再读一次主机
这就是通常所说的“二次读取”，二次读取和业务无绑定，只需要对底层数据库访问的 API 进 行封装即可，实现代价较小，不足之处在于如果有很多二次读取，将大大增加主机的读操作 压力。例如，黑客暴力破解账号，会导致大量的二次读取操作，主机可能顶不住读操作的压 力从而崩溃。

```

### 5.造成 mysql 同步延迟常见原因

```
1)网络:如主机或者从机的带宽打满、主从之间网络延迟很大，导致主上的 binlog 没有 全量传输到从机，造成延迟。
2)机器性能:从机使用了烂机器?比如主机使用 SSD 而从机还是使用的 SATA。
3)从机高负载:有很多业务会在从机上做统计，把从机服务器搞成高负载，从而造成从 机延迟很大的情况
4)大事务:比如在 RBR 模式下，执行带有大量的 delete 操作，这种通过查看 processlist 相关信息以及使用 mysqlbinlog 查看 binlog 中的 SQL 就能快速进行确认
5)锁: 锁冲突问题也可能导致从机的 SQL 线程执行慢，比如从机上有一些 select .... for update 的 SQL，或者使用了 MyISAM 引擎等。
```

~~~
1.阿里云部署nginx，部署mysql单台（主重），创建一张订单表，写一些测试数据
2.main.py  flask文件，写两个接口一个是查询订单的，一个退款的
   查询订单：获取coze传过来的订单号，用pymysql查询数据库订单表，把订单信息返回
   退款接口：获取coze传过来的订单号，查询订单，调用支付宝的转账接口把商户的钱转入用户账号（订单金额）
~~~

