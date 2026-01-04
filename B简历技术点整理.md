### 自我介绍

~~~
您好，我叫xx,有三年的工作经验。熟练使用python中的django、flask框架开发。有前后端的项目经验，具备独立开发的能力。对于基于vue3的element ui 和vant ui都非常熟悉。数据库方面像mysql\redis都有开发经验。今年也做了大模型的项目,主要用的langchain框架结合faiss向量数据库。熟练使用docker容器式部署，有搭建过mysql主重、es等。近期主要做的是慧诊医疗平台，用户端是一个专为患者设计的综合性医疗服务平台，平台集成了多项关键功能，包括在线问诊、在线配药、电子处方、预约挂号以及下单配送等服务。此外，平台还内嵌了智能问诊助手，基于 Langchain 框架中的文档加载器和分割器，并结合 RAG 技术构建本地医疗知识库，为用户提供初步的医疗问诊建议。做本地知识库，第一步就是本地知识库的构建。资料库我们平台上有医生以前写pdf\word，用爬虫去医院官网，国家卫生医疗数据，用document_loaders对markdown、json、pdf等文档的加载，文档有的300mb（6万条）有的500mb(10万条)，模型用的是qwen-7B，模型文件15G，GPU需要30G。服务器其他资源：64G内存，2T硬盘，i7-8核CPU。文档内容主要是表格和文字 ，pdf表格、正则敏感词、乱码过滤，读取的内容是文字和表格，对表格处理采用的是pdfplumber和pandas
遍历文档 pdf.pages[0]获取到页，用.extract_tables() 提取表格，用pd.DataFrame进行转换，
第二步用CharacterTextSplitter进行文本分隔，chunk_size长文本设置1000，短文件设置300到500.chunk_overlap参数主要是处理上下文的，可以设置20左右。使用DashScopeEmbeddings对文本进行向量化处理，调用 FAISS.from_documents存入向量数据库，用db.save_local("llm.faiss")存储文件。查询时导入文件。我们系统定义能处理疾病的种类有心脏病、脑梗、风湿病等10多种。每一种有一些核心关键词描述，放到examples中，当用户输入后，首先是通过相似度算法查询大概是哪类病，然后遍历病的种类，在向量数据库中使用FAISS.load_local加载文件，db.similarity_search(ask, k=3)进行查询，k可以指定召回条数，获取到具体的治疗方案和用药，调用大模型处理返回结果。
~~~



## 管理端技术栈

### 1.rbac+jwt实现权限认证

~~~
rbac基于角色的权限管理，有四张表，用户表，角色表，资源表，角色资源表。当用户登录成功后根据用户id获取到角色获取到资源列表，将资源列表序列化存入redis，当用户操作时在中间件中判断request.path是否在已经授权的列表中，如果存在继续操作，如果不存在返回无权操作。后期用位运算进行了优化，使用位运算提升了性能，不用进行多表联查。在资源表中加一个权限字段，用二进制表示，用十进制存储，比如第一个就是1，第一个就是10，第三个100转成十进度4.用位|添加权限，用位&来判断权限，^删除权限。具体实现在资源表中添加权限位，在角色表中添加把有资源|出来的结果。当用户登录成功后获取所有资源与角色表中的权限字段做&操作，大于0代码有权限，加入到权限列表中。返回给客户端，vue存入localStorage中，在left子组件中获取权限列表用JSON.parse转成json进行展示。

接口认证方式的发展从session到auth2.0到Jwt。session的认证方式是客户端向服务端发送一个请求。在服务端生成一个jsession_id同时对应生成一个文件存储在服务器端。把jsession_id返回给客户端，存在cookie中下次请求携带cookie,服务端通过jsession_id去服务器查找文件，如果找到从文件中读出用户信息，代码已经登录过。找不到返回没有权限操作。token认证方式客户端向服务端发送一个请求。在服务端生成一个token，将token存储在数据库或者redis中反回给客户端，客户端存储，下次请求携带token，服务端去数据库中查询，如果存在继续操作，如果失败返回没有权限操作。jwt相对于以往的优势在于客户端自认证，节约了服务端资源。jwt由三部分构成，头部，载和，签名。生成 base64(头部).base64(载和).hash256(base64(头部).base64(载和),'盐')。客户端向服务端发送一个请求。在服务端生成一个jwt token返回给客户端，客户端将token存储在localStorage中，每次请求携带token，vue中添加拦截器，统一在头部加上token。服务端接收到token解析，用.进行分隔，对前两部分进行hash256加盐生成签名和携带的签名对比，如果相同进行下一次操作，有问题返回没有权限操作。服务端验证我们采用装饰器和中间件的方式进行验证。接口量少的时候可以采用装饰器。我们的项目是用django开发的，我是用django自宝义中间件实现的。需要继承middwaremixin类重写process_request方式。jwt token因为服务端不存储，所以会产出用户退出了，token被别人拦截到还能继续操作的问题。对于这个问题我采用的是redis的字符串实现的，把token做过key,存入redis.在中间件中验证token是否在黑单中，如果在说明已经退出，提醒用户已经退出不能操作。
token过滤只是证明是否登录，基于基本的登录要验证是否有权限操作。
~~~

### 17.后台功能模块中视频搜索索引优化

~~~
视频模块经常会通过标题进行查询，所以对标题做了索引优化。索引可以提升查询的效率，百万级数据最多只需要三次io。。内部通过二分法查询提升了一半的性能。索引分为主键索引、普通索引、唯一索引和全文索引，innodb不支持全文索引。主键索引之所以能够提供更快的查询速度，这是因为它是唯一的。主键索引中的每个值对应于表中的一个行，而普通索引中的值可以与多个行对应。在进行查询时，MySQL可以通过主键索引更快地找到唯一的行。另一方面，如果使用普通索引进行查询，则需要扫描索引中的所有值，并找到匹配的行。这个过程需要更多的时间和资源。唯一性索引列允许空值，主键不允许。索引的底层采用的b+tree实现的，Btree是节点和数据都保存在每个节点中，对于范围查询需要从头开始查找。相对于bTree来说，B+Tree的优势是节点上不储存value，只储存key，而叶子节点上储存了所有key-value集合，并且节点之间都是有序的。这样的好处是每一次磁盘IO能够读取的节点更多，也就是树的度可以设置的更大一些，因为每次磁盘IO读取的磁盘页数是一定的。例如，每次磁盘IO能够读取1页=4kb，那么省去value的情况下同样一页数据能够读取更多的key，这样就大大减少了磁盘的IO次数。需要注意联合索引最左原则
~~~

### 18.numpy+pandas+echarts实现统计模块，统计每月营业额度

~~~
在医疗平台后台管理模块中有一个统计模块，主要是统计月度营业额功能。当用户生成资讯订单缴费成功后把用户信息、订单金额、日期写入excel表中。统计模块中首先用pandas.read_excel加载excel文件，用fillna()替换缺失值为0,用groupby对日期进行分组，价格进行聚合。返回两个列表一个是日期，一个是每月总价格，用echarts的柱状图进行展示。
~~~

## 业务端技术栈

### 2.工厂模式对多种三方登录方式进行了封装

~~~
最开始的平台都只有短信验证码和用户名等登录方式。后来为了快捷登录方便用户操作引入了三方登录的模式，目前常用的三方登录有很多种，比如qq，微信，钉钉,微博等。每一种登录的方式流程都很相似，以微博为例，首先在微博平台创建一个应用，配制回调地址。写一个获取url的接口和一个回调的接口。当用户点击图标，获取url跳转到三方平台。同意授权后要根据我们配制的回调地址进行callback。在回调地址中获取到code向access_token接口发起请求，获取到token和uid，查询三方登录表，如果存在就获取到用户信息生成token跳转。如果不存在跳转到绑定页面，绑定手机号，生成用户，写入三方登录表返回。我去之前公司有qq，微信，钉钉。我加入之后让我加微博。我看一下之前的代码，每一种登录方式都是一个单独的类，里面封装的方法都不一样。这就导致调用的时候去看每一个类的封装。我用工厂模式对他进行了重构。工厂模式是一种大型的设计模式，以工厂批量生成的方式实现，调用者不用实现细节，可以直接使用。降低了系统的耦合度，提高了开发效率.实现流程写一个类继承python中abc指定为抽象类，在抽象类中定义了两个抽象方法。抽象类的特性是只能被继承不能被实例化。继承后必须重写父类中的抽象方法。钉钉、QQ这些类继承父类重写类中的抽象方法。建立工厂类，在工厂类中添加一个创建不同实际的方法。根据参数来确定实例化哪个类。达到了调用者只需要传递qq,weibo,参数就可以了，不用关心内部实现细节。

当然除了工厂模式常用的设计模式还有单例模式，单例模式（Singleton Pattern）是一种创建型设计模式，它确保一个类只有一个实例，并提供一个全局访问点来访问这个唯一实例。在Python中，可以通过多种方式实现单例模式。常用的场景就是对项目中工具类的封装，比如redis、jwt等。实现的方式一共有四种， 
1.使用模块导入
在Python中，模块天然就是单例的。当你导入一个模块时，Python只会执行该模块一次，因此模块中定义的所有变量和函数都会作为模块的属性被缓存起来
2.使用装饰器
装饰器在原有功能不变的基础上加上新的功能。底层采用闭包理念实现。内外函数嵌套，外层函数返回内层函数，内层函数引用外部函数的变量。装饰器分为有参装饰器和无参装饰器。当func有多个装饰器时，装饰器会按照从下到上的顺序对func进行装饰，也就是最靠近函数的装饰器最先应用装饰，执行的时候从上往下执行。两个以上func被两个及以上装饰器装饰的时候会报错。导入functools包用wraps方法装饰一下。应用场景权限验证，接口执行时间统计，接口过滤
3.线程安全的单例模式使用threading.lock实现
4.使用`__new__`方法，重写类的`__new__`方法，该方法负责创建实例。
5.元类是用于创建类的类。通过元类，我们可以在类被创建时控制其行为，从而确保单例。

