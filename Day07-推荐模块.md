## 1.numpy介绍

NumPy（Numerical Python）是 Python 中用于科学计算的核心库，专为处理大型多维数组和矩阵运算而设计，提供了高效的数值计算工具和数学函数，是数据分析、机器学习、科学计算等领域的基础库。

核心特点

1. **高效的多维数组对象**：`ndarray`（N-dimensional array）是 NumPy 的核心数据结构，相比 Python 原生列表，它具有更紧凑的内存布局和更快的运算速度。
2. **广播功能**：支持不同形状数组之间的算术运算，无需手动扩展维度。
3. **丰富的数学函数**：内置大量用于数组运算的函数（如线性代数、傅里叶变换、随机数生成等）。
4. **与其他库的兼容性**：是 Pandas、Matplotlib、Scikit-learn 等数据科学库的基础，数据可以无缝交互。

## 2.numpy常用方法

### 一、数组创建与基础操作

#### 1. 数组创建函数（`numpy` 模块）

- `np.array()`：从列表 / 元组创建数组（最基础）。
- `np.zeros(shape)`：创建全 0 数组。
- `np.ones(shape)`：创建全 1 数组。
- `np.empty(shape)`：创建未初始化的空数组（速度快）。
- `np.arange(start, stop, step)`：生成整数序列（类似 Python `range`）。
- `np.linspace(start, stop, num)`：生成均匀分布的数值（指定数量）。
- `np.logspace(start, stop, num)`：生成对数分布的数值。
- `np.eye(n)`：创建 n×n 单位矩阵（对角线为 1，其余为 0）。
- `np.diag(arr)`：从一维数组创建对角矩阵，或提取矩阵对角线。
- `np.full(shape, fill_value)`：创建填充指定值的数组。
- `np.random` 子模块：生成随机数组（如 `np.random.rand`、`np.random.randn`、`np.random.randint` 等）。

#### 2. `ndarray` 对象基础属性

- `.shape`：数组维度（如 `(2,3)` 表示 2 行 3 列）。
- `.dtype`：元素数据类型（如 `int64`、`float32`）。
- `.size`：元素总数（行数 × 列数）。
- `.ndim`：数组维度数（1 维、2 维等）。
- `.itemsize`：每个元素的字节大小。

### 二、数组形状与维度操作

#### 1. 形状修改（`ndarray` 方法）

- `.reshape(shape)`：重塑数组形状（不改变原数组）。
- `.resize(shape)`：重塑数组形状（直接修改原数组）。
- `.flatten()`：将多维数组展平为 1 维（返回副本）。
- `.ravel()`：将多维数组展平为 1 维（返回视图，修改会影响原数组）。
- `.transpose()` / `.T`：数组转置（行列互换）。
- `.swapaxes(axis1, axis2)`：交换两个维度。

#### 2. 数组拼接与分割（`numpy` 模块）

- `np.concatenate(arrays, axis)`：沿指定轴拼接多个数组。
- `np.vstack(arrays)`：垂直拼接（按行，等价于 `axis=0`）。
- `np.hstack(arrays)`：水平拼接（按列，等价于 `axis=1`）。
- `np.stack(arrays, axis)`：新增维度拼接（与 `concatenate` 区别）。
- `np.split(arr, indices_or_sections, axis)`：沿指定轴分割数组。
- `np.vsplit(arr, n)`：垂直分割（按行）。
- `np.hsplit(arr, n)`：水平分割（按列）。

### 三、元素级运算与广播

#### 1. 算术运算（支持运算符重载和函数形式）

- 运算符：`+`、`-`、`*`、`/`、`//`（整除）、`%`（取余）、`**`（幂）。
- 对应函数：`np.add(a, b)`、`np.subtract(a, b)`、`np.multiply(a, b)`、`np.divide(a, b)` 等。

#### 2. 广播机制相关（自动扩展维度匹配）

- 无需手动调用方法，NumPy 会自动处理不同形状数组的运算（如 `(3,3) + (3,)` 会广播为 `(3,3) + (3,3)`）。

#### 3. 元素级数学函数（`numpy` 模块）

- 三角函数：`np.sin()`、`np.cos()`、`np.tan()`、`np.arcsin()` 等。
- 指数 / 对数：`np.exp()`（指数）、`np.log()`（自然对数）、`np.log10()`、`np.log2()` 等。
- 其他：`np.sqrt()`（开方）、`np.abs()`（绝对值）、`np.sign()`（符号函数）、`np.ceil()`（向上取整）、`np.floor()`（向下取整）、`np.round()`（四舍五入）。

### 四、统计与聚合函数

#### 1. 聚合运算（`ndarray` 方法或 `numpy` 函数）

- 求和：`.sum(axis)` 或 `np.sum(arr, axis)`。
- 平均值：`.mean(axis)` 或 `np.mean(arr, axis)`。
- 最大值 / 最小值：`.max(axis)` / `.min(axis)` 或 `np.max(arr, axis)` / `np.min(arr, axis)`。
- 标准差 / 方差：`.std(axis)` / `.var(axis)` 或 `np.std(arr, axis)` / `np.var(arr, axis)`。
- 中位数：`np.median(arr, axis)`（注意：是 `numpy` 函数，非 `ndarray` 方法）。
- 累加 / 累乘：`.cumsum(axis)`（累积和）、`.cumprod(axis)`（累积积）。

#### 2. 索引相关统计（`ndarray` 方法）

- `.argmax(axis)` / `.argmin(axis)`：返回最大值 / 最小值的索引。
- `.argsort(axis)`：返回排序后的索引。

