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
    