~~~

### 3.调用百度人工智能接口实现身份认证功能队列解决qps限制问题，websocket实现动态显示

~~~

在短视频平台中，短视频平台支持在线充值，发布信息等功能。为了都有效用户进行合法操作，所有我们要求实名认证。在实名认证这个模块我们的采用的百度身份认证功能。百度的api的接口在使用的时候需要先创建应用，写一个接口获取token授权，调用身份识别接口。这个接口传入参数的方式有两种，一种是文件流，另外一种是图片地址，我们采用的云服务存储图片的方式。先将图片上传到云服务器，获取到图片url调用百度api接口获取到身份信息写入实名认证表。在调用的过程中百度有qps限制的问题，个人2qps，企业是10qps，我们系统是30-50qps。用队列+websocket解决了qps限制的问题。队列是用redis的list来实现的，队列具体先进先出的特性。list正在提供了lpush,rpop这样的方法，实现流程上传图片成功后将图片url存入redis list中。写一个定时任务每隔1秒执行一次，在任务中每秒读取10个记录，向百度的api接口发起请求。将结果用redis的字符串存储。前端写一个setInteval每隔一秒执行一次向接口发起请求获取结果，如果取到直接显示在页面上，clearInteval。如果没取到一直轮询。setInteval轮询效率很低，因为客户端无法知道服务端，只能不停的发请求。websocket进行优化，websocket是一个全双工通讯协议,ws或者wss协议，底层也是基于tcp/ip封装的。http单工协议，一次请求就结束。websocket相当于建立一个通道，持久性连接。有四个常用方法onpen建立连接、send发送消息、onmessage接收消息,onclose关闭。具体实现onopen建立链接，服务端用django4.0.5实现的，用的channels模块，客户端建立连接，服务端创建以图片的地址创建一个组，celery定时任务中调用百度api返回后调用调用connection.send向客户端发送数据，客户端显示。
~~~

### websocket聊天室

~~~
WebSocket是一种在单个TCP连接上进行全双工通信的协议，WebSocket实现了浏览器与服务器之间的双向通信，服务器可以主动推送数据到客户端，而无需客户端发起请求。这种全双工通信方式使得数据交换更加实时和高效。一旦WebSocket握手成功，连接将保持打开状态，直到显式关闭。这减少了频繁建立和销毁连接带来的开销，尤其适合需要持续通信的场景。与HTTP一样，WebSocket允许跨域通信，只需服务器端设置相应的CORS（Cross-Origin Resource Sharing）头。- WebSocket是双向通信协议，而HTTP是单向的。
- WebSocket需要浏览器和服务器握手进行建立连接，而HTTP是浏览器发起向服务器的连接，服务器预先并不知道这个连接。

- WebSocket在建立握手时，数据是通过HTTP传输的。一旦WebSocket连接建立后，后续数据都以帧序列的形式传输。
- WebSocket在海量并发及客户端与服务器交互负载流量大的情况下，能极大地节省网络带宽资源的消耗，且实时性优势明显。WebSocket的握手过程是通过HTTP升级机制（Upgrade header）完成的。客户端会发送一个HTTP请求，请求头中包含Upgrade和Connection字段，告诉服务器它希望升级到WebSocket连接。服务器如果支持WebSocket，将回应一个Switching Protocols（101）状态码，表示同意升级到WebSocket协议。握手成功后，客户端和服务器就可以开始通过已升级的TCP连接直接交换数据帧。

onopen建立连接
onmessage 接收消息
onsend发送消息
onclose关闭 

流程：


遇到的问题及解决方案
原因：服务器拒绝了客户端发起的WebSocket连接请求。可能是服务器端的配置问题（如连接上限、安全策略等），或者客户端提供的认证信息不正确。
解决方法：检查服务器配置，确保WebSocket服务正常运行且没有达到连接上限。同时，验证客户端的认证信息是否正确。

消息格式错误：
原因：发送或接收的数据格式不符合WebSocket协议的规范。
解决方法：确保发送的数据是有效的字符串或二进制数据，并且数据的编码格式正确。在PHP中，可以使用json_encode()和json_decode()函数来进行消息的编码和解码。

消息丢失：
原因：WebSocket是基于TCP协议的，因此在消息传递过程中可能会出现丢包的情况。
解决方法：在发送消息时添加消息序号，并在接收方进行消息重组。同时，可以实施心跳机制来检测连接状态，防止连接断开导致的消息丢失。

支持的连接数超出解决方案
200-300左右

rag优化


~~~

### 4.支付宝实现充值模块，celery+redis延时队列解决半小时末支付问题

~~~
在短视频平台中，我主要负责的是充值模块。我们平台上有购物以及给主播送礼物等功能都需要花钱，所以在个人中心中用户可以充值，充值成功后购买商品或者送礼物。支付方式上选择的是支付宝支付，支付宝支付的流程。用户提交一个充值订单，写入充值记录表获取支付宝的链接跳转到支付宝平台，进行支付，支付成功后根据支付宝后台的配制callback到项目中的回调接口，在回调接口中第一步验签，第二步更新充值订单表以及用户表，因为对两张表同时处理采用了事物，事务的特性原子性、一致性、隔离性和持久性。在django中导入transaction模块实现，savepoit保存结点，成功后提交，失败回滚。支付宝最重要的是安全，采用非对称加密方式，用私钥进行加密，用公钥解密。有些情况下用户没支付占用库存，我们采用了延时队列去解决，（redis zset）实现的流程，在生成订单的时候将订单号和当前时间加入zset中,在回调接口从队列中删除成功的订单号。此时队列中的是没支付的，celery启一个定时任务每隔5分钟执行一次，取出前5分钟的数据，更新订单为失败状态。
~~~

### 5.海量数据分页优化

~~~
在开发中我遇到过这样的问题，当数据量非常大的时候，获取后面的数据会越来越慢。我是采用redis缓存+setnx分步式锁+where条件优化的。具体的思路是当用户获取页数的时候先查询缓存，看缓存是否存在，存在直接返回，不存在再查询数据库。那如果并发访问的时候又会出现同时大量请求落到数据库上，这时候可以用setnx分步式锁解决，加锁成功代码没人操作过，加锁失败代码正在操作等待，加过期时间避免死锁的问题。还有查询的时候慢是因为我们只使用了limit没有用where,需要在条件语句中加where和orderby可以用id进行降序显示最新的数据，获取的时候查询前一页缓存中的最小值加到where条件中，这样就过滤了很多无效数据，提升了性能。利用索引优化的特性，mysql索引底层基于b+tree实现的，三层可以支持百万级数据的查询，内部采用二分法查询的方式提升了查询的速度。
~~~

### 6.水平分表实现发布模块，雪花算法解决唯一的问题

~~~
近期我的是一个短视频社区，我主要负责的是发布模块，输入标题选择分类发布视频。目前总会员数10万，活跃用户5万左右，每天新增3万条。mysql超过1000万性能会急速下降，业界标准500-600万分一张表。所以我们分了3张表。采用的水平分表，水平分表有唯一id的问题，采用的雪花算法。uuid的优点是在内存中生成速度快，缺点是无序唯一串。字段串长查询效率低，只是一个唯一的串，没有实际意义。mysql自增ID单独维护一张表，并且表的存储有限制，当数据量到达一定程度给id再分表，增加项目的复杂度。redis内存型数据库，原子性保证唯一，持久化机试弱，可能导致数据丢失。雪花算法是由64位构成的，每一位是符号位，41位时间搓精确到毫秒级，还有5位机器码5位服务码，12位随机码构成。每秒生成百万个不重复的id.单体应用下唯一。分布式环境下有可能导致时钟回拨的问题。解决方案把最新生成的存入到redis中，下一次生成对比，如果小于等于上一次生成的说明发生了时钟回拨，需要重新生成。如果大于，进行业务操作。把当前生成的覆盖redis.在视频上传中，我采用的是分治算法对文件进行分片上传，分治算法有两部分，一个是分一个是治，将一个复杂的操作单元分成无数个小的相同的操作单元，完成后进行合并。前端上传前获取文件大小除以每片大小获取到总片数，上传的过程传递单片文件流，文件名，文件总片数和当前片数，文件总大小。接口获取到数据用文件名+_加当前索引生成多个临时文件，判断当当前索引和总片数相同时进行文件合并，合并成功后删除子文件。对于文件上传成功合并失败我们采用的celery+redis zset队列来解决的。思路在第一次上传将文件名和大小存入队列中，合并成功后删除队列中文件名。此时队列中的可能出现问题的，celery起一个定时任务，每隔一小时执行一次。获取队列中的所有文件名，通过文件名查询总片数（score），通过文件名查询服务器上文件总算数，如果相同合并，如果不相同直接删除。
~~~



### 8.审核模块实现

~~~
在短视频平台中，我们有一个发布模块，每天新增5万条，为了安全所有视频都需要审核后才能展示。由于量大单审核模式显然不能满足我们的需求，我们采用的了多审核模式。避免多个审核员同时审核一个视频，降低审核效率。所以采用分配的原则，具体的实现，发布视频的时候将视频唯一id放入redis list中，写一个定时任务Cron模式指定一个时间运行，在定时任务中while True sleep，获取角色为审核员的所有用户，遍历用户列表，用redis 中的 rpop获取需要审核的唯一code,更新发布表中的审核人id.审核员用自己的账号登录到管理后台，点击待我审核，显示所有的审核列表，因为多张表所以需要用union all进行结果的合并。
~~~