### 五、数组索引与切片

#### 1. 基础索引（直接操作 `ndarray`）

- 单元素索引：`arr[i, j]`（多维数组）。
- 切片：`arr[start:stop:step]`（支持多维切片，如 `arr[1:3, 0:2]`）。

#### 2. 高级索引（`numpy` 支持）

- 布尔索引：`arr[arr > 0]`（筛选满足条件的元素）。
- 花式索引：`arr[[0, 2], [1, 3]]`（按索引列表取元素）。
- `np.take(arr, indices, axis)`：按索引取元素（类似花式索引）。
- `np.put(arr, indices, values)`：按索引修改元素。

### 七、逻辑与比较操作

- 比较运算符：`==`、`!=`、`>`、`<`、`>=`、`<=`（返回布尔数组）。
- 逻辑函数：`np.logical_and(a, b)`（与）、`np.logical_or(a, b)`（或）、`np.logical_not(a)`（非）。
- `np.where(condition, x, y)`：条件判断，满足则取 `x`，否则取 `y`。
- `np.any(arr, axis)`：判断是否有至少一个 `True`（存在性）。
- `np.all(arr, axis)`：判断是否所有元素都是 `True`（全满足）。

### 八、其他常用功能

#### 1. 去重与排序

- `np.unique(arr)`：返回数组中唯一值（去重并排序）。
- `.sort(axis)`：对数组排序（修改原数组）。
- `np.sort(arr, axis)`：对数组排序（返回副本，不修改原数组）。

#### 2. 缺失值处理

- `np.isnan(arr)`：判断元素是否为 `NaN`（非数字）。
- `np.isinf(arr)`：判断元素是否为无穷大。
- `np.nan_to_num(arr)`：将 `NaN` 替换为 0 或指定值。

#### 3. 输入输出

- `np.save(file, arr)`：保存数组到 `.npy` 文件。
- `np.load(file)`：加载 `.npy` 文件中的数组。
- `np.savetxt(file, arr)`：保存数组到文本文件。
- `np.loadtxt(file)`：从文本文件加载数组。

## 3.pandas

Pandas 是 Python 中用于**数据处理和分析**的核心库，专为处理结构化数据（如表格、CSV、Excel 等）设计，提供了高效、灵活的数据结构和丰富的数据分析工具，是数据科学、机器学习、金融分析等领域的必备工具。

### 核心特点

1. **强大的数据结构**：
   - `Series`：一维带标签的数组（可理解为 "带索引的列表"）。
   - `DataFrame`：二维表格型数据结构（类似 Excel 表格或数据库表），包含行索引和列标签，是 Pandas 最核心的数据结构。
2. **高效的数据操作**：支持快速的筛选、排序、分组、合并、缺失值处理等操作。
3. **丰富的 IO 工具**：轻松读取 / 写入 CSV、Excel、JSON、SQL 等多种格式的数据。
4. **与其他库兼容**：与 NumPy、Matplotlib、Scikit-learn 等库无缝集成，形成数据科学完整工作流

## 4.pandas常用方法

### 一、数据结构基础（`Series` 与 `DataFrame`）

#### 1. 创建对象

- `pd.Series(data, index, dtype)`：创建一维 Series（带标签的数组）。
- `pd.DataFrame(data, index, columns, dtype)`：创建二维 DataFrame（表格数据）。
- `pd.DataFrame.from_dict(dict)`：从字典创建 DataFrame。
- `pd.DataFrame.from_records(records)`：从记录列表创建 DataFrame。

### 二、数据读取与写入（IO 操作）

#### 1. 读取数据（`pandas` 模块）

- `pd.read_csv(filepath)`：读取 CSV 文件。
- `pd.read_excel(filepath)`：读取 Excel 文件（需安装 `openpyxl` 或 `xlrd`）。
- `pd.read_json(filepath)`：读取 JSON 文件。
- `pd.read_sql(query, conn)`：从 SQL 数据库读取数据（需数据库连接）。
- `pd.read_html(url)`：从 HTML 网页读取表格数据。

#### 2. 写入数据（`DataFrame` 方法）

- `.to_csv(filepath)`：写入 CSV 文件。
- `.to_excel(filepath)`：写入 Excel 文件。
- `.to_json(filepath)`：写入 JSON 文件。
- `.to_sql(table_name, conn)`：写入 SQL 数据库。

### 三、数据查看与基础信息

#### 1. 查看数据（`DataFrame` 方法）

- `.head(n)`：查看前 `n` 行（默认 5 行）。
- `.tail(n)`：查看后 `n` 行（默认 5 行）。
- `.sample(n)`：随机查看 `n` 行数据。
- `.shape`：返回数据维度（行数，列数）。
- `.columns`：返回列标签列表。
- `.index`：返回行索引列表。

#### 2. 数据信息（`DataFrame` 方法）

- `.info()`：查看数据类型、非空值数量等基本信息。
- `.describe()`：对数值列进行统计摘要（均值、标准差、分位数等）。
- `.dtypes`：返回各列的数据类型。
- `.nunique()`：返回每列的唯一值数量。

### 四、数据选择与筛选

#### 1. 列选择

- `df['column']` 或 `df.column`：选择单列（返回 Series）。
- `df[['col1', 'col2']]`：选择多列（返回 DataFrame）。

#### 2. 行选择（索引）

- `.loc[label]`：按行标签（索引名）选择行。
- `.iloc[position]`：按行位置（整数索引）选择行。
- 示例：`df.loc[3]`（选标签为 3 的行）、`df.iloc[0:3]`（选前 3 行）。

