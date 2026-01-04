评价功能

~~~
1.把评价按钮移到每一条商品后面
2.在订单详情表中加一个字段，是否已经评，默认否
3.点击评价进入评价页面，商品Id
4.在评价页输入信息，选择星级，点击提交，写入评价表
5.商品详情页，根据商品id读取商品评价显示


3年
vue
docker
dockerfile
dockercomponse

django 
flask

运维平台
权限管理

~~~

![image-20231208084419493](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20231208084419493.png)



![image-20231208084450527](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20231208084450527.png)

退款流程

~~~
1.业务
根据商品退，选择哪个商品退哪个
2.表设计
订单表

订单详情表
id  orderno   status(退款状态)
                1
退款表
id order_no  userid   money   status
1     001      1         50      1
2     001      1         30      1

退款详情表
退款个id   order_details.id
  1           1
  1           2
  

1.点击退款-》进行退款页面
2.查询订单详情表显示此订单下没有退款进行显示
3.选择要退款的商品，点击提交
4.获取退款商品列表，从订单详情表中查询数据和单价，总退款金额
5.更新详情表中的状态为退款中，写入退款表，写入退款详情表
6.调用支付宝的转账接口转账
7.回调结果判断是购买还是退款，取订单号的第一位判断如果为2退款
8.更新退款表为成功，根据退款详情表查询商品，更新订单详情表中的退款状态


3.代码实现



~~~