### 9.接口幂等性操作

~~~
预防多次提交产生不同的结果，保证多次操作同一个接口产生的效果是一样的，生成订单时由于网络等问题导致用户多次点击，数据库中就会生成多个订单。实现流程是在订单页面mouted中调用接口，接口里生成一个唯一的串，存入redis，返回给客户端。调用生成订单接口时携带唯一的串，在接口中查询redis中是否有唯一的串，如果存在生成订单的操作，并删除redis中的key。如果没有提示已生成过不能再生成。
~~~

### 10.es搜索功能实现

~~~
在营派app主页中，用户进入主页可以看见主页展示的营地信息，活动信息等，在主页上方有个全局搜索框，活动的数据有700多万条，为了让搜索速度快，提升性能，在这个模块我使用了es进行优化。
es是一个专门做搜索，是一个搜索引擎框架，百万级以上的数据特别快，因为他底层基于倒排索引的理念，mysql的查询方式是先定位表，定位到行，查询哪一列逐个对比。倒排索引是把文章用jieba或ik分词先进行分词，底层维护的是一个map，用分词做为key,value记录文章的哪一行的哪个位置以及出现的次数。我在使用的采用的docker容器式部署，dockersearch查询所有镜像，选择星级高的，docker pull下载 docker run指定端口号(9200,9300)运行，云服务器需要在防火墙安全策略中配置。es使用的过程中需要和mysql数据同步。第一次采用全量式同步，后面采用增量式同步。如果实时数据就是写入mysql的同时写入redis中一份，如果不是时时的就写一个定时任务用cerlery每隔一分钟执行一次，把新数据写入es。也可以监听binlog日志的变化进行更新。es支持丰富的查询类型，比如match_all,match条件查询，gt区别查询，must代表并且，should或者还要以通过From,size进行分页，通过source来指定返回的字段等。当需要查询大量数据时，

可以使用Elasticsearch的Scroll API。Scroll API允许我们逐步遍历查询结果，而不是一次性加载所有数据到内存中。这种方法特别适用于需要导出大量数据或进行深度分页的场景。操作步骤：
首次发起Scroll查询，指定一个scroll超时时间（如1分钟）。
Elasticsearch会返回一个scroll ID和一个结果集。
使用这个scroll ID可以继续获取下一批结果，直到遍历完所有数据。
当数据遍历完成后，应该显式地清除scroll上下文，以释放服务器资源。Elasticsearch（ES）集群中的“脑裂”问题是一个严重的分布式系统问题，它发生在集群中的节点因为某种原因无法就主节点的状态达成一致，导致集群分裂成多个独立的小集群，每个小集群都有自己的主节点和数据副本。这种情况会导致数据不一致和查询结果混乱。解决方案是将主节点和数据节点的角色分离，确保主节点只负责集群的调度和管理，不承担数据存储和查询任务。这样可以减轻主节点的负载，降低其因负载过高而停止响应的风险。定期检查节点的健康状况，包括CPU使用率、内存使用率、磁盘使用率等。对负载过高的节点进行扩容或优化

~~~

### es常用的索引类型

~~~
1. 字符串类型
text
特点：用于存储长文本，在存储时会对文本进行分词处理，适用于全文搜索场景。
应用场景：文章内容、产品描述、日志信息等。例如，新闻文章的正文部分就可以使用 text 类型进行存储，这样可以对文章中的关键词进行搜索。
keyword
特点：用于存储精确匹配的字符串，不会进行分词处理，通常用于过滤、排序和聚合操作。
应用场景：标签、类别、ID 等。比如，商品的分类标签（如 “电子产品”“服装”）使用 keyword 类型，方便进行分类筛选。
2. 数值类型
integer
特点：用于存储 32 位有符号整数，范围从 -2147483648 到 2147483647。
应用场景：年龄、数量、评分等整数数据。例如，商品的库存数量就可以使用 integer 类型。
long
特点：用于存储 64 位有符号整数，范围更大。
应用场景：时间戳、大整数 ID 等。如以毫秒为单位的时间戳就可以用 long 类型存储。
float
特点：用于存储单精度浮点数，适合对精度要求不是特别高的小数数据。
应用场景：价格、百分比等。比如，商品的折扣率可以用 float 类型表示。
double
特点：用于存储双精度浮点数，精度更高。
应用场景：科学计算、金融数据等对精度要求较高的小数数据。
3. 日期类型
date
特点：用于存储日期和时间信息，支持多种日期格式，如 "yyyy-MM-dd"、"yyyy-MM-dd'T'HH:mm:ss.SSSZ" 等。
应用场景：发布时间、创建时间、过期时间等。例如，文章的发布日期就可以用 date 类型存储，方便按照时间进行排序和筛选。
4. 布尔类型
boolean
特点：用于存储布尔值，即 true 或 false。
应用场景：表示某种状态，如是否激活、是否删除等。比如，用户账号是否激活可以用 boolean 类型来表示。
5. 二进制类型
binary
特点：用于存储二进制数据，数据会以 Base64 编码的形式存储。
应用场景：图片、文件等二进制内容。不过在实际应用中，通常会将二进制文件存储在外部存储系统（如对象存储），ES 中只存储文件的元数据和链接。
1. 对象类型
object
特点：用于存储 JSON 对象，适合存储具有嵌套结构的数据。
应用场景：用户信息（包含姓名、地址、联系方式等子字段）、商品详情（包含价格、规格、颜色等子字段）。
2. 数组类型
array
特点：ES 没有专门的数组类型，但任何字段都可以包含零个或多个值，这些值的数据类型必须相同。
应用场景：标签列表、兴趣爱好列表等
~~~

### es集群问题，什么是 Elasticsearch 中的分片和副本？它们的作用是什么？

~~~
1TB左右，搭建两台es集群。
假设一篇新闻文章包含标题、正文等内容，平均每条新闻数据大小约为 2KB。则 1TB 能存储的新闻文章数量大约为5.4 亿条
- **分片**：分片是索引的物理组成部分，一个索引可以被分成多个分片，分布在不同的节点上。分片的作用是实现数据的分布式存储和并行处理，提高数据的读写性能和可扩展性。
- **副本**：副本是分片的复制，每个分片可以有多个副本。副本的作用是提高数据的可用性和容错性，当某个节点出现故障时，副本可以替代主分片继续提供服务。
~~~

### 如何确定 Elasticsearch 集群中分片和副本的数量？

~~~
- **分片数量**：分片数量的确定需要考虑数据量、节点数量和查询性能等因素。一般来说，每个分片的大小建议控制在 10GB - 50GB 之间。可以根据数据量估算所需的分片数量，例如，如果预计数据量为 1TB，每个分片大小为 20GB，则需要 50 个分片。同时，要确保每个节点上的分片数量相对均衡，避免出现热点问题。
- **副本数量**：副本数量的确定需要考虑数据的可用性和容错性要求。增加副本数量可以提高数据的可用性，但会占用更多的磁盘空间和网络带宽。一般来说，建议设置 1 - 2 个副本。对于关键业务系统，可以适当增加副本数量。
~~~

### 如何处理 Elasticsearch 集群中的数据丢失问题？

~~~
检查副本：如果有副本存在，可以通过将副本提升为主分片来恢复数据。Elasticsearch 会自动处理副本的提升和重新分配。
从备份恢复：如果有数据备份，可以使用备份文件进行数据恢复。可以使用 Elasticsearch 的快照和恢复功能，将快照恢复到集群中。
检查日志和监控数据：查看 Elasticsearch 的日志文件和监控数据，找出数据丢失的原因，如节点故障、磁盘损坏等，并进行相应的处理，避免类似问题再次发生。
~~~

### 11.mongo实现评论功能

~~~
MongoDB 是一个基于分布式文件存储的数据库。由 C++ 语言编写。旨在为 WEB 应用提供可扩展的高性能数据存储解决方案。MongoDB 是一个介于关系数据库和非关系数据库之间的产品，是非关系数据库当中功能最丰富，最像关系数据库的。一般用于存储量大和项目偶合度低的业务数据，比如评论模块，无限级评价盖楼式。或者爬虫爬回来的一些数据都适合使用mongo.可以用源码安装也可以使用docker容器式部署。项目中通过对pymongo模块的封装实现对数据库操作，常用的方法有insert\update\delete\find等，也支持条件查询，比如in and or这些。用aggrate管道做分组操作。
~~~

### 12.requests实现数据的爬取,xpath解决数据，mongo存储

~~~
requests是python基于urllib，采用apache2开源协议的http库，主要用于获取内容。比如爬虫和调用三方接口。支持多种请求方式比如get,post,head,put,delete,patch，get一般用于获取数据通过Url传递参数，长度有限制并且不安全。Post一般用于提交数据，把参数封装在form表单中提高了安全性，并且没有长度的限制。request常用的参数有url指定地址，Params指定参数。cookies携带登录状态，headers携带头部信息，比如爬取很多网站时都需要User-Agent,用proxies设置代理ip,timeout设置超时时间。可以通过设置verify=False来跳过SSL证书验证。
~~~

### 13.nginx+docker实现项目的部署