#### 3. 条件筛选

- 布尔索引：`df[df['age'] > 30]`（筛选满足条件的行）。
- 多条件组合：`df[(df['A'] > 10) & (df['B'] == 'x')]`（需用 `&` 而非 `and`）。
- `.query(expr)`：用字符串表达式筛选，如 `df.query("age > 30 and city == '北京'")`。

### 五、数据清洗

#### 1. 缺失值处理（`DataFrame` 方法）

- `.isnull()` / `.notnull()`：判断是否为缺失值（返回布尔表）。
- `.dropna(axis, how, thresh)`：删除含缺失值的行 / 列（`axis=0` 删行，`axis=1` 删列）。
- `.fillna(value, method)`：填充缺失值（如 `value=0` 用 0 填充，`method='ffill'` 向前填充）。
- `.interpolate(method)`：用插值法填充缺失值（如线性插值）。

#### 2. 重复值处理

- `.duplicated()`：判断每行是否为重复值（返回布尔 Series）。
- `.drop_duplicates(subset, keep)`：删除重复行（`subset` 指定列，`keep='first'` 保留第一行）。

#### 3. 数据类型转换

- `.astype(dtype)`：转换列的数据类型，如 `df['age'].astype(int)`。
- `pd.to_datetime(df['date'])`：将列转换为 datetime 类型。
- `pd.to_numeric(df['num'], errors='coerce')`：转换为数值类型（错误值转为 NaN）。

### 六、数据转换与操作

#### 1. 列操作

- `.rename(columns={old: new})`：重命名列。
- `.drop(columns=['col1'])`：删除指定列。
- `.assign(new_col=df['col'] * 2)`：新增列（返回新 DataFrame，不修改原数据）。
- `.insert(loc, column, value)`：在指定位置插入新列。

#### 2. 行操作

- `.drop(index=[0, 1])`：删除指定行。
- `.append(other_df)`：追加行（已过时，推荐 `pd.concat`）。
- `.reset_index(drop=True)`：重置行索引（`drop=True` 不保留原索引）。
- `.set_index('column')`：将指定列设为行索引。

#### 3. 排序

- `.sort_values(by, ascending)`：按列值排序（`by` 指定列，`ascending=False` 降序）。
- `.sort_index(ascending)`：按行索引排序。

### 七、分组与聚合（GroupBy）

- `.groupby(by)`：按列分组（返回 GroupBy 对象）。
- 常用聚合操作（GroupBy 方法）：
  - `.sum()`：求和
  - `.mean()`：求均值
  - `.max()` / `.min()`：最大值 / 最小值
  - `.count()`：计数
  - `.agg(func)`：自定义聚合函数（如 `grouped.agg({'col1': 'sum', 'col2': 'mean'})`）
- 示例：`df.groupby('city')['salary'].mean()`（按城市分组计算平均工资）。

### 八、数据合并与连接

- `pd.concat([df1, df2], axis)`：拼接数据（`axis=0` 纵向拼接，`axis=1` 横向拼接）。

- ```
  pd.merge(df1, df2, on='key')
  ```

  ：类似 SQL 的 join 操作（按关键字合并）。

  - `how='inner'`：内连接（默认）
  - `how='left'` / `how='right'`：左 / 右连接
  - `how='outer'`：外连接

- `.join(other_df, on='key')`：按索引合并（DataFrame 方法）。

### 九、时间序列处理

- `pd.date_range(start, end, freq)`：生成时间序列索引（如 `pd.date_range('2023-01-01', periods=7)`）。

- ```
  .dt
  ```

   

  访问器（Series 方法）：

  - `s.dt.year` / `s.dt.month`：提取年 / 月
  - `s.dt.dayofweek`：提取星期几（0 = 周一，6 = 周日）

- `.resample(rule)`：时间重采样（如 `df.resample('M').sum()` 按月求和）。

### 十、其他常用功能

- `.value_counts()`：统计 Series 中各值的出现次数。
- `.corr()`：计算列之间的相关系数。
- `.pivot_table(values, index, columns, aggfunc)`：创建透视表（类似 Excel 数据透视表）。
- `.apply(func, axis)`：对行或列应用自定义函数（`axis=0` 按列，`axis=1` 按行）。
- `.replace(to_replace, value)`：替换值（如 `df['col'].replace('a', 'b')`）。

### 首页

1.缓存

~~~
新闻、商品不是从表里直接读取。计算规则：  浏览量50%,点赞10%，收藏 40%
celery定时每小时执行一次，统计添加日期是近三个月的，查询相应的表计算，把数据存入redis缓存中。首页读取直接读取缓存，如果存在返回，如果不存在查询mysql。存入到redis中

1.设计表  
新闻表、用户表，浏览记录表、点赞表、收藏表
2.点击进入详情页，userid\newsid写入到浏览记录表
3.celery定时任务，查询新闻表  {“id”:1,"title":'','score':30},存入redis
4.并发获取加锁
  news  = r.get()
  if news:
     return 
  else:
     #setnx
     with threading.lock():
         news = news.query.all()
         r.set()
     sleep(1)
~~~

2.海量数据分页优化

~~~
1，2，3.。。。。100   1000
select   from   limit 0,1000
                      1000,2000
                      
                      
索引优化
{"homepage1":1005}
{"homepage2":2008}
select  from  where id>1005  order by  id asc  limit 0,1000

1,...10,点击10，10-20页
~~~

3.推荐功能
首次使用平台，没登录也没操作。首页显示信息。系统推荐信息（产品思维）
记录，基于用户本身喜好推荐

