## 介绍

Redis官方实际上并不推荐开发者在Windows使用Redis，所以官方并没有任何关于windows下的Redis版本。

所以微软团队自己搞了一个windows版本的Redis分支用于兼容Redis官方的发布版本。

https://github.com/microsoftarchive/redis

但是这个Redis分支在3.x版本以后就停止维护，后面改成了另一个项目名：memurai。所以memurai就是Redis在Windows下的兼容分支。

官网：https://www.memurai.com/





## 安装

![image-20231007105932045](assets/image-20231007105932045.png)



![image-20231007105952045](assets/image-20231007105952045.png)



![image-20231007110026188](assets/image-20231007110026188.png)

![image-20231007110639571](assets/image-20231007110639571.png)



![image-20231007110234889](assets/image-20231007110234889.png)

如果本地已经安装了其他的正在运行的Redis，则会提示如下：

![image-20231007110751973](assets/image-20231007110751973.png)

此时，选择Retry看下是否能关闭其他的redis，如果不能，则选择Cancel先关闭其他的Redis或者把端口改成其他的，之后再安装memurai即可。



## 进入终端

重新打开一个终端窗口（注意：安装前打开的可能没有加载到最新的环境变量）

```bash
# 指定IP地址，指定端口连接，如果不指定，则默认IP是127.0.0.1，端口为6379
# memurai-cli -h IP地址 -p 端口
```

![image-20231007143219102](assets/image-20231007143219102.png)

memurai实际上就是windows版本的redis。所以memurai-cli也可以连接其他系统的redis终端。