~~~
Nginx 是一个很强大的高性能web和反向代理服务，它具有很多非常优越的特性，能够支持高达 5万 个并发连接数的响应。负载均衡的方式有5种，轮询、权重、ip_hash、fair、url_hash.轮询就是默认的方式，排队的理念，用的最多，一般都用这种方式，session做的项目会有单点登录的问题。第一次请求负载到A，下一次负载到B服务器，就会出现找不到用户没登录的情况，需要借助mysql来实现。权重是根据配制的值来处理，值越强代码处理能力越强，主要用于服务器性能差距较大的情况下使用。ip_hash是根据用户ip地址进行负载.fair是根据服务器处理速度分配。url_hash是根据访问地址负载，能利用缓存的优势。部署流程在项目中通过pip freeze>requirements收集项目中的模块。将项目上传到服务器。在服务器中安装python,mysql等所需要的服务，django和flask都通过gunico服务来启动，安装nginx,修改nginx配制文件中的location代理django服务，云服务器需要在防火墙中添加端口号。
~~~

### 14.docker搭建mysql主重

~~~
大多数的项目都是写读多，我们日前日活10万，每天新增3万条数据。采用读写分离的方式搭建了mysql主重，一主一重。也是为了主服务有问题的时候重服务能替换上。主重同步的原理是
1. master 将操作语句记录到 binlog 日志中
2. salve 服务器会在一定时间间隔内对 master 二进制日志进行探测其是否发生改变，如 果发生改变
3. salave 开启两个线程:IO 线程和 SQL 线程
  1)IO 线程:负责读取 master 的 binlog 内容到中继日志 relay log 里;
  2)SQL 线程:负责从 relay log 日志里读出 binlog 内容，并更新到 slave 的数据库里
  (保证数据一致)
 当然也会存在主重延迟的问题，比如1)网络:如主机或者从机的带宽打满、主从之间网络延迟很大，导致主上的 binlog 没有 全量传输到从机，造成延迟。
2)机器性能:从机使用了烂机器?比如主机使用 SSD 而从机还是使用的 SATA。
3)从机高负载:有很多业务会在从机上做统计，把从机服务器搞成高负载，从而造成从 机延迟很大的情况
4)大事务:比如在 RBR 模式下，执行带有大量的 delete 操作，这种通过查看 processlist 相关信息以及使用 mysqlbinlog 查看 binlog 中的 SQL 就能快速进行确认
5)锁: 锁冲突问题也可能导致从机的 SQL 线程执行慢，比如从机上有一些 select .... for update 的 SQL，或者使用了 MyISAM 引擎等。
我们可以通过1. 写操作后的读操作指定发给数据库主服务器
例如，注册账号完成后，登录时读取账号的读操作也发给数据库主服务器。这种方式和业务 强绑定，对业务的侵入和影响较大，如果哪个新来的程序员不知道这样写代码，就会导致一 个 bug。

2. 读从机失败后再读一次主机
这就是通常所说的“二次读取”，二次读取和业务无绑定，只需要对底层数据库访问的 API 进 行封装即可，实现代价较小，不足之处在于如果有很多二次读取，将大大增加主机的读操作 压力。例如，黑客暴力破解账号，会导致大量的二次读取操作，主机可能顶不住读操作的压 力从而崩溃。

3. 关键业务读写操作全部指向主机，非关键业务采用读写分离
例如，对于一个用户管理系统来说，注册 + 登录的业务读写操作全部访问主机，用户的介 绍、爱好、等级等业务，可以采用读写分离，因为即使用户改了自己的自我介绍，在查询时 却看到了自我介绍还是旧的，业务影响与不能登录相比就小很多，还可以忍受。这三种方式来解决
~~~

### 15.线程安全的单例模式对redis、mongo等类的封装

~~~
通过单例模式的方法创建的类在当前进程中只有一个实例。项目中多处使用到redis,mongo，如果每次都新建一个实例，用完需要销毁，虽然python有自动的垃圾回收机制，但是也要经过引用计数、标记清除和分代回收的处理。最简单的单例模式是在一个文件中创建一个类，new一个对象赋值给一个变量。导入的时候利用from import 缓存的特性实现单例模式。在类中通过重写__new__方法实现，判断实例是否存在，如果存在直接返回，如果不存在创建实例，并发访问的情况下还是存在创建多个实例的情况，可以使用线程安全的单例模式，采用 with threading.lock实现。
~~~

### 16.分治算法实现大文件上传

~~~
在短视频平台中，目前有30万用户，10万活跃用户，每天新增3万多条数据，上传的视频大多数都在30m左右。由于网站的原因导致视频上传慢，所以我当时是采用分治算法实现了分片上传。分治算法有两个点，一个是分一个是治。将一个整体分隔成无数个统一的小单元，处理完再合并。上传视频前将视频分隔成小段，每5m分为一个视频上传，上传完进行合并，删除操作即可。可以用云服务器也可以本地搭建视频服务器，如果用云服务器，就直接调用接口传参就可以。实现流程是vue在before_read中获取文件总大小，除以每片大小，获取到总算数。上传的时候携带文件名，文件大小，总片数，当前文件流和当前算数。接口接收到参数进行文件上传的操作，用os.mkdir以文件名创建一个临时文件夹，把每一片放到文件夹下，判断当前上传片数和总片数是否相同，如果相同就进行合并的操作。从文件名对应的文件夹下按顺序读取每一片流写入文件，完成后把临时文件夹删除即可。上传的过程中可能导致上传成功，正要合并突然有问题没合并成功。就会导致上传完了没合并或者上传一半的视频一直在服务器上占用资源，针对这种情况可以用redis去解决，判断当前片数为一时把文件名和总大小存入redis sorted set中，上传成功从redis中清除。celery起一个定时任务，每隔一段时间执行一次，从sorted set中读取出所有的数据，根据文件名去服务器查询此文件名对应的文件夹的文件总大小，如果总大小和文件大小相同代表上传成功，就进行合并的操作。如果不相同就删除这些上传一半的错误数据
视频上传被恶意篡改的情况主要是使用使用哈希值进行完整性校验
在视频文件上传之前，你可以计算其哈希值（如MD5、SHA-256等），并将这个哈希值存储在数据库中或作为视频文件的一个元数据。当需要验证视频文件的完整性时，重新计算文件的哈希值并与存储的哈希值进行比较。如果两者不匹配，则表明视频内容已被篡改。
~~~

### threading多线程模块对患者数据实时更新

~~~
单线程： 指在程序中只有一个执行线程，按照顺序依次执行任务。单线程模型简单直观，但无法充分利用多核处理器的性能。多线程： 可以同时执行多个线程，提高程序的响应速度和效率。多线程模型适用于需要同时处理多个任务或需要利用多核处理器的场景。Python 提供了 threading 模块来支持多线程编程。在患者管理系统中，多线程可以用于实时更新患者的病历、检查结果、用药记录等信息，确保医生和其他医疗人员能够即时获取到最新的患者数据。在高峰时段，多个用户可能同时访问系统查询或更新患者信息。多线程能够有效地处理这些并发请求，减少用户等待时间，提升系统响应速度。在用户问诊支付成功后我们要给患者分配医生，针对更新患者医生这一流程，从订单表中获取一段时间内所有已经支付成功的订单，并使用一个锁lock来确保在更新医生患者表时不会出现数据竞争。然后，定义了一个update_patient_data函数，从数据源获取数据并更新患者信息。simulate_updates函数则创建了多个线程，每个线程都调用update_patient_data函数来并发更新操作。多线程使用要注意线程安全的问题，可以采用互斥锁（Mutex）来解决，当一个线程访问某个共享资源时，它首先必须获得与该资源相关联的互斥锁。如果锁已被另一个线程持有，则当前线程必须等待直到锁被释放。这样可以确保在任意时刻只有一个线程可以访问共享资源。读写锁（Reader-Writer Locks），读写锁是互斥锁的一种优化，它允许同时有多个读操作，但写操作是互斥的。这适用于读多写少的场景，可以提高程序的并发性能。也可以使用信号量（Semaphores）：
信号量是一种更通用的同步机制，可以用来控制多个线程对共享资源的访问。它维护了一个计数器，表示可用资源的数量。线程在访问资源前，需要请求信号量（即减少计数器的值），并在访问完成后释放信号量（即增加计数器的值）。

import threading  
import time  
import random  
  
# 模拟的患者数据库（在实际应用中，这应该是数据库）  
patients = {}  
  
# 锁，用于保护patients字典  
lock = threading.Lock()  
  
# 模拟数据更新函数  
def update_patient_data(patient_id, data):  
    with lock:  
        # 假设这是从某个数据源（如文件、API等）获取的数据  
        print(f"Thread {threading.current_thread().name} updating patient {patient_id}")  
        time.sleep(random.random())  # 模拟数据更新所需的时间  
        patients[patient_id] = data  
        print(f"Patient {patient_id} updated with data: {data}")  
  
# 模拟多个线程同时更新患者数据  
def simulate_updates():  
    threads = []  
    for i in range(1, 6):  # 假设有5个患者需要更新  
        patient_id = f"patient_{i}"  
        data = {"name": f"John Doe {i}", "age": 30 + i, "medication": ["drug1", "drug2"]}  
        thread = threading.Thread(target=update_patient_data, args=(patient_id, data), name=f"Thread_{i}")  
        threads.append(thread)  
        thread.start()  
  
    # 等待所有线程完成  
    for thread in threads:  
        thread.join()  
  
    # 输出更新后的患者数据（仅作演示）  
    print("Updated Patients:")  
    with lock:  
        for patient_id, data in patients.items():  
            print(f"{patient_id}: {data}")  
  
# 运行模拟  
simulate_updates()


~~~

使用multiprocessing进程实时采集医疗设备并进行初步分析，为医生提供设备的运行状态和患者的生理指标信息