## 5.推荐系统需求

推荐系统是支撑平台核心体验的关键模块，其核心目标是精准连接用户与内容 / 商品，提升用户停留时长、互动率及商业转化

## 6.推荐系统的实现

~~~
分析用户行为，推荐用户感兴趣的商品
协同过滤算法
基于用户
查询和我类似的用户
userid   goodsid  score
1          1
2          1
2          2
3          5

{1:goods1,goods2,2:goods1 0.8,goods2 0.6,goods3,goods4,3:goods4,goods5,goods6}
{1:2,8,9}

基于物品
1.收集数据源
2.对数据源进行分析
3.推荐（在线）

~~~

#### . 基于用户的协同过滤（User-based CF）

- **原理**：找到与目标用户 “兴趣相似” 的用户群体，将这些相似用户喜欢的物品推荐给目标用户。
- **步骤**：
  1. **计算用户相似度**：通过用户对物品的评分 / 行为数据，计算目标用户与其他用户的相似度（常用余弦相似度、皮尔逊相关系数）。
  2. **筛选相似用户**：选取与目标用户相似度最高的 N 个用户（邻居用户）。
  3. **生成推荐**：将邻居用户喜欢但目标用户未接触过的物品，按 “邻居的偏好程度 + 相似度权重” 排序后推荐。
- **示例**： 小明喜欢电影 A、B，小红喜欢 A、B、C，计算发现小明和小红相似度很高，因此将 C 推荐给小明。

![image-20250826175808736](images/image-20250826175808736.png)

![image-20250826175933731](images/image-20250826175933731.png)

![image-20250826175957842](images/image-20250826175957842.png)

![image-20250826180156449](images/image-20250826180156449.png)

![image-20250827111548820](images/image-20250827111548820.png)

![image-20250827111651163](images/image-20250827111651163.png)

![image-20250827111629903](images/image-20250827111629903.png)

![image-20250827111718001](images/image-20250827111718001.png)

![image-20250827110403212](images/image-20250827110403212.png)

~~~
用户表
商品表
浏览记录表
userid   gooids   score
1          1        80
2          1        90
1          2        80
goodsid = 浏览记录表.query.filter(userid=1).values('goodsid')
useridlist = 浏览记录表.query.filter(goodsid__in=goodsid).values('userid')
goodslist = 浏览记录表.query.filter(userid__in=useridlist).values('goodsid')
recommendlist = set(goodslist).difference(set(goodsid))
~~~

实现流程

1. 给定用户 ID，通过 “用户→用户” 索引，找到 top - k 相似用户。

2. 对于每个 top - k 相似用户，通过 “用户→物品” 索引，找到用户近期感兴趣的物品列表（last - n）。

3. 对于召回的 nk 个相似物品，用公式预估用户对每个物品的兴趣分数。

4. 返回分数最高的 100 个物品，作为召回结果。

   

   ~~~
   1.数据收集，在商品详情页获取到userid proid  score(0-1随机数)用pandas写入csv文件
   userid  proid  score  pandas写入csv文件
   2.计算用户相似度
       导入csv文件
       用户
       物品
       sklearn库
       
   3.获取用户列表，查询csv中的数据用户列表购买的商品有哪些，和用户已经购买过的取差集
   ~~~

代码实现

~~~python
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# --------------------------
# 1. 模拟数据 & 初始化  (首页，系统推荐3个商品，点击商品到详情页，pandas.to_csv(user.csv))
  
# --------------------------
# 模拟用户-物品交互数据：[用户ID, 物品ID, 交互时间, 评分]
user_item_data = [
    [101, 2001, "2025-08-20", 4.5],
    [101, 2003, "2025-08-22", 3.8],
    [102, 2002, "2025-08-21", 5.0],
    [103, 2001, "2025-08-23", 4.2],
    [103, 2003, "2025-08-24", 3.5],
    [104, 2002, "2025-08-22", 4.0],
    [104, 2004, "2025-08-23", 4.7],
]
#user_item_data = pandas.read_csv('user.csv')
df = pd.DataFrame(
    user_item_data,
    columns=["user_id", "item_id", "time", "rating"]
)

# --------------------------
# 2. 构建用户-物品评分矩阵
# --------------------------
users = df["user_id"].unique()
items = df["item_id"].unique()
# 初始化矩阵（行数=用户数，列数=物品数）
rating_matrix = np.zeros((len(users), len(items)))

# 填充矩阵：user_idx和item_idx为用户、物品在unique列表中的下标
for user_idx, user in enumerate(users):
    for item_idx, item in enumerate(items):
        # 提取评分（无交互则为0）
        rating = df[
            (df["user_id"] == user) & (df["item_id"] == item)
        ]["rating"].values
        rating_matrix[user_idx, item_idx] = rating[0] if len(rating) > 0 else 0

# --------------------------
# 3. 计算用户之间的相似度（余弦相似度）
# --------------------------
user_similarity = cosine_similarity(rating_matrix)

# 构建“用户→相似用户”索引：{用户ID: [(相似用户ID, 相似度得分), ...]}
k_similar_users = 2  # 取Top - 2相似用户
user_to_similar_users = {}
for user_idx, user in enumerate(users):
    similarity_scores = user_similarity[user_idx]
    # 排序：从高到低，取Top - k（跳过自身，下标0是自己）
    similar_user_indices = np.argsort(similarity_scores)[::-1][1: k_similar_users + 1]

    similar_users = [
        (users[idx], similarity_scores[idx])
        for idx in similar_user_indices
    ]
    user_to_similar_users[user] = similar_users

