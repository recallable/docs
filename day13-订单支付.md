## 1.在支付宝沙箱中配制

### 1.在tools下新建pay.py

~~~python
from datetime import datetime
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_v1_5
from Crypto.Hash import SHA256
from urllib.parse import quote_plus
from urllib.parse import urlparse, parse_qs
from base64 import decodebytes, encodebytes
import json

class AliPay(object):
    """
    支付宝支付接口(PC端支付接口)
    """

    def __init__(self, appid, app_notify_url, app_private_key_path,
                 alipay_public_key_path, return_url, debug=False):
        self.appid = appid
        self.app_notify_url = app_notify_url
        self.app_private_key_path = app_private_key_path
        self.app_private_key = None
        self.return_url = return_url
        with open(self.app_private_key_path) as fp:
            self.app_private_key = RSA.importKey(fp.read())
        self.alipay_public_key_path = alipay_public_key_path
        with open(self.alipay_public_key_path) as fp:
            self.alipay_public_key = RSA.importKey(fp.read())

        if debug is True:
            self.__gateway = "https://openapi.alipaydev.com/gateway.do"
        else:
            self.__gateway = "https://openapi.alipay.com/gateway.do"

    def direct_pay(self, subject, out_trade_no, total_amount, return_url=None, **kwargs):
        biz_content = {
            "subject": subject,
            "out_trade_no": out_trade_no,
            "total_amount": total_amount,
            "product_code": "FAST_INSTANT_TRADE_PAY",
            # "qr_pay_mode":4
        }

        biz_content.update(kwargs)
        data = self.build_body("alipay.trade.page.pay", biz_content, self.return_url)
        return self.sign_data(data)
    
     #查询接口
    def query_pay(self, out_trade_no,return_url=None, **kwargs):
        biz_content = {
            "out_trade_no": out_trade_no,
           
            # "product_code": "FAST_INSTANT_TRADE_PAY",
            # "qr_pay_mode":4
        }

        biz_content.update(kwargs)
        data = self.build_body("alipay.trade.query", biz_content, self.return_url)
        return self.sign_data(data)

    def build_body(self, method, biz_content, return_url=None):
        data = {
            "app_id": self.appid,
            "method": method,
            "charset": "utf-8",
            "sign_type": "RSA2",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "version": "1.0",
            "biz_content": biz_content
        }

        if return_url is not None:
            data["notify_url"] = self.app_notify_url
            data["return_url"] = self.return_url

        return data

    def sign_data(self, data):
        data.pop("sign", None)
        # 排序后的字符串
        unsigned_items = self.ordered_data(data)
        unsigned_string = "&".join("{0}={1}".format(k, v) for k, v in unsigned_items)
        sign = self.sign(unsigned_string.encode("utf-8"))
        # ordered_items = self.ordered_data(data)
        quoted_string = "&".join("{0}={1}".format(k, quote_plus(v)) for k, v in unsigned_items)

        # 获得最终的订单信息字符串
        signed_string = quoted_string + "&sign=" + quote_plus(sign)
        return signed_string

    def ordered_data(self, data):
        complex_keys = []
        for key, value in data.items():
            if isinstance(value, dict):
                complex_keys.append(key)

        # 将字典类型的数据dump出来
        for key in complex_keys:
            data[key] = json.dumps(data[key], separators=(',', ':'))

        return sorted([(k, v) for k, v in data.items()])

    def sign(self, unsigned_string):
        # 开始计算签名
        key = self.app_private_key
        signer = PKCS1_v1_5.new(key)
        signature = signer.sign(SHA256.new(unsigned_string))
        # base64 编码，转换为unicode表示并移除回车
        sign = encodebytes(signature).decode("utf8").replace("\n", "")
        return sign

    def _verify(self, raw_content, signature):
        # 开始计算签名
        key = self.alipay_public_key
        signer = PKCS1_v1_5.new(key)
        digest = SHA256.new()
        digest.update(raw_content.encode("utf8"))
        if signer.verify(digest, decodebytes(signature.encode("utf8"))):
            return True
        return False

    def verify(self, data, signature):
        if "sign_type" in data:
            sign_type = data.pop("sign_type")
        # 排序后的字符串
        unsigned_items = self.ordered_data(data)
        
        message = "&".join(u"{}={}".format(k, v) for k, v in unsigned_items)
        return self._verify(message, signature)


~~~

## 2.在项目根目录下创建一个keys文件夹，public,private

public.txt

~~~
-----BEGIN PUBLIC KEY-----

-----END PUBLIC KEY-----
~~~

private.txt

~~~
-----BEGIN RSA PRIVATE KEY-----

-----END RSA PRIVATE KEY-----
~~~



## 3.在tools文件夹下comm.py中添加