~~~python
在设备监控与控制模块，主要是对医疗平台中的设备（如呼吸机、监护仪等）需要实时监控和控制。Python进程可以通过与设备的通信接口连接，实现设备的远程监控和控制功能。在数据采集与分析模块，医疗设备在运行过程中会产生大量的数据。Python进程可以实时采集这些数据并进行初步分析，为医生提供设备的运行状态和患者的生理指标信息。具体实现流程
第一步定义设备类，用于接收医疗设备的数据发送和接收，定义两个方法，一个是send_command，用于发送命令到设备，获取设备的响应。一个是simulate_data向设备发送数据。创建两个进程方法，一个是设备监控与控制进程，另外一个是数据采集与分析进程。通过multiprocessing.Process启动设备监控与控制进程，然后启动数据采集与分析进程，使用multiprocessing.Queue来处理队列，它是进程安全的，可以在不同进程间传递数据，我们也可以使用process.terminate() 或 process.join() 的方法来管理进程，但是terminate() 可能会导致数据丢失或不一致，可以使用join() 来等待进程自然结束。


import multiprocessing  
import time  
import random  
  
# 第一步定义设备类，用于接收医疗设备的数据发送和接收 
class MedicalDevice:  
    def __init__(self):  
        self.data_queue = multiprocessing.Queue()  
  
    def send_command(self, command):  
        # 这里只是模拟，实际中需要发送命令到设备  
        print(f"Sent command: {command}")  
        # 假设设备响应了一些数据  
        response = f"ACK: {command}"  
        return response  
  
    def simulate_data(self):  
        # 模拟设备发送数据  
        while True:  
            data = f"PatientData: HeartRate={random.randint(60, 100)}, BP={random.randint(90, 140)}/{random.randint(60, 90)}"  
            self.data_queue.put(data)  
            time.sleep(1)  # 每秒发送一次数据  
  
# 设备监控与控制进程  
def device_monitor_control(device):  
    while True:  
        command = input("Enter command for device (or 'exit' to quit): ")  
        if command.lower() == 'exit':  
            break  
        response = device.send_command(command)  
        print(f"Device response: {response}")  
  
# 数据采集与分析进程  
def data_collection_analysis(device):  
    while True:  
        if not device.data_queue.empty():  
            data = device.data_queue.get()  
            print(f"Collected data: {data}")  
            # 在这里添加数据分析代码  
            # 例如：解析数据并计算平均值、检测异常值等  
            # analyze_data(data)  
              
        time.sleep(0.1)  # 稍微等待以避免过度轮询  
  
if __name__ == "__main__":  
    device = MedicalDevice()  
      
    # 启动模拟数据发送的线程（在真实场景中，这将是设备自身的行为）  
    data_simulation_process = multiprocessing.Process(target=device.simulate_data)  
    data_simulation_process.start()  
      
    # 通过multiprocessing.Process启动设备监控与控制进程  
    monitor_control_process = multiprocessing.Process(target=device_monitor_control, args=(device,))  
    monitor_control_process.start()  
      
    # 启动数据采集与分析进程  
    # 注意：由于我们使用了multiprocessing.Queue，它是进程安全的，可以在不同进程间传递数据  
    data_collection_process = multiprocessing.Process(target=data_collection_analysis, args=(device,))  
    data_collection_process.start()  
      
    # 在这里可以添加其他代码，比如等待用户输入来优雅地关闭所有进程  
    # ...  
    # 当需要时，可以使用类似 process.terminate() 或 process.join() 的方法来管理进程  
    # 但请注意，terminate() 可能会导致数据丢失或不一致，通常建议使用 join() 来等待进程自然结束  
   
~~~

### 协程大文件写入

~~~python
协程大文件写入是一种利用协程机制来提高大文件写入效率的方法。协程允许程序在单线程内并发执行多个任务，避免了传统多线程或多进程模型中的线程切换开销，同时也能够处理IO阻塞等问题，从而提高程序的执行效率和响应速度。在处理大文件写入时，直接使用传统的文件写入方法（如Python中的open()和write()函数）可能会因为文件过大而导致内存不足或写入速度过慢。为了解决这个问题，我们可以结合协程和流式写入（或分批写入）的方法来实现大文件的高效写入。在医疗系统中，需求处理大文件写入，主要是患者影像数据、大规模基因组序列、或者长时间监测的数据记录。具体实现第一步就是收集数据，主要是和设备进行连接获取到监测数据。第二步编写一个协程函数，该函数负责打开文件、写入数据并关闭文件。使用async with open()来异步打开文件，并使用await来异步写入数据。可以使用asyncio.gather()或其他并发执行机制来同时启动多个协程，每个协程负责写入文件的一部分数据来实现并发协程处理。最后是等待完成：等待所有协程执行完成，确保所有数据都被写入文件。


import asyncio  
  
# 假设我们有一个异步的文件写入函数（在现实中，这可能需要使用第三方库）  
async def async_write_to_file(filename, data_chunk):  
    # 注意：这里的open和write不是异步的，仅为示例  
    with open(filename, 'a') as file:  # 使用追加模式  
        file.write(data_chunk)  
  
# 示例：将大文件分割成多个块，并使用协程并发写入  
async def main():  
    filename = 'large_file.txt'  
    # 假设 data_chunks 是一个包含多个数据块的列表或生成器  
    data_chunks = ['Chunk1', 'Chunk2', 'Chunk3', ...]  # 示例数据块  
  
    tasks = [async_write_to_file(filename, chunk) for chunk in data_chunks]  
    await asyncio.gather(*tasks)  
  
# 运行主协程  
asyncio.run(main())

~~~

### 生成器对日志文件的处理

~~~
系统中有一个模块，要对日志进行处理分析，监测错误信息，包括bug及执行错误，以便在后面的版本中更新迭代，在处理大型日志文件时，我采用的Python生成器，因为它允许你逐行（或按块）处理文件，而不是一次性将整个文件内容加载到内存中。具体实现定义一个方法，传递日志文件的路径。with open打开文件，for遍历每一行，获取到日志的信息，判断日志的级别，用yield返回。常见的日志级别包括TRACE，主要用于开发和调试过程中，帮助开发者深入了解程序的运行细节。DEBUG与TRACE类似，但通常包含的信息比TRACE少一些，更侧重于程序运行过程中的关键变量和流程。INFO级别的日志通常会被打印到生产环境中，以便于监控和排查问题。WARN级别的日志通常表示潜在的问题或错误，需要引起注意，但不一定需要立即处理。ERROR级别的日志通常表示严重的问题或错误，需要引起注意并及时处理。FATAL级别的日志需要立即停止程序并进行修复，以避免造成更大的损失。如果监测到ERROR和FATAL级别的错误，立即向配制的邮箱发预警邮件。

def read_log_file(file_path):  
    """  
    逐行读取日志文件并生成日志行。  
  
    参数:  
    file_path (str): 日志文件的路径。  
  
    返回:  
    生成器，产生日志文件的每一行。  
    """  
    try:  
        with open(file_path, 'r', encoding='utf-8') as file:  # 假设文件是UTF-8编码  
            for line in file:  
                # 这里可以添加对每行日志的预处理或转换  
                # 例如，去除行尾的换行符  
                yield line.strip()  
    except FileNotFoundError:  
        print(f"Error: The file {file_path} does not exist.")  
    except Exception as e:  
        print(f"An error occurred while reading the file: {e}")  
  
# 使用示例  
if __name__ == "__main__":  
    log_file_path = 'path/to/your/logfile.log'  # 修改为你的日志文件路径  
    for log_line in read_log_file(log_file_path):  
        # 在这里处理每一行日志  
        # 例如，打印出来  
        print(log_line)
~~~

### Unittest单元测试

~~~
根据需求文档和原型图开发功能，每开发完一个小模块用unittest做单元测试。单元测试是对软件中的最小可测试单元，这些最小可测试单元通常是函数或类。单元测试的目的是为了尽早发现并修复代码中的错误，确保每个单元都能按预期工作。主要的模块有
TestCase（测试用例）：
是Unittest的核心，用于编写具体的测试代码。每个TestCase的实例就是一个测试用例。
编写测试用例时，需要创建一个测试类继承unittest.TestCase类，并在其中定义测试方法（以test_开头）。
TestFixture（测试固件）：
用于测试用例环境的搭建和销毁。
包括setUp()和tearDown()方法，分别在每个测试用例执行前后调用，用于准备和清理测试环境。
还可以使用setUpClass()和tearDownClass()方法，它们在类的所有测试用例执行前后各调用一次。
TestSuite（测试套件）：
是测试用例的集合。
可以将多个测试用例组织在一起，通过TestLoader加载到TestSuite中，然后一次性执行。
TestRunner（测试执行器）：
用于执行测试套件中的测试用例，并返回测试结果。
如TextTestRunner可以执行测试用例，并生成测试结果报告。
断言（Assertions）：
是测试代码中的核心部分，用于验证代码的实际输出是否与预期输出一致。
如果断言失败，则会抛出AssertionError异常，并标识该测试用例未通过。

的基本步骤如下：
导入unittest模块。
创建测试类并继承unittest.TestCase类。
在测试类中定义测试方法（以test_开头）。
使用断言方法（如assertEqual、assertTrue等）来验证结果。
（可选）编写setUp()和tearDown()方法来准备和清理测试环境。
使用unittest.main()方法或TestRunner来执行测试用例。
~~~

### redis发布订阅

~~~python
在Redis中实现发布订阅模式（pub/sub）通常用于消息传递系统，其中消息发送者（发布者）不直接将消息发送给特定的接收者（订阅者），而是将消息发布到频道（channel）上，所有订阅了该频道的订阅者都可以接收到消息。在医疗平台中，使用Redis的发布订阅模式来实现医生关注特定疾病分类或医院科室分类的实时通知系统。
在这里面有两个角色发布者，发布者发布消息到特定的频道，比如疾病分类或科室分类。订阅者（Subscriber）
订阅者订阅特定的频道，并接收该频道上的所有消息。在使用的过程中经常遇到这几类问题：
1. 消息堆积与客户端断开连接
问题描述：
当订阅者消费消息的速度跟不上生产者发布消息的速度时，可能会导致消息在Redis服务器端堆积。一旦消息堆积达到Redis配置的阈值（如client-output-buffer-limit pubsub），Redis会断开与订阅者的连接，以避免内存耗尽。
解决方案：