# --------------------------
# 4. 为目标用户生成推荐（基于相似用户的喜好）
# --------------------------
def recommend_for_user(user_id, top_n=3):
    """
    为指定用户推荐物品逻辑（基于用户协同过滤）：
    1. 找到与目标用户相似的用户
    2. 收集相似用户交互过、但目标用户未交互的物品
    3. 按“相似度加权评分”排序，生成推荐
    """
    # 1. 获取目标用户未交互的物品ID
    target_user_idx = np.where(users == user_id)[0][0]
    target_user_ratings = rating_matrix[target_user_idx]
    unrated_item_indices = np.where(target_user_ratings == 0)[0]
    unrated_items = items[unrated_item_indices]

    if not unrated_items.size:
        return []  # 目标用户已交互所有物品，无推荐

    # 2. 找到相似用户
    similar_users = user_to_similar_users.get(user_id, [])
    if not similar_users:
        return []  # 无相似用户，无法推荐

    # 3. 收集相似用户对未交互物品的评分，按相似度加权
    item_scores = {}
    for sim_user_id, sim_score in similar_users:
        sim_user_idx = np.where(users == sim_user_id)[0][0]
        sim_user_ratings = rating_matrix[sim_user_idx]

        for item_idx, item in enumerate(unrated_items):
            item_global_idx = np.where(items == item)[0][0]
            item_rating = sim_user_ratings[item_global_idx]
            if item_rating > 0:  # 相似用户对该物品有评分
                weighted_score = sim_score * item_rating
                if item not in item_scores or weighted_score > item_scores[item]:
                    item_scores[item] = weighted_score

    # 4. 按加权得分排序，取Top - N
    sorted_items = sorted(
        item_scores.items(),
        key=lambda x: x[1],
        reverse=False
    )[:top_n]

    return sorted_items

# 测试：为用户101推荐3个物品
print("=== 基于用户协同过滤为用户101推荐的物品 ===")
recommendations = recommend_for_user(101, top_n=3)
for item_id, score in recommendations:
    print(f"物品ID: {item_id}, 推荐得分: {score:.2f}")

 
  
~~~

agent

~~~python
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from langchain.tools import Tool
from langchain.llms import Tongyi  # 需确保已安装通义千问相关库
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.agents import initialize_agent, AgentType

# 全局变量存储中间结果
global_data = {
    "df": None,
    "users": None,
    "items": None,
    "rating_matrix": None,
    "user_similarity": None,
    "user_to_similar_users": None
}

# --------------------------
# 工具函数：四个处理节点
# --------------------------
def initialize_data(task):
    """初始化用户-物品交互数据"""
    # 模拟用户-物品交互数据
    user_item_data = [
        [101, 2001, "2025-08-20", 4.5],
        [101, 2003, "2025-08-22", 3.8],
        [102, 2002, "2025-08-21", 5.0],
        [103, 2001, "2025-08-23", 4.2],
        [103, 2003, "2025-08-24", 3.5],
        [104, 2002, "2025-08-22", 4.0],
        [104, 2004, "2025-08-23", 4.7],
    ]
    
    df = pd.DataFrame(
        user_item_data,
        columns=["user_id", "item_id", "time", "rating"]
    )
    
    # 存储到全局变量
    global_data["df"] = df
    global_data["users"] = df["user_id"].unique()
    global_data["items"] = df["item_id"].unique()
    
    return "T001"  # 返回任务ID

def build_user_item_index(task_id):
    """构建用户-物品评分矩阵"""
    if task_id != "T001":
        return "无效的任务ID，初始化数据失败"
    
    users = global_data["users"]
    items = global_data["items"]
    df = global_data["df"]
    
    # 初始化评分矩阵
    rating_matrix = np.zeros((len(users), len(items)))
    
    # 填充矩阵
    for user_idx, user in enumerate(users):
        for item_idx, item in enumerate(items):
            rating = df[
                (df["user_id"] == user) & (df["item_id"] == item)
            ]["rating"].values
            rating_matrix[user_idx, item_idx] = rating[0] if len(rating) > 0 else 0
    
    global_data["rating_matrix"] = rating_matrix
    return f"任务{task_id}：用户-物品评分矩阵构建完成，维度: {rating_matrix.shape}"

def build_user_similarity_index(task_id):
    """计算用户相似度并构建索引"""
    if task_id != "T001":
        return "无效的任务ID，初始化数据失败"
    
    # 获取评分矩阵
    rating_matrix = global_data["rating_matrix"]
    if rating_matrix is None:
        return "请先构建用户-物品评分矩阵"
    
    users = global_data["users"]
    
    # 计算余弦相似度
    user_similarity = cosine_similarity(rating_matrix)
    
    # 构建相似用户索引
    k_similar_users = 2
    user_to_similar_users = {}
    for user_idx, user in enumerate(users):
        similarity_scores = user_similarity[user_idx]
        # 排序并取Top-k相似用户（排除自身）
        similar_user_indices = np.argsort(similarity_scores)[::-1][1:k_similar_users+1]
        similar_users = [
            (users[idx], round(similarity_scores[idx], 4))
            for idx in similar_user_indices
        ]
        user_to_similar_users[user] = similar_users
    
    # 存储结果
    global_data["user_similarity"] = user_similarity
    global_data["user_to_similar_users"] = user_to_similar_users
    return f"任务{task_id}：用户相似度索引构建完成，共{len(users)}个用户"