~~~python
#支付宝支付配制
#导入支付基类
from .pay import AliPay

#初始化阿里支付对象
def get_ali_object():
    # 沙箱环境地址：https://openhome.alipay.com/platform/appDaily.htm?tab=info
    app_id = "2016093000632803"  #  APPID （沙箱应用）

    # 支付完成后，支付偷偷向这里地址发送一个post请求，识别公网IP,如果是 192.168.20.13局域网IP ,支付宝找不到，def page2() 接收不到这个请求
    notify_url = "http://localhost:8000/user/callback"

    # 支付完成后，跳转的地址。
    return_url = "http://localhost:8000/user/callback"

    merchant_private_key_path = "/Users/hanxiaobai/Downloads/python/pro9/syl/sylpro/keys/private.txt" # 应用私钥
    alipay_public_key_path = "/Users/hanxiaobai/Downloads/python/pro9/syl/sylpro/keys/public.txt"  # 支付宝公钥

    alipay = AliPay(
        appid=app_id,
        app_notify_url=notify_url,
        return_url=return_url,
        app_private_key_path=merchant_private_key_path,
        alipay_public_key_path=alipay_public_key_path,  # 支付宝的公钥，验证支付宝回传消息使用，不是你自己的公钥
        debug=True,  # 默认False,
    )
    return alipay
~~~

## 4.支付代码在添加完订单点击支付时调用

~~~python
 pay = get_ali_object()
         # 生成支付的url
    query_params = pay.direct_pay(
        subject="test",  # 商品简单描述
        out_trade_no=str(orderno),  # 用户购买的商品订单号（每次不一样） 20180301073422891
        total_amount=float(1.00),  # 交易金额(单位: 元 保留俩位小数)
    )
    pay_url = "https://openapi.alipaydev.com/gateway.do?{0}".format(query_params)  # 支付宝网关地址（沙箱应用）
    return jsonify({"code":200,'url':pay_url})
~~~

## 5.回调后的处理

~~~python
import datetime
@user_blue.route("/callback")
def callback():
    #接收参数，
    data = request.args
    datames = {k:v for k,v in data.items()}
    #删除字典中key为sign的记录
    sign = datames.pop('sign')
    #鉴权 订单号 流水号
    pay = get_ali_object()
    flag = pay.verify(datames,sign)

    if flag == True:
        #支付宝流水号
        transaction_no = datames['trade_no']
        #订单号
        order_no = datames['out_trade_no']
        #split订单号:
        orderlist = order_no.split(":")
        order_no = orderlist[0]
        type = int(orderlist[1])
        #事务处理
        try:
            if type == 1:
                #订单号更新订单表
            
                record = VipRecord.query.filter(VipRecord.order_no==order_no).first()
                # sql ="select * from vip_record where order_no = '%s'"%(order_no)
                # print(sql)
                # res = db.session.execute(sql)
                # record = res.fetchone()
            
                record.status=2
                record.transaction_no=transaction_no
                db.session.add(record)
                #更新用户表
                User.query.filter(User.id==record.userid).update({"level":2})
                #更新vip表
                vip = Vip.query.filter(Vip.userid==record.userid,Vip.status==1).first()
                if vip is not None:
                    #结束时间+购买年限 
                    etime = vip.e_time.split("-")
                    tyear = int(etime[0])+int(record.year)
                    yearstr="-"
                    etime[0] = str(tyear)
                    retime = yearstr.join(etime)
                    vip.e_time = retime
                    db.session.add(vip)
                else:
                    nowyear = datetime.date.strftime(datetime.datetime.now(),"%Y-%m-%d %H:%m:%s")
                    etime = nowyear.split("-")
                    tyear =  int(etime[0])+int(record.year)
                    etime[0] = str(tyear)
                    yearstr="-"
                    retime = yearstr.join(etime)

                    # print("***",retime)
                    # year = 365*int(record.year)
                    # retime  = datetime.datetime.now()+datetime.timedelta(days=year)
                    vip = Vip(userid=record.userid,s_time=datetime.datetime.now(),e_time=retime)
                    db.session.add(vip)
                db.session.commit()
            elif type == 2:
                pass
                #课程订单更新状态，支付宝的流水号
                # orders = Orders.query.filter(Orders.order_no==order_no).first()
                # orders.status=2
                # orders.trans_no = transaction_no
                # db.session.add(orders)
                # for i in orders.details:
                #     tcouse = Tcourse.query.filter(Tcourse.id==i.courseid).first()
                #     tcouse.store = tcouse.store - i.number
                #     db.session.add(tcouse)
                # db.session.commit()
                #更新订单表状态，根据订单详情表查询商品，去商品表中减少商品表中库存
        except:
            db.session.rollback()
    else:
        print("鉴权失败")
    return 'ok'
~~~