监控并优化消息的生产和消费速率，确保订阅者能够及时消费消息。
调整client-output-buffer-limit pubsub的配置参数，增加允许的消息堆积量或调整超时时间。但请注意，这可能会增加Redis的内存使用。
实现订阅者的重连逻辑，当连接断开时自动重新订阅频道。
2. 消息丢失
问题描述：

Redis的发布订阅模型本身不是一种可靠的消息系统。如果订阅者在消息到达时未处于活跃状态（例如，由于网络问题或订阅者崩溃），则这些消息将被丢弃。
解决方案：

如果消息可靠性是一个重要需求，可以考虑使用Redis的其他数据结构（如Streams）或结合其他消息队列系统（如RabbitMQ、Kafka）来实现更可靠的消息传递。
3. 订阅者无法接收到消息
问题描述：

订阅者可能由于网络问题、Redis服务器配置问题或客户端实现问题而无法接收到消息。
解决方案：

检查网络连接，确保订阅者能够访问Redis服务器。
检查Redis服务器的配置，确保没有阻止订阅者接收消息的设置（如IP绑定、防火墙规则等）。
检查客户端实现，确保订阅者正确订阅了频道，并且订阅逻辑没有错误。
4. 连接池超时（主要针对使用连接池的客户端）
问题描述：

在高并发的场景下，如果Redis客户端的连接池大小设置不当，可能会导致连接池耗尽，新的连接请求因无法获取连接而超时。
解决方案：

根据应用的并发需求，适当增加Redis客户端的连接池大小。
优化连接池管理策略，如设置合理的超时时间、及时释放不再使用的连接等。
5. 网络延迟和Redis服务器性能问题
问题描述：

网络延迟或Redis服务器性能不足可能导致消息传递延迟或超时。
解决方案：

优化网络设置，减少网络延迟。
检查并优化Redis服务器的性能，确保它能够处理高并发的消息传递。



发布代码
import redis  
import time  
  
# 连接到Redis  
r = redis.Redis(host='localhost', port=6379, db=0)  
  
# 频道名称，例如 'disease_covid19' 或 'department_surgery'  
channel = 'disease_covid19'  
  
# 模拟发布消息  
def publish_message(channel, message):  
    r.publish(channel, message)  
    print(f"Message '{message}' published to {channel}")  
  
# 循环发布消息  
while True:  
    message = input("Enter message to publish (or 'exit' to quit): ")  
    if message.lower() == 'exit':  
        break  
    publish_message(channel, message)  
    time.sleep(1)  # 等待一秒再次发布
    
订阅消息的代码

import redis  
  
# 连接到Redis  
r = redis.Redis(host='localhost', port=6379, db=0)  
  
# 频道名称  
channel = 'disease_covid19'  
  
# 订阅消息  
def subscribe_to_channel(channel):  
    pubsub = r.pubsub()  
    pubsub.subscribe(channel)  
    for message in pubsub.listen():  
        if message['type'] == 'message':  
            print(f"Received message: {message['data'].decode('utf-8')}")  
  
# 运行订阅者  
subscribe_to_channel(channel)
    
~~~

### 锁解决医疗平台号源问题

~~~
在医疗平台中，因为号源的数据是有限的，为了避免并发访问时号被超出范围的问题。引入锁解决。在 MySQL 数据库中，锁是用来管理对数据库中数据的并发访问的一种机制。锁可以大致分为悲观锁（Pessimistic Locking）和乐观锁（Optimistic Locking）两大类。在分布式系统中，还需要考虑分布式锁（Distributed Locking）的问题。悲观锁假设在数据处理过程中，会发生冲突，所以它在处理数据时就通过加锁的方式来避免冲突。MySQL 的 InnoDB 存储引擎支持行级锁。MyISAM 存储引擎和 InnoDB 引擎在某些情况下也会使用表级锁。表级锁的开销小，但加锁粒度大，并发能力相对较弱。乐观锁（Optimistic Locking）
乐观锁是一种基于“在数据提交更新时，数据在此期间肯定没有被其他事务修改”的假定来完成数据更新的技术。它通常不是数据库级别的锁，而是在应用层面实现的。就是在用户挂号的时候查询一个还有多少并记录，在用户挂号生成订单时再查询一次然后做对比，如果数据一样代码中间没有人操作过，如果不一样代码已经操作过，重新判断。在间体应用下可以通过这两种试来解决，但是在分步式应用中，需要采用redis 的setnx分步式锁解决。setnx是原子性操作，同时只能一个人操作，释放后别人才能操作，并且支持incr等加减操作。setnx使用时会有Redis 的单点故障问题以及网络分区导致的锁失效的问题。可以通过哨兵高可用性解决方案，它能够在主节点故障时自动进行故障转移，将其中一个从节点提升为主节点，并通知其他从节点更新配置。解决网络分区导致的锁失效问题主要是使用分布式锁算法
Redlock算法：Redlock是一个在多个Redis节点上实现分布式锁的算法。它通过在多个Redis节点上获取锁，并对锁进行多次检查来增加安全性。即使在网络分区的情况下，只要大多数节点仍然可访问，Redlock就能保证锁的正确性
~~~

装饰器

~~~
装饰器在原有功能不变的基础上加上新的功能。底层采用闭包理念实现。内外函数嵌套，外层函数返回内层函数，内层函数引用外部函数的变量。装饰器分为有参装饰器和无参装饰器。当func有多个装饰器时，装饰器会按照从下到上的顺序对func进行装饰，也就是最靠近函数的装饰器最先应用装饰，执行的时候从上往下执行。两个以上func被两个及以上装饰器装饰的时候会报错。导入functools包用wraps方法装饰一下。应用场景权限验证，接口执行时间统计，接口过滤
~~~



## 大模型技术点

### langchain事例选择器实现首页推荐模块

~~~
协同过滤算法是一种常用的推荐系统算法，它通过分析用户的行为和偏好，发现用户之间的相似性，或者物品之间的相似性，从而为用户推荐他们可能感兴趣的物品。在首页推荐系统中，协同过滤算法可以基于用户的历史行为数据，预测用户对未接触物品的喜好，进而生成个性化的推荐列表。以下是基于协同过滤算法实现首页推荐的一般步骤和关键点：

协同过滤算法主要分为两类：

基于用户的协同过滤（User-Based Collaborative Filtering, UserCF）
通过分析用户的历史行为数据，找到与目标用户行为相似的其他用户，即“邻居”用户。
综合这些“邻居”用户对某一物品的评分或偏好，预测目标用户对该物品的评分或喜好程度。

基于物品的协同过滤（Item-Based Collaborative Filtering, ItemCF）
通过分析用户的历史行为数据，找到与目标物品相似的其他物品。
根据目标用户对相似物品的评分或偏好，预测目标用户对未评分物品的评分或喜好程度。

二、实现步骤
数据收集
收集用户的行为数据，我医疗平台中主要是基于医疗知识的推荐，用户经常看哪些文章，把用户和文章id写入表中。
构建用户-物品评分矩阵（或行为矩阵），其中行代表用户，列代表物品，矩阵中的元素表示用户对物品的评分或行为强度。
相似度计算
根据选择的协同过滤类型（UserCF或ItemCF），计算用户之间或物品之间的相似度。
常用的相似度计算方法包括余弦相似度（ 余弦相似度的取值范围是 $[-1, 1]$。 - 当两个向量的方向完全相同时，余弦相似度为 1。 - 当两个向量的方向完全相反时，余弦相似度为 -1。 - 当两个向量正交（即垂直）时，余弦相似度为 0。）、皮尔逊相关系数（皮尔逊相关系数是用于度量两个变量X和Y之间线性相关程度的统计量，其值介于-1与1之间，通常用“r”来表示皮尔逊相关系数当r接近1时，表示两个变量呈现强正相关，即一个变量增加，另一个变量也增加。当r接近-1时，表示两个变量呈现强负相关，即一个变量增加，另一个变量减少。当r接近0时，表示两个变量之间没有线性关系或者线性关系非常弱。）。
生成推荐列表
根据相似度计算结果，找到与目标用户或目标物品最相似的用户集合或物品集合。
综合相似用户或相似物品对物品的评分或偏好，预测目标用户对未评分物品的评分或喜好程度。
根据预测评分，为目标用户生成推荐列表，通常选择评分最高的N个物品作为推荐。

我们系统中用的是基于物品的相似度，主要使用的是langchain事例选择器中的最大边际相关性（MMR）。具体实现第一步采集数据，当用户浏览一些医学文章时，把userid和文章id和文章标题写入浏览记录表。根据这些数据处理找到用户感兴趣的前10个分类。根据分类使用similarity_search查询向量数据库,可以通过k值来指定返回的条数，用的是FAISS向量数据库。文章主要来源是医生写的文档以及用requests模块在医疗平台爬取的一些文章。用CharacterTextSplitter进行文本分隔，存入向量数据库

~~~

### RAG基于本地知识库的检索增强，根据患者描述判断大概是哪种病，给出治疗方案和用药