def recommend_items(task):
    """为指定用户推荐物品"""
    task_id = task.get("task_id")
    user_id = task.get("user_id")
    top_n = task.get("top_n", 3)
    
    if task_id != "T001":
        return "无效的任务ID"
    
    # 获取必要的全局数据
    users = global_data["users"]
    items = global_data["items"]
    rating_matrix = global_data["rating_matrix"]
    user_to_similar_users = global_data["user_to_similar_users"]
    
    # 验证用户ID
    if user_id not in users:
        return f"用户{user_id}不存在"
    
    # 1. 找到目标用户未交互的物品
    target_user_idx = np.where(users == user_id)[0][0]
    target_user_ratings = rating_matrix[target_user_idx]
    unrated_item_indices = np.where(target_user_ratings == 0)[0]
    unrated_items = items[unrated_item_indices]
    
    if not unrated_items.size:
        return f"用户{user_id}已交互所有物品，无推荐内容"
    
    # 2. 获取相似用户
    similar_users = user_to_similar_users.get(user_id, [])
    if not similar_users:
        return f"未找到与用户{user_id}相似的用户"
    
    # 3. 计算加权推荐分数
    item_scores = {}
    for sim_user_id, sim_score in similar_users:
        sim_user_idx = np.where(users == sim_user_id)[0][0]
        sim_user_ratings = rating_matrix[sim_user_idx]
        
        for item in unrated_items:
            item_global_idx = np.where(items == item)[0][0]
            item_rating = sim_user_ratings[item_global_idx]
            if item_rating > 0:
                weighted_score = sim_score * item_rating
                if item not in item_scores:
                    item_scores[item] = 0
                item_scores[item] += weighted_score
    
    # 4. 排序并返回结果
    sorted_items = sorted(
        item_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:top_n]
    
    return f"为用户{user_id}推荐的物品: {[(item, round(score, 2)) for item, score in sorted_items]}"
   
  #第一步获取到三个景点，通过地图景点在哪个区，通过天气预报
 def checkmap():
    pass
 def check_weather():
    pass
  
 def search():
    #景点，天气
  	#提示词，
    #西山温泉
    #景点介绍rag
    pass

# --------------------------
# 创建工具列表
# --------------------------
tools = [
    Tool(
        name="initialize_data",
        func=initialize_data,
        description="初始化用户-物品交互数据，输入任意任务字典，输出任务ID"
    ),
    Tool(
        name="build_user_item_index",
        func=build_user_item_index,
        description="根据任务ID构建用户-物品评分矩阵，输入任务ID，输出构建结果"
    ),
    Tool(
        name="build_user_similarity_index",
        func=build_user_similarity_index,
        description="根据任务ID计算用户相似度并构建索引，输入任务ID，输出构建结果"
    ),
    Tool(
        name="recommend_items",
        func=recommend_items,
        description="为指定用户推荐物品，输入包含task_id、user_id和top_n的字典，输出推荐结果"
    )
]

# --------------------------
# 初始化Agent和运行
# --------------------------
if __name__ == "__main__":
    # 初始化LLM（使用通义千问）
    llm = Tongyi()  # 确保已正确配置DASHSCOPE_API_KEY环境变量
    
    # 创建提示词模板
    prompt_template = """
    你是一个基于用户协同过滤的推荐系统助手，负责按照以下流程处理推荐请求：
    
    1. 处理流程：
       - 第一步：必须调用initialize_data初始化用户-物品交互数据，获取任务ID
       - 第二步：使用build_user_item_index构建用户-物品评分矩阵
       - 第三步：调用build_user_similarity_index计算用户相似度索引
       - 第四步：使用recommend_items为指定用户生成推荐
    
    2. 工具说明：
       - initialize_data: 初始化数据，返回任务ID
       - build_user_item_index: 构建评分矩阵，输入任务ID
       - build_user_similarity_index: 构建用户相似度索引，输入任务ID
       - recommend_items: 生成推荐，输入格式为{"task_id": "xxx", "user_id": xxx, "top_n": x}
    
    3. 注意事项：
       - 必须按顺序调用工具，不能跳过步骤,不能冲突
       - 每次调用工具后需等待返回结果才能进行下一步
       - 最终推荐时用户ID使用101，推荐数量设置为3
    
    用户当前请求: 请为用户推荐合适的物品
    
    请根据上述规则处理请求，并输出最终推荐结果。
    """
    
    # 创建LLM Chain
    llm_chain = LLMChain(
        llm=llm,
        prompt=PromptTemplate(
            input_variables=[],
            template=prompt_template
        )
    )
    
    # 初始化Agent
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True  # 输出详细过程
    )
    
    # 运行Agent
    result = agent.run("请为用户101推荐3个合适的物品")
    print("\n最终推荐结果:", result)

~~~

#### 1. 基于物品的协同过滤（Item-based CF）

~~~
1.收集数据  {1:商品1，商品2，商品3，2：商品1，商品2，商品8}
2.物品索引  {商品1：商品2，商品3，商品7，商品3：商品9，商品10}

userid查询
glist = 记录表.query.filter(userid=1).values(goodsid)
商品1  商品3

商品2，商品3，商品7，商品9，商品10
~~~



- **原理**：计算物品之间的相似度，为用户推荐与其 “已喜欢物品” 相似的其他物品。
- **步骤**：
  1. **计算物品相似度**：通过用户对物品的交互数据（如共同被多少用户喜欢），计算物品之间的相似度。
  2. **筛选相似物品**：针对用户已喜欢的物品，找到最相似的 M 个物品。
  3. **生成推荐**：将这些相似物品按相似度排序后推荐给用户。
- **示例**： 很多用户同时喜欢电影 A 和电影 B（共同观看率高），则 A 和 B 相似度高。若用户看过 A，就推荐 B。

