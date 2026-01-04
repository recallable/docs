<img src="images/1.png">

~~~
项目中所有数据用admin后台添加


首页：（首页推荐功能）
展示分类 以及 分类下的商品

分类表
id name pid is_recommend（1是 0 不是）
商品表
id  name pic  price  store  is_recommend（1是 0 不是） level(显示顺序 1 2 3 4) views(总浏览量)

二种实现方式
1.接口（返回分类列表，获取分类id，如果存在返回分类下的商品，如果不存在返回第一个分类下的商品）
{"code":200,'clist':[],'glist':[]}
2.接口（返回分类及分类下的商品）
[{"id":1,"name":'分类1','son':[{},{},{}]}]


实现步骤：
1.创建分类表和商品表（一对多外键）
2.配制admin后台   (python3 manage.py createsuperuser )
3.写接口返回{"code":200,'clist':[],'glist':[]}  drf+序列化器
4.和前端联调

第二种方式
{"code":200,"clist":[{"id":1,"name":'分类1','goods':[{},{},{}]}]}(嵌套序列化器反向查询)


请求地址
请求方式
传入参数：cateid
响应结果：{"code":200,'clist':[],'glist':[]}



~~~

<img src="images/2.png">

<img src="images/3.png">

~~~
分页排序展示商品列表
接口：
1.获取所有商品
2.分页（获取页面，默认1）
3.导入paginator类
4.排序（传递参数排序，默认按id排序，如果价格和人人气存在）

地址：http://localhost:8000/users/goodsm
请求方式 ：get
传参：{“page”:1,'ordering':'price/viewscount'}
响应:{"code":200,"glist":[],'tcount':10,'pagesize':5}
~~~

<img src="images/4.png">

~~~
展示详细信息
更新总浏览量（同一个ip地址1分钟内算一次（装饰器））
点击加入购物车（判断是否登录，如果已经登录加入，如果没登录跳转到登录页）
收藏商品

点击立即购买加入购物车表
1.设计购物车表 id  userid  goods number
2.购物车接口
接口地址：http://localhost:8000/users/carts/
请求方式:post
参数:{"token":'234','goodsid':1,'count':1}
响应：{"code":401,"message":“无杼操作”} （中间件、自宝义权限）
     {"code":200,'message':"添加成功"}

~~~

<img src="images/5.png">

~~~
注册功能-》生成token->vue  localStorage中保存用户信息
创建用户表：
实现注册登录功能，注册获取用户名、密码（加密）写入数据库，成功后用uuid生成一个token,token为key,userid为value存入缓存
~~~

<img src="images/6.png">

~~~
购物车表设计
userid  goodsid  count

展示我的购物车
请求地址：http://localhost:8000/users/carts/
方式:get
传递参数：{"userid":1}
响应：{“code”:200,"total":2,'glist':[],'tmoney':100}

选择商品业务
1.完成展示
遍历购物车列表，把选中的id放到一个列表中返回，返回全选状态默认为true,只要有一个没选中，变为false
~~~

<img src="images/7.png">

<img src="images/8.png">

~~~
订单表
订单号   总金额  生成日期  支付方式  支付状态  流水号  优惠金额   实际支付金额

订单详情表
订单号  商品id  商品名称  商品图片  价格  数量 

支付宝沙箱
~~~

在详情页中显示此商品的评价

我的订单-》评价

<img src="images/9.png">

<img src="images/10.png">

我的-收获地址

<img src="images/11.png">