~~~
做本地知识库，第一步就是本地知识库的构建。资料库我们平台上有医生以前写pdf\word，用爬虫去医院官网，国家卫生医疗数据，用document_loaders对markdown、json、pdf等文档的加载，文档有的300mb（6万条）有的500mb(10万条)，模型用的是qwen-7B，模型文件15G，GPU需要30G。服务器其他资源：64G内存，2T硬盘，i7-8核CPU。文档内容主要是表格和文字 ，pdf表格、正则敏感词、乱码过滤，读取的内容是文字和表格，对表格处理采用的是pdfplumber和pandas
遍历文档 pdf.pages[0]获取到页，用.extract_tables() 提取表格，用pd.DataFrame进行转换，
第二步用CharacterTextSplitter进行文本分隔，chunk_size长文本设置1000，短文件设置300到500.chunk_overlap参数主要是处理上下文的，可以设置20左右。使用DashScopeEmbeddings对文本进行向量化处理，调用 FAISS.from_documents存入向量数据库，用db.save_local("llm.faiss")存储文件。查询时导入文件。我们系统定义能处理疾病的种类有心脏病、脑梗、风湿病等10多种。每一种有一些核心关键词描述，放到examples中，当用户输入后，首先是通过相似度算法查询大概是哪类病，然后遍历病的种类，在向量数据库中使用FAISS.load_local加载文件，db.similarity_search(ask, k=3)进行查询，k可以指定召回条数，获取到具体的治疗方案和用药，调用大模型处理返回结果。
~~~

### 向量模型对比

<img src="img/image-20240829144349476.png">

<img src="img/image-20240829144522324.png">



~~~
1. OpenAI Embeddings
OpenAI的嵌入，包括文本和图像嵌入，经过大规模数据集训练，有效捕捉语义，适用于高级NLP任务。
图像嵌入可以进行零样本分类，无需训练时的目标类别标签。
使用OpenAI嵌入需要大量计算资源，并非所有用户都能负担。
训练后嵌入固定，灵活性有限，无法根据新数据更新。
2. HuggingFace Embeddings
多功能性：涵盖文本、图像、音频和多模态数据的多种模型。
可定制：模型可在定制数据上进行微调，增强专用应用性能。
易于集成：可无缝集成到其他HuggingFace库（如Transformers），提供连贯的开发环境。
定期更新：频繁添加新模型和功能，反映最新的AI研究进展。
局限：
访问限制：某些功能需要登录，可能对寻求完全开源解决方案的用户构成障碍。
灵活性问题：与完全开源选项相比，HuggingFace在某些方面可能提供的灵活性较少。
3. Gensim Word Embeddings
专注于文本：Gensim专注于文本嵌入，如Word2Vec和FastText，支持在新文本数据上训练定制嵌入。
实用功能：提供相似性查找和类比功能，帮助完成各种NLP任务。
开源：Gensim的模型完全开源，无使用限制，促进透明性和易用性。
仅限NLP：Gensim仅专注于NLP，不支持图像或多模态嵌入。
模型选择有限：与HuggingFace等库相比，可用模型范围较小。
4. Facebook Embeddings
广泛训练：Facebook的文本嵌入经过大规模语料库训练，适用于各种NLP任务。
定制训练：用户可在新数据上训练这些嵌入，满足特定需求。
多语言支持：支持100多种语言，适用于全球应用。
集成：可无缝集成到下游模型中，增强整体AI流程。
安装复杂：安装Facebook嵌入通常需要从源代码设置，过程复杂。
不够即插即用：与HuggingFace相比，Facebook嵌入实现起来更加直接，但需要额外设置。
5.DashScopeEmbeddings是阿里云提供的一种文本嵌入（Embedding）服务，它能够将文本数据转换为低维连续的向量表示，从而保留文本之间的语义关系。这种转换使得大模型能够更容易地理解和处理文本数据。
DashScopeEmbeddings通过标准的API接口，提供了多种模型服务，其中包括支持中文文本的嵌入模型。这些模型能够将输入的文本转换为固定维度的向量，这些向量在向量空间中保持了文本之间的语义相似性。

多模型支持：DashScopeEmbeddings提供了多种嵌入模型，如text-embedding-v1、text-embedding-v2等，用户可以根据具体需求选择合适的模型。
高效性：模型能够快速处理大量文本数据，生成对应的向量表示，满足大规模应用场景的需求。
语义保持：生成的向量在向量空间中保持了文本之间的语义相似性，使得大模型能够基于这些向量进行更准确的文本理解和处理。
文本相似度计算：通过比较文本向量的余弦相似度，可以评估文本之间的相似程度。
文本分类：将文本向量作为输入，训练分类模型进行文本分类。
信息检索：在向量检索服务中，利用文本向量进行快速、准确的文本检索。
问答系统：在构建问答系统时，可以利用文本嵌入技术将问题和答案转换为向量，从而进行语义匹配和答案生成。
DashScopeEmbeddings支持多种输入方式，包括字符串、字符串列表和文件。对于字符串输入，需要确保单个字符串的长度不超过2048个字符；对于字符串列表和文件输入，需要确保单次请求中处理的文本条数不超过25条，且每条文本的长度也不超过2048个字符。
~~~

### chatGLM、通义千问、百川、星火等大模型，最终选择了Qwen-7B模型

~~~
1. 开发主体与背景
ChatGLM：是基于OpenAI的GPT模型框架构建的生成式语言模型，其开发和应用可能与华为云等相关技术平台紧密相关。
通义千问：由阿里云自主研发，是阿里云在人工智能领域的重要布局，体现了阿里云在大数据处理和自然语言理解方面的技术实力。
百川：由百川智能推出，是该公司在大模型领域的重要产品，融合了意图理解、信息检索以及强化学习技术。
星火：星火大模型是中国科学技术大学自然语言处理实验室发布的大型自然语言处理模型，基于深度学习技术构建，使用了海量的中文文本数据进行训练。
2. 技术特点与架构
ChatGLM：采用大规模预训练数据集，能够理解上下文并生成连贯、自然的回复，适用于构建对话系统、智能客服等应用。
通义千问：具备强大的语言处理能力，可以理解和分析用户输入的自然语言，提供高效、智能的语言服务体验，包括文字创作、翻译服务、对话模拟等多种应用场景。
百川：融合了意图理解、信息检索以及强化学习技术，结合有监督微调与人类意图对齐，在知识问答、文本创作领域表现突出。
星火：采用Transformer神经网络结构，能够直接处理整个句子或段落，避免了传统RNN和CNN在处理长序列时出现的问题。其训练数据来自于中国科学技术大学自主研发的大规模中文文本语料库，经过自监督学习等方法的训练，性能表现出色。
3. 应用场景与性能
ChatGLM：广泛应用于对话系统、智能客服等领域，提供高质量的对话体验。
通义千问：不仅限于对话系统，还涵盖了文字创作、文本处理、编程辅助、翻译服务等多个领域，展现出了广泛的应用潜力。
百川：在知识问答、文本创作等领域具有显著优势，能够为用户提供精准、高效的服务。
星火：在中文问答、机器翻译、文本分类等自然语言处理任务上表现出色，其性能已经接近甚至超过人类水平。

chatGLM：这是由智谱 AI 公司开发的一款大语言模型，它是基于 GLM 模型发展而来的，适用于商业分析、决策辅助、客户服务等领域。chatGLM 拥有强大的语言理解和生成能力，能够与用户进行自然、流畅的对话。
参数配置：
ChatGLM-6B是一个开源的、支持中英双语的对话语言模型，基于General Language Model (GLM)架构，具有62亿参数。
结合模型量化技术，用户可以在消费级的显卡上进行本地部署（INT4量化级别下最低只需6GB显存）。
实现原理：
ChatGLM采用了与ChatGPT相似的技术，针对中文问答和对话进行了优化。
通过预训练技术学习和分析大量的文本数据获取通用知识，并通过有监督微调技术提升模型在特定任务上的性能。

通义千问：这是阿里云推出的一款用于智能问答、知识检索、文案创作等场景的大模型。通义千问注重实际应用，能够帮助用户快速获取信息和解决问题。Qwen-7B的上下文长度可以达到2048个tokens，甚至可以通过扩展技术达到超过8192个tokens的长度
~~~



### langchain RouterChain实现智能问诊系统

~~~python
在智能问诊系统中，RouterChain可以根据患者的症状描述和病史信息，将查询路由到不同的医疗专家链（如内科、外科、儿科等）。每个专家链都经过训练，能够针对特定领域的疾病提供初步的诊断建议或转诊建议。
例如，当患者输入“我最近一直咳嗽，并伴有胸痛”，RouterChain可以分析这些症状，并将其路由到呼吸内科的专家链进行进一步询问和诊断。

首先，我们需要假设你已经有了几个训练好的专家链，例如InternalMedicineChain（内科链）、SurgeryChain（外科链）、PediatricsChain（儿科链）等，这些链能够处理各自领域的医疗问题。

然后，我们需要实现一个RouterChain，它使用某种逻辑（可能是基于预定义的关键字、机器学习模型或两者结合）来决定哪个专家链应该处理输入的查询。

from langchain.chains.llm import LLMChain
from langchain_community.llms import Tongyi

llm = Tongyi()
from langchain.prompts import PromptTemplate
from langchain.chains.conversation.base import ConversationChain
from langchain.chains.router.llm_router import LLMRouterChain,RouterOutputParser
from langchain.chains.router.multi_prompt_prompt import MULTI_PROMPT_ROUTER_TEMPLATE
from langchain.chains.router import MultiPromptChain

#呼吸科链
physics_template = """您是一位非常聪明的呼吸科医生.\n
您擅长以简洁易懂的方式回答呼吸科问题.\n
当您不知道问题答案的时候，您会坦率承认不知道.\n
下面是一个问题:
{input}"""
physics_prompt = PromptTemplate.from_template(physics_template)

# 呼吸科的任务
physicschain = LLMChain( llm=llm,prompt=physics_prompt)