![image-20250826112638182](images/image-20250826112638182.png)

![image-20250826113301051](images/image-20250826113301051.png)

![image-20250826113335631](images/image-20250826113335631.png)

![image-20250826114726897](images/image-20250826114726897.png)



![image-20250826114756715](images/image-20250826114756715.png)

![image-20250826114828228](images/image-20250826114828228.png)

![image-20250826173445280](images/image-20250826173445280.png)

![image-20250826112814288](images/image-20250826112814288.png)

实现流程：

1.构建用户索引（离线）

2.构建物品索引（离线）

3.查询推荐返回

​	1.给定用户ID，通过“ 用户一物品”索引，找到用户近期感兴趣的物品列表 (last-n) 。
​	2.对于last-n列表中每个物品，通过“物品》物品”的索引，找到 top-k 相似物品。
​	3.对于取回的相似物品 (最多有 nk 个) ，用公式预估用户对物品的兴趣分数。
​	4.返回分数最高的100个物品，作为推荐结果。

代码实现

1.模拟数据 & 初始化

~~~python
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# --------------------------
# 1. 模拟数据 & 初始化
# --------------------------

user_item_data = [
    [101, 2001, "2025-08-20", 4.5],
    [101, 2003, "2025-08-22", 3.8],
    [102, 2002, "2025-08-21", 5.0],
    [103, 2001, "2025-08-23", 4.2],
    [103, 2003, "2025-08-24", 3.5],
]

df = pd.DataFrame(
    user_item_data, 
    columns=["user_id", "item_id", "time", "rating"]
)
~~~

2.构建用户→物品索引（带评分）

~~~
# 101
#    user_id  item_id        time  rating
# 0      101     2001  2025-08-20     4.5
# 1      101     2003  2025-08-22     3.8
# 102
#    user_id  item_id        time  rating
# 2      102     2002  2025-08-21     5.0
# 103
#    user_id  item_id        time  rating
# 3      103     2001  2025-08-23     4.2
# 4      103     2003  2025-08-24     3.5


#{101: [(2003, 3.8, '2025-08-22'), (2001, 4.5, '2025-08-20')], 102: [(2002, 5.0, '2025-08-21')], 103: [(2003, 3.5, '2025-08-24'), (2001, 4.2, '2025-08-23')]}

~~~

~~~python
# --------------------------
# 2. 构建用户→物品索引（带评分）
# --------------------------
user_to_items = {}
for user, group in df.groupby("user_id"):
    sorted_group = group.sort_values("time", ascending=False)
    item_info = list(zip(
        sorted_group["item_id"], 
        sorted_group["rating"], 
        sorted_group["time"]
    ))
    user_to_items[user] = item_info

# 额外构建用户已评价物品的集合索引，方便快速查询
user_rated_items = {
    user: {item_id for item_id, _, _ in items} 
    for user, items in user_to_items.items()
}
~~~

3. 构建物品→物品索引（带相似度得分）

   ~~~python
   
   users = df["user_id"].unique()
   items = df["item_id"].unique()
   rating_matrix = np.zeros((len(users), len(items)))
   
   for user_idx, user in enumerate(users):
       for item_idx, item in enumerate(items):
           rating = df[
               (df["user_id"] == user) & (df["item_id"] == item)
           ]["rating"].values
           rating_matrix[user_idx, item_idx] = rating[0] if len(rating) > 0 else 0
   
   item_similarity = cosine_similarity(rating_matrix.T)
   
   k_similar = 2  # 取Top-2相似物品
   item_to_similar = {}
   for item_idx, item in enumerate(items):
       similarity_scores = item_similarity[item_idx]
       similar_indices = np.argsort(similarity_scores)[::-1][1: k_similar+1]
       similar_items = [
           (items[idx], similarity_scores[idx]) 
           for idx in similar_indices
       ]
       item_to_similar[item] = similar_items
   
   ~~~

   rating_matrix.T：对评分矩阵进行转置操作
   原始rating_matrix的形状是 (用户数, 物品数)（行 = 用户，列 = 物品）
   转置后形状变为 (物品数, 用户数)（行 = 物品，列 = 用户），每个物品对应一行，记录所有用户对它的评分
   cosine_similarity()：计算余弦相似度
   这是sklearn库中的函数（from sklearn.metrics.pairwise import cosine_similarity）
   作用：计算输入矩阵中每两行之间的余弦相似度（取值范围 [-1, 1]，越接近 1 表示越相似）

   ~~~
   用户：[101 102 103]
   物品：[2001 2003 2002]
   [[0. 0. 0.]
    [0. 0. 0.]
    [0. 0. 0.]]
    
   
    
    [[4.5 3.8 0. ] 一号用户对多个物品的评分
    [0.  0.  5. ] 2号用户。。
    [4.2 3.5 0. ]]
    行列转换
    [[4.5 0.  4.2]
    [3.8 0.  3.5]
    [0.  5.  0. ]]
   ~~~

5.为用户推荐物品

~~~python
def recommend_for_user(user_id, top_n=3):
    """
    为指定用户推荐物品逻辑：
    1. 先取用户近期交互过的物品
    2. 对每个交互物品，找相似物品
    3. 过滤掉用户已评价过的物品
    4. 去重、按相似度排序，取Top-N推荐
    """
    # 1. 获取用户近期交互物品（带评分）
    user_interactions = user_to_items.get(user_id, [])
    if not user_interactions:
        return []  # 无交互则无推荐
    
    # 获取用户已评价过的物品集合，用于过滤
    rated_items = user_rated_items.get(user_id, set())
    
    # 2. 收集所有相似物品（带相似度得分）
    candidate_items = {}
    for item_id, rating, _ in user_interactions:
        # 从物品→物品索引找相似物品
        similar_items = item_to_similar.get(item_id, [])
        for sim_item_id, sim_score in similar_items:
            # 过滤掉用户已经评价过的物品
            if sim_item_id in rated_items:
                continue
                
            # 简单加权：相似度 × 用户对原物品的评分
            weighted_score = sim_score * rating  
            # 去重：取最高得分
            if sim_item_id not in candidate_items or weighted_score > candidate_items[sim_item_id]:
                candidate_items[sim_item_id] = weighted_score
    
    # 3. 按加权得分排序，取Top-N
    sorted_candidates = sorted(
        candidate_items.items(), 
        key=lambda x: x[1], 
        reverse=True
    )[:top_n]
    
    return sorted_candidates
~~~

~~~
[(2003, 3.8, '2025-08-22'), (2001, 4.5, '2025-08-20')]
{2001: 3.7999171440414257, 2002: 0.0, 2003: 4.499901881101688}
~~~



~~~python
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# --------------------------
# 1. 模拟数据 & 初始化
# --------------------------

user_item_data = [
    [101, 2001, "2025-08-20", 4.5],
    [101, 2003, "2025-08-22", 3.8],
    [102, 2002, "2025-08-21", 5.0],
    [103, 2001, "2025-08-23", 4.2],
    [103, 2003, "2025-08-24", 3.5],
]
df = pd.DataFrame(
    user_item_data, 
    columns=["user_id", "item_id", "time", "rating"]
)

# --------------------------
# 2. 构建用户→物品索引（带评分）
# --------------------------
user_to_items = {}
for user, group in df.groupby("user_id"):
    sorted_group = group.sort_values("time", ascending=False)
    item_info = list(zip(
        sorted_group["item_id"], 
        sorted_group["rating"], 
        sorted_group["time"]
    ))
    user_to_items[user] = item_info

# 额外构建用户已评价物品的集合索引，方便快速查询
user_rated_items = {
    user: {item_id for item_id, _, _ in items} 
    for user, items in user_to_items.items()
}

# --------------------------
# 3. 构建物品→物品索引（带相似度得分）
# --------------------------
users = df["user_id"].unique()
items = df["item_id"].unique()
rating_matrix = np.zeros((len(users), len(items)))

for user_idx, user in enumerate(users):
    for item_idx, item in enumerate(items):
        rating = df[
            (df["user_id"] == user) & (df["item_id"] == item)
        ]["rating"].values
        rating_matrix[user_idx, item_idx] = rating[0] if len(rating) > 0 else 0

item_similarity = cosine_similarity(rating_matrix.T)

k_similar = 2  # 取Top-2相似物品
item_to_similar = {}
for item_idx, item in enumerate(items):
    similarity_scores = item_similarity[item_idx]
    similar_indices = np.argsort(similarity_scores)[::-1][1: k_similar+1]
    similar_items = [
        (items[idx], similarity_scores[idx]) 
        for idx in similar_indices
    ]
    item_to_similar[item] = similar_items

# --------------------------
# 4. 为用户推荐物品（优化版）
# --------------------------
def recommend_for_user(user_id, top_n=3):
    """
    为指定用户推荐物品逻辑：
    1. 先取用户近期交互过的物品
    2. 对每个交互物品，找相似物品
    3. 过滤掉用户已评价过的物品
    4. 去重、按相似度排序，取Top-N推荐
    """
    # 1. 获取用户近期交互物品（带评分）
    user_interactions = user_to_items.get(user_id, [])
    if not user_interactions:
        return []  # 无交互则无推荐
    
    # 获取用户已评价过的物品集合，用于过滤
    rated_items = user_rated_items.get(user_id, set())
    
    # 2. 收集所有相似物品（带相似度得分）
    candidate_items = {}
    for item_id, rating, _ in user_interactions:
        # 从物品→物品索引找相似物品
        similar_items = item_to_similar.get(item_id, [])
        for sim_item_id, sim_score in similar_items:
            # 过滤掉用户已经评价过的物品
            if sim_item_id in rated_items:
                continue
                
            # 简单加权：相似度 × 用户对原物品的评分
            weighted_score = sim_score * rating  
            # 去重：取最高得分
            if sim_item_id not in candidate_items or weighted_score > candidate_items[sim_item_id]:
                candidate_items[sim_item_id] = weighted_score
    
    # 3. 按加权得分排序，取Top-N
    sorted_candidates = sorted(
        candidate_items.items(), 
        key=lambda x: x[1], 
        reverse=True
    )[:top_n]
    
    return sorted_candidates

# 测试：为用户101推荐物品
print("=== 为用户101推荐的物品 ===")
print(f"用户101已评价过的物品: {user_rated_items.get(101, set())}")
recommendations = recommend_for_user(101, top_n=2)
for item_id, score in recommendations:
    print(f"物品ID: {item_id}, 推荐得分: {score:.2f}")

~~~

作业

~~~
1.首页商品 评价，进入评价页面，输入内容，写个提示词给输入的内容打分0-10。
userid  goodsid  score  Time用pandas写和csv文件用收集数据
2.celery写一个定时任务，每分钟执行一次
    读取csv，构造用户-物品索引存入redis
    构造用户-用户索引存入redis
    
3.首页推荐 用户-物品，  用户-用户索引，相似度最高的用户，用户-物品，差集
4.在首页显示
~~~