#儿科链
math_template = """您是一位非常优秀的儿科医生.\n
您擅长回答儿科问题.\n
当您不知道问题答案的时候，您会坦率承认不知道.\n
您之所以如此优秀，是因为您能够将困难问题分解成组成的部分，回答这些部分，然后将它们组合起来，回答更广泛的问题.\n
下面是一个问题:
{input}"""

math_prompt = PromptTemplate.from_template(math_template)

###儿科的任务
mathschain = LLMChain(llm=llm, prompt=math_prompt,)

# 默认任务
default_chain = ConversationChain(
    llm = llm,
    output_key="text"
)

# 组合路由任务
destination_chains = {}  
destination_chains["physics"] = physicschain
destination_chains["math"] = mathschain

# 定义路由Chain
router_template = MULTI_PROMPT_ROUTER_TEMPLATE.format(destinations="physics:擅长呼吸科问题\n math:擅长回答儿科问题")
router_prompt = PromptTemplate(
    template=router_template,
    input_variables=["input"],
    output_parser=RouterOutputParser()
)
router_chain = LLMRouterChain.from_llm(
    llm,
    router_prompt
)
chain = MultiPromptChain(
    router_chain=router_chain,
    destination_chains=destination_chains,
    default_chain=default_chain,
    verbose=True
)
# question = "什么是牛顿第一定律?"
# print(router_chain.invoke(question))
# chain.run(question)

question = "小孩感冒咳嗽怎么办？"
print(router_chain.invoke(question))
print(chain.invoke(question))

~~~

### LangChain Agent作为一个智能辅助工具，集成在医疗问诊系统中

~~~python
在医疗问诊过程中，患者常常需要向医生描述自己的症状、病史等信息。这些信息可能复杂且多样化，医生需要花费大量时间进行理解和分析。LangChain Agent可以作为一个智能辅助工具，集成在医疗问诊系统中。当患者输入症状描述和病史信息时，Agent能够利用自然语言处理技术（NLP）和预训练的语言模型（如GPT系列）来理解并初步分析这些信息。实现流程主要是
症状解析：Agent首先对患者的症状描述进行解析，识别出关键症状词和可能的疾病关联。定义ExpertChain
每个ExpertChain负责一个特定医疗领域的诊断逻辑。

class ExpertChain:  
    def __init__(self, specialty):  
        self.specialty = specialty  # 如 '内科', '外科'  
        self.knowledge_base = {}  # 假设的知识库，实际中可能包含大量医学知识和推理逻辑  
  
    def process_query(self, query):  
        # 这里简化处理，只根据输入返回一些固定的诊断建议  
        if '咳嗽' in query and '发热' in query:  
            return f"考虑{self.specialty}的呼吸道感染，建议进一步检查。"  
        else:  
            return f"在{self.specialty}领域，症状不明显，建议咨询全科医生。"
            

病史询问：根据解析结果，Agent可以进一步询问患者的病史信息，以获取更全面的诊断依据。
专家链路由：基于患者的症状和病史，Agent利用RouterChain或类似的路由机制，将查询路由到相应的医疗专家链（如内科、外科、儿科等）。每个专家链都经过训练，能够针对特定领域的疾病提供初步的诊断建议或转诊建议。
定义RouterChain，RouterChain 负责根据输入的症状和病史信息将查询路由到相应的 ExpertChain

from langchain.chains import Chain  
  
class RouterChain(Chain):  
    def __init__(self, expert_chains):  
        self.expert_chains = expert_chains  # 字典，键为科室，值为ExpertChain实例  
  
    def run(self, input_data):  
        # 假设input_data包含'symptoms'和'medical_history'  
        # 这里简单根据症状中包含的关键词来决定路由到哪个ExpertChain  
        if '咳嗽' in input_data['symptoms']:  
            chain_to_use = self.expert_chains['内科']  
        elif '伤口' in input_data['symptoms']:  
            chain_to_use = self.expert_chains['外科']  
        else:  
            chain_to_use = None  # 或者可以设置一个默认的ExpertChain  
  
        if chain_to_use:  
            return chain_to_use.process_query(input_data['symptoms'])  
        else:  
            return "无法确定科室，请提供更详细的症状描述。"

诊断建议：专家链接收查询后，根据自身的知识库和逻辑进行推理，最终给出初步的诊断建议或转诊建议。
患者反馈：患者可以根据Agent提供的建议进行反馈，进一步调整或确认诊断方向。

整合Agent
Agent 可以是一个更高层次的封装，用于处理用户输入、调用 RouterChain 并处理用户反馈。
class MedicalAgent:  
    def __init__(self, router_chain):  
        self.router_chain = router_chain  
  
    def handle_query(self, symptoms, medical_history):  
        # 构造输入数据  
        input_data = {'symptoms': symptoms, 'medical_history': medical_history}  
        # 调用RouterChain  
        diagnosis = self.router_chain.run(input_data)  
        # 这里可以添加代码来处理患者的反馈，但在这个示例中我们省略了  
        return diagnosis  
  
# 初始化ExpertChains和RouterChain  
expert_chains = {  
    '内科': ExpertChain('内科'),  
    '外科': ExpertChain('外科')  
}  
router_chain = RouterChain(expert_chains)  
agent = MedicalAgent(router_chain)  
  
# 使用Agent  
diagnosis = agent.handle_query("咳嗽，发热", "无特殊病史")  
print(diagnosis)
~~~

### 对话机器人

~~~python
为了实现一个基于LangChain的医疗领域客服机器人，具有记忆功能并支持多轮对话，我们需要设计一个能够跟踪对话上下文、管理用户历史问题并据此生成响应的系统。这通常涉及到状态管理、对话管理以及自然语言处理（NLP）技术的综合运用。

以下是一个简化的设计思路和代码框架，用于构建这样一个系统：

1. 设计思路
状态管理：使用某种形式的状态存储（如字典、数据库或专门的会话存储服务）来跟踪对话的上下文，包括用户的历史问题和机器人的响应。
对话管理：设计一个对话管理器，负责接收用户输入、更新状态、决定下一步操作（如分类问题、查询知识库、生成响应）并发送响应给用户。
记忆功能：利用状态存储来实现记忆功能，确保机器人能够记住之前的对话内容，并在后续的对话中利用这些信息。
多轮对话：通过对话管理器和状态存储，支持用户与机器人之间的多轮交互，直到用户的问题得到解决或对话自然结束。
2. 代码实现框架
这里我们使用Python和LangChain的API来构建这个系统。由于LangChain本身不直接提供对话管理或状态管理的功能，我们需要自己实现这些部分。不过，我们可以利用LangChain的LLM（大型语言模型）功能来生成响应。

python
from langchain.llms import OpenAI  
from typing import Dict, Any  
  
class MedicalChatbot:  
    def __init__(self, llm: OpenAI):  
        self.llm = llm  
        self.conversation_state: Dict[str, Any] = {}  # 用于存储对话状态的字典  
  
    def handle_message(self, user_input: str) -> str:  
        # 在这里可以添加更复杂的对话管理逻辑，比如问题分类、情感分析等  
        # 但为了简化，我们直接假设所有输入都需要生成响应  
  
        # 更新对话状态（这里只是简单地将用户输入添加到状态中，实际中可能更复杂）  
        self.conversation_state['user_input'] = user_input  
        # 假设还有其他状态需要跟踪，可以在这里添加  
  
        # 构造提示给LLM，使其能够利用对话状态  
        prompt = self.construct_prompt(user_input)  
  
        # 使用LLM生成响应  
        response = self.llm(prompt, temperature=0.7)['text']  
  
        # 返回响应给用户，并可以选择性地将响应也添加到对话状态中  
        self.conversation_state['bot_response'] = response  
        return response  
  
    def construct_prompt(self, user_input: str) -> str:  
        # 根据对话状态和用户输入构造LLM的提示  
        # 这里只是一个简单的示例，实际中可能需要更复杂的逻辑来生成提示  
        # 假设我们之前保存了用户的所有输入和机器人的所有响应  
        previous_inputs = self.conversation_state.get('previous_inputs', [])  
        previous_responses = self.conversation_state.get('previous_responses', [])  
  
        # 构造包含对话历史的提示  
        prompt = f"你是一个医疗领域的专家。之前的对话如下：\n"  
        for input, response in zip(previous_inputs, previous_responses):  
            prompt += f"用户：{input}\n机器人：{response}\n"  
        prompt += f"现在，用户说：{user_input}\n请给出你的专业建议或诊断。"  
  
        # 更新对话状态以包含本次用户输入  
        self.conversation_state['previous_inputs'].append(user_input)  
        # 注意：这里我们没有立即将响应添加到previous_responses中，因为它将在handle_message函数末尾添加  
  
        return prompt  
  
# 初始化LLM和聊天机器人  
llm = OpenAI(temperature=0.7)  
chatbot = MedicalChatbot(llm)  
  
# 模拟对话  
user_input1 = "我最近一直咳嗽，伴有轻微的发热。"  
response1 = chatbot.handle_message(user_input1)  
print(f"机器人响应：{response1}")  
  
user_input2 = "我需要去看医生吗？"  
response2 = chatbot.handle_message(user_input2)  
print(f"机器人响应：{response2}")  
  
# 此时，chatbot.conversation_state包含了对话的上下文信息
注意事项
状态管理：在上面的示例中，我们使用了一个简单的字典来跟踪对话状态。在实际应用中，你可能需要使用更复杂的数据结构或数据库来存储状态信息。
对话管理：示例中的对话管理非常基础，只是简单地将用户输入传递给LLM并返回响应。在实际应用中，你可能需要实现更复杂的对话管理逻辑，比如问题分类
~~~
