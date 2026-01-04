### 一、NumPy 基础

#### 1. 什么是 NumPy
NumPy（Numerical Python）是 Python 中用于科学计算的基础库。它提供了高性能的多维数组对象（`ndarray`）以及对这些数组进行操作的工具。简单来说，NumPy 可以帮助我们更高效地处理大量的数值数据。

#### 2. 安装 NumPy
如果你使用的是 Anaconda 环境，NumPy 通常已经预装好了。如果没有，可以使用以下命令进行安装：
```bash
pip install numpy
```

#### 3. 创建 NumPy 数组
```python
import numpy as np

# 创建一维数组
arr1 = np.array([1, 2, 3, 4, 5])
print("一维数组:", arr1)

# 创建二维数组
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print("二维数组:\n", arr2)

# 使用 arange 函数创建数组
arr3 = np.arange(0, 10, 2)  # 从 0 到 10（不包括 10），步长为 2
print("使用 arange 创建的数组:", arr3)

# 使用 linspace 函数创建数组
arr4 = np.linspace(0, 10, 5)  # 在 0 到 10 之间均匀取 5 个数
print("使用 linspace 创建的数组:", arr4)
```

#### 4. 数组的基本属性
```python
import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

# 数组的形状
print("数组形状:", arr.shape)  # 输出 (2, 3)，表示 2 行 3 列

# 数组的维度
print("数组维度:", arr.ndim)  # 输出 2，表示二维数组

# 数组的元素类型
print("数组元素类型:", arr.dtype)  # 输出 int64，表示元素类型为 64 位整数

# 数组的元素个数
print("数组元素个数:", arr.size)  # 输出 6
```

#### 5. 数组的索引和切片
```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

# 索引访问
print("第一个元素:", arr[0])  # 输出 1

# 切片访问
print("前三个元素:", arr[:3])  # 输出 [1 2 3]

arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# 访问单个元素
print("第二行第三列的元素:", arr2[1, 2])  # 输出 6

# 访问整行
print("第二行:", arr2[1])  # 输出 [4 5 6]

# 访问整列
print("第三列:", arr2[:, 2])  # 输出 [3 6 9]

# 切片访问子数组
print("前两行前两列的子数组:\n", arr2[:2, :2])
```

#### 6. 数组的运算
```python
import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

# 加法
print("数组加法:", arr1 + arr2)  # 输出 [5 7 9]

# 乘法
print("数组乘法:", arr1 * arr2)  # 输出 [4 10 18]

# 矩阵乘法
arr3 = np.array([[1, 2], [3, 4]])
arr4 = np.array([[5, 6], [7, 8]])
print("矩阵乘法:\n", np.dot(arr3, arr4))
```

#### 7.numpy案例

班级学生的多科成绩数据，使用 NumPy 进行统计分析，如计算平均分、排名、及格率等

~~~python
import numpy as np

# 生成模拟数据：30名学生，4门课程（语文、数学、英语、科学）
scores = np.random.randint(40, 100, size=(30, 4))  # 随机生成40-100分的成绩
subjects = ['语文', '数学', '英语', '科学']

# 1. 计算各科目平均分
subject_avg = np.mean(scores, axis=0)  # 按列（科目）求平均
print("各科目平均分：", np.round(subject_avg, 1))  # 保留一位小数

# 2. 计算每个学生的总分并排名
total_scores = np.sum(scores, axis=1)  # 按行（学生）求和
rank = np.argsort(-total_scores) + 1  # 降序排序，+1转为从1开始的排名

# 3. 统计各科目及格率（≥60分）
pass_rate = np.mean(scores >= 60, axis=0) * 100
print("\n各科目及格率：", np.round(pass_rate, 1), "%")

# 4. 找出数学成绩前3名的学生
math_scores = scores[:, 1]  # 提取数学成绩（第2列）
top3_indices = np.argsort(-math_scores)[:3]  # 降序取前3名索引
print("\n数学成绩前三名学生索引：", top3_indices + 1)  # 学生编号从1开始
~~~

对数据进行标准化处理，将数据转换为均值为 0、标准差为 1 的分布，使得不同特征在模型训练中具有相同的重要性.

**数据归一化**：将数据映射到 [0, 1] 区间，对于一些需要将数据限制在特定范围的模型或算法很有帮助。例如，在情感分析中，对文本特征进行归一化处理后再输入模型。

~~~python
import numpy as np
from sklearn.preprocessing import StandardScaler

# 假设data是学生学习数据的数组
data = np.array([[10, 85, 90], [5, 70, 80], [8, 80, 85]])
scaler = StandardScaler()
data_scaled = scaler.fit_transform(data)
print(data_scaled)
data = np.array([1, 5, 3, 8, 2])
min_val = np.min(data)
max_val = np.max(data)
normalized_data = (data - min_val) / (max_val - min_val)
print(normalized_data)
~~~

#### **问题场景**

假设一个在线教育模型需要同时处理以下两类特征：

- **学习时长**：取值范围为 0~100 小时（数值较大）
- **答题正确率**：取值范围为 0~1（数值较小）

若直接输入模型，数值较大的特征（如学习时长）会主导损失函数的梯度计算，导致模型更关注该特征的优化，而忽略数值较小的特征（如正确率）。

#### **标准化的作用**

通过标准化，所有特征被压缩到**相同的尺度范围**（均值 0，标准差 1），消除了数值大小对模型的 “干扰”，确保每个特征对模型的贡献权重仅由其**内在相关性**决定，而非数值尺度。

#### 加速梯度下降算法的收敛速度

#### **原理分析**

在使用梯度下降训练模型（如线性回归、神经网络）时，损失函数的形状会因特征尺度不同而 “畸形”。例如：

- 未标准化时，损失函数可能呈现 “狭长山谷” 状，梯度方向震荡明显，需多次迭代才能收敛。

- 标准化后，损失函数更接近 “圆形”，梯度方向更直接指向最优解，大幅减少迭代次数。

  

### 二、Pandas 基础

#### 1. 什么是 Pandas
Pandas 是基于 NumPy 构建的，用于数据处理和分析的 Python 库。它提供了两种主要的数据结构：`Series`（一维带标签数组）和 `DataFrame`（二维表格型数据结构），可以让我们更方便地处理和分析带有标签的数据。

#### 2. 安装 Pandas
如果你使用 Anaconda，Pandas 通常已预装。若没有，使用以下命令安装：
```bash
pip install pandas
```

#### 3. 创建 Pandas 的 `Series`
```python
import pandas as pd

# 创建 Series
data = [10, 20, 30, 40, 50]
s = pd.Series(data)
print("简单 Series:\n", s)

# 创建带有自定义索引的 Series
index = ['a', 'b', 'c', 'd', 'e']
s2 = pd.Series(data, index=index)
print("带有自定义索引的 Series:\n", s2)
```

#### 4. 创建 Pandas 的 `DataFrame`
```python
import pandas as pd

# 使用字典创建 DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'London', 'Paris']
}
df = pd.DataFrame(data)
print("使用字典创建的 DataFrame:\n", df)

# 使用列表的列表创建 DataFrame
data2 = [['Alice', 25, 'New York'], ['Bob', 30, 'London'], ['Charlie', 35, 'Paris']]
columns = ['Name', 'Age', 'City']
df2 = pd.DataFrame(data2, columns=columns)
print("使用列表的列表创建的 DataFrame:\n", df2)
```

#### 5. `DataFrame` 的基本操作
```python
import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'London', 'Paris']
}
df = pd.DataFrame(data)

# 查看数据基本信息
print("数据基本信息：")
df.info()

# 查看数据集行数和列数
rows, columns = df.shape

if rows < 10:
    # 行数少于 10 查看全量数据信息
    print("数据全部内容信息：")
    print(df.to_csv(sep='\t', na_rep='nan'))
else:
    # 行数多于 10 查看数据前几行信息
    print("数据前几行内容信息：")
    print(df.head().to_csv(sep='\t', na_rep='nan'))

# 选择列
print("选择 Age 列:\n", df['Age'])

# 选择行
print("选择第二行:\n", df.loc[1])

# 条件筛选
print("筛选年龄大于 28 的行:\n", df[df['Age'] > 28])
```

#### 6. 数据读取和写入
```python
import pandas as pd

# 读取 CSV 文件
# 假设当前目录下有一个名为 data.csv 的文件
df = pd.read_csv('data.csv')
print("读取的 CSV 文件内容:\n", df)

# 写入 CSV 文件
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'London', 'Paris']
}
df = pd.DataFrame(data)
df.to_csv('output.csv', index=False)
```

#### 7.应用场景

- **课程学习记录分析**：平台会记录学生学习每门课程的起止时间、学习时长、章节完成情况、作业提交次数等数据。利用 Pandas 可以对这些数据进行分析，计算出每个学生的平均学习进度、学习效率，以及不同课程的学习难度分布等。例如，通过计算学生在每门课程上的学习时长和完成作业的准确率，来评估学生对该课程的掌握程度，为教师调整教学策略提供依据。参与分析的学生总数，平均每生学习课程数，平均每生总学习时长，整体课程通过率，学习效率最高的10名学生，课程难度与学习情况统计，关键指标相关性分析（综合得分），基于课程难度和通过率生成建议，高难度低通过率课程进行优化，低难度高通过率课程增加挑战，高效率学生分享经验，学习时长与综合得分高度正相关，建议鼓励学生增加有效学习时间，作业提交次数与综合得分显著正相关，建议加强作业管理。

- ~~~python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  import seaborn as sns
  from datetime import datetime
  
  # 设置中文显示
  plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
  plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题
  
  # ----------------------------
  # 1. 数据加载与预处理
  # ----------------------------
  def load_and_preprocess_data(file_path=None):
      """加载并预处理学习记录数据"""
      if file_path:
          # 从指定CSV文件路径读取数据
          df = pd.read_csv(file_path)
          # 将"开始时间"和"结束时间"列转换为日期时间类型
          df['开始时间'] = pd.to_datetime(df['开始时间'])
          df['结束时间'] = pd.to_datetime(df['结束时间'])
      else:
          # 若未提供文件路径，生成模拟测试数据
          df = generate_sample_data()
      
      # 若数据中没有"学习时长(小时)"列，则计算该列
      if '学习时长(小时)' not in df.columns:
          # 通过结束时间与开始时间的时间差计算学习时长（转换为小时）
          df['学习时长(小时)'] = (df['结束时间'] - df['开始时间']).dt.total_seconds() / 3600
      
      # 计算学习效率（章节完成率除以学习时长）
      df['学习效率'] = df['章节完成率(%)'] / df['学习时长(小时)']
      
      # 计算综合得分（加权平均：章节完成率40% + 作业准确率40% + 作业提交次数20%）
      df['综合得分'] = round(
          0.4 * df['章节完成率(%)'] +        # 章节完成率占40%
          0.4 * df['作业准确率(%)'] +        # 作业准确率占40%
          0.2 * (                          # 作业提交次数标准化后占20%
              df['作业提交次数'] /           # 提交次数除以该列最大值（归一化到0-1）
              df['作业提交次数'].max() * 100  # 转换为百分制
          ), 1)                              # 结果保留1位小数
      
      # 标记是否通过课程（综合得分≥60分为通过）
      df['是否通过'] = df['综合得分'] >= 60
      
      return df  # 返回预处理后的DataFrame
  
  def generate_sample_data():
      """生成模拟数据（用于测试，确保随机结果可复现）"""
      np.random.seed(42)  # 设置随机种子，确保每次生成数据一致
      n_students = 100     # 学生数量
      n_courses = 5        # 课程数量
      
      students = [f"学生{i+1}" for i in range(n_students)]  # 生成学生ID列表
      courses = [f"课程{i+1}" for i in range(n_courses)]    # 生成课程ID列表
      
      # 预设各课程的难度系数（0.3-0.9，数值越大表示课程越难）
      course_difficulty = {
          "课程1": 0.4, "课程2": 0.6, "课程3": 0.8, 
          "课程4": 0.5, "课程5": 0.7
      }
      
      records = []  # 存储所有学习记录的列表
      
      for student in students:  # 遍历每个学生
          for course in courses:  # 遍历每门课程
              # 生成随机学习开始时间（当前时间前0-90天内的随机日期）
              start_date = datetime.now() - pd.Timedelta(days=np.random.randint(0, 90))
              # 生成随机学习时长（5-40小时内的随机整数小时）
              end_date = start_date + pd.Timedelta(hours=np.random.randint(5, 40))
              
              # 计算实际学习时长（精确到0.1小时）
              study_hours = round((end_date - start_date).total_seconds() / 3600, 1)
              
              # 生成章节完成率（基于正态分布，受学习时长和课程难度影响）
              completion_rate = min(100, round(np.random.normal(
                  75 + 1.5 * study_hours - 30 * course_difficulty[course], 15)))
              completion_rate = max(20, completion_rate)  # 确保完成率不低于20%
              
              # 生成作业提交次数（基于正态分布，至少提交1次）
              assignments_submitted = max(1, int(np.random.normal(5, 1.5)))
              
              # 生成作业准确率（基于正态分布，受学习时长和课程难度影响）
              assignment_accuracy = min(100, round(np.random.normal(
                  65 + 1.2 * study_hours - 25 * course_difficulty[course], 15)))
              assignment_accuracy = max(0, assignment_accuracy)  # 确保准确率不低于0%
              
              # 将每条记录添加到列表中
              records.append({
                  '学生ID': student,
                  '课程ID': course,
                  '开始时间': start_date,
                  '结束时间': end_date,
                  '学习时长(小时)': study_hours,
                  '章节完成率(%)': completion_rate,
                  '作业提交次数': assignments_submitted,
                  '作业准确率(%)': assignment_accuracy,
                  '课程难度': course_difficulty[course]
              })
      
      return pd.DataFrame(records)  # 将记录列表转换为DataFrame返回
  
  # ----------------------------
  # 2. 学习记录分析
  # ----------------------------
  def analyze_student_learning(df):
      """分析学生学习情况"""
      # 按学生ID分组，计算各项指标的统计值
      student_stats = df.groupby('学生ID').agg({
          '学习时长(小时)': ['sum', 'mean', 'count'],  # 总时长、平均时长、学习课程数
          '章节完成率(%)': 'mean',                  # 平均完成率
          '作业准确率(%)': 'mean',                  # 平均准确率
          '综合得分': 'mean',                        # 平均综合得分
          '学习效率': 'mean',                        # 平均学习效率
          '是否通过': 'mean'                         # 课程通过率（均值为通过比例）
      }).round(2)  # 结果保留2位小数
      
      # 重命名列名，使输出更易读
      student_stats.columns = [
          '总学习时长', '平均单次学习时长', '学习课程数', 
          '平均章节完成率', '平均作业准确率', 
          '平均综合得分', '平均学习效率', '课程通过率'
      ]
      
      # 按平均学习效率降序排序，取前10名学生
      top_students = student_stats.sort_values('平均学习效率', ascending=False).head(10)
      
      return student_stats, top_students  # 返回学生统计数据和高效学生列表
  
  def analyze_course_difficulty(df):
      """分析课程难度分布"""
      # 计算每门课程的统计指标
      course_stats = df.groupby('课程ID').agg({
          '学习时长(小时)': ['mean', 'min', 'max'],
          '章节完成率(%)': ['mean', 'min', 'max'],
          '作业准确率(%)': ['mean', 'min', 'max'],
          '综合得分': ['mean', 'std', 'count'],
          '是否通过': 'mean',
          '课程难度': 'first'  # 课程难度对每门课程是固定值
      }).round(2)
      
      # 重命名列
      course_stats.columns = [
          '平均学习时长', '最短学习时长', '最长学习时长', 
          '平均完成率', '最低完成率', '最高完成率',
          '平均准确率', '最低准确率', '最高准确率',
          '平均得分', '得分标准差', '参与人数', '通过率', '课程难度'
      ]
      
      # 按课程难度排序
      course_stats = course_stats.sort_values('课程难度', ascending=False)
      
      return course_stats
  
  def analyze_correlations(df):
      """分析各指标间的相关性"""
      # 选择需要分析的列
      corr_columns = [
          '学习时长(小时)', '章节完成率(%)', '作业提交次数', 
          '作业准确率(%)', '综合得分', '课程难度'
      ]
      
      # 计算相关系数矩阵
      correlation = df[corr_columns].corr().round(2)
      
      return correlation
  
  # ----------------------------
  # 3. 可视化分析结果
  # ----------------------------
  def visualize_analysis(df, student_stats, course_stats, correlation):
      """可视化分析结果"""
      plt.figure(figsize=(16, 12))
      
      # 1. 课程平均得分对比
      plt.subplot(2, 2, 1)
      sns.barplot(x=course_stats.index, y=course_stats['平均得分'], palette='viridis')
      plt.title('各课程平均得分对比')
      plt.xlabel('课程ID')
      plt.ylabel('平均得分')
      plt.ylim(0, 100)
      
      # 为每个柱子添加数值标签
      for i, v in enumerate(course_stats['平均得分']):
          plt.text(i, v + 1, f"{v:.1f}", ha='center')
      
      # 2. 学习时长与综合得分散点图
      plt.subplot(2, 2, 2)
      sns.scatterplot(x='学习时长(小时)', y='综合得分', hue='课程ID', size='章节完成率(%)', 
                      sizes=(50, 200), alpha=0.7, data=df)
      plt.title('学习时长与综合得分关系')
      plt.xlabel('学习时长(小时)')
      plt.ylabel('综合得分')
      
      # 3. 课程难度与平均完成率关系
      plt.subplot(2, 2, 3)
      sns.regplot(x='课程难度', y='平均完成率', data=course_stats.reset_index())
      plt.title('课程难度与平均完成率关系')
      plt.xlabel('课程难度')
      plt.ylabel('平均完成率(%)')
      
      # 添加趋势线方程和R²值
      slope, intercept = np.polyfit(course_stats['课程难度'], course_stats['平均完成率'], 1)
      plt.annotate(f'y = {slope:.2f}x + {intercept:.2f}\nR² = {course_stats.corr().loc["课程难度", "平均完成率"]**2:.2f}',
                  xy=(0.05, 0.95), xycoords='axes fraction', ha='left', va='top')
      
      # 4. 各指标相关性热图
      plt.subplot(2, 2, 4)
      mask = np.triu(np.ones_like(correlation, dtype=bool))
      sns.heatmap(correlation, mask=mask, annot=True, fmt=".2f", 
                  cmap='coolwarm', square=True, linewidths=.5)
      plt.title('各指标相关性热图')
      
      plt.tight_layout()
      plt.savefig('学习记录分析报告.png', dpi=300, bbox_inches='tight')
      plt.show()
  
  # ----------------------------
  # 4. 生成分析报告
  # ----------------------------
  def generate_report(df, student_stats, course_stats, correlation):
      """生成分析报告"""
      print("\n===== 课程学习记录分析报告 =====")
      
      print("\n一、学生学习情况统计：")
      print(f"参与分析的学生总数：{len(student_stats)}")
      print(f"平均每生学习课程数：{student_stats['学习课程数'].mean():.1f}门")
      print(f"平均每生总学习时长：{student_stats['总学习时长'].mean():.1f}小时")
      print(f"整体课程通过率：{student_stats['课程通过率'].mean()*100:.1f}%")
      
      print("\n二、学习效率最高的10名学生：")
      print(student_stats.sort_values('平均学习效率', ascending=False).head(10))
      
      print("\n三、课程难度与学习情况统计：")
      print(course_stats)
      
      print("\n四、关键指标相关性分析：")
      print(correlation[['综合得分']].sort_values(by='综合得分', ascending=False).drop('综合得分'))
      
      print("\n五、教学策略建议：")
      # 基于课程难度和通过率生成建议
      difficult_courses = course_stats[(course_stats['课程难度'] > 0.7) & (course_stats['通过率'] < 0.7)].index.tolist()
      if difficult_courses:
          print(f"- 建议对以下高难度低通过率课程进行优化：{', '.join(difficult_courses)}")
      
      easy_courses = course_stats[(course_stats['课程难度'] < 0.5) & (course_stats['通过率'] > 0.9)].index.tolist()
      if easy_courses:
          print(f"- 建议对以下低难度高通过率课程增加挑战：{', '.join(easy_courses)}")
      
      # 基于学习效率生成建议
      high_efficiency_students = student_stats[student_stats['平均学习效率'] > student_stats['平均学习效率'].quantile(0.9)].index.tolist()
      if high_efficiency_students:
          print(f"- 可邀请以下高效率学生分享经验：{', '.join(high_efficiency_students[:5])}")
      
      # 基于相关性生成建议
      if correlation.loc['学习时长(小时)', '综合得分'] > 0.6:
          print("- 学习时长与综合得分高度正相关，建议鼓励学生增加有效学习时间。")
      
      if correlation.loc['作业提交次数', '综合得分'] > 0.5:
          print("- 作业提交次数与综合得分显著正相关，建议加强作业管理。")
  
  # ----------------------------
  # 5. 主程序
  # ----------------------------
  def main():
      # 加载并预处理数据
      # 若需从CSV读取数据，请取消下一行注释并提供文件路径
      # df = load_and_preprocess_data("学习记录.csv")
      df = load_and_preprocess_data()
      
      # 分析学生学习情况
      student_stats, top_students = analyze_student_learning(df)
      
      # 分析课程难度
      course_stats = analyze_course_difficulty(df)
      
      # 分析相关性
      correlation = analyze_correlations(df)
      
      # 可视化分析结果
      visualize_analysis(df, student_stats, course_stats, correlation)
      
      # 生成分析报告
      generate_report(df, student_stats, course_stats, correlation)
  
  if __name__ == "__main__":
      main()
  ~~~

  

### 三、Matplotlib

------

#### 16.3.1 什么是Matplotlib

![matplotlib](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/matplotlib图标.png)

- 是专门用于开发2D图表(包括3D图表)

- 以渐进、交互式方式实现数据可视化

#### 16.3.2 为什么要学习Matplotlib

可视化是在整个数据挖掘的关键辅助工具，可以清晰的理解数据，从而调整我们的分析方法。

- 能将数据进行可视化,更直观的呈现
- 使数据更加客观、更具说服力

例如下面两个图为数字展示和图形展示：

![star](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/star.png)

#### 16.3.3 实现一个简单的Matplotlib画图 — 以折线图为例

1 pyplot模块

matplotlib.pytplot包含了一系列类似于matlab的画图函数。

```python
import matplotlib.pyplot as plt
```

2 图形绘制流程

- 1.创建画布 -- plt.figure()

```python
plt.figure(figsize=(), dpi=)
figsize:指定图的长宽
      dpi:图像的清晰度
      返回fig对象
```

- 2.绘制图像 -- plt.plot(x, y)

```
以折线图为例
```

- 3.显示图像 -- plt.show()

3 折线图绘制与显示

**举例：展现上海一周的天气,比如从星期一到星期日的天气温度如下**

```python
import matplotlib.pyplot as plt

# 1.创建画布
plt.figure(figsize=(10, 10), dpi=100)

# 2.绘制折线图
plt.plot([1, 2, 3, 4, 5, 6 ,7], [17,17,18,15,11,11,13])

# 3.显示图像
plt.show()
```

![折线图](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/折线图举例.png)

#### 16.4.1 常见图形种类及意义

------

- **折线图**：以折线的上升或下降来表示统计数量的增减变化的统计图

**特点：能够显示数据的变化趋势，反映事物的变化情况。(变化)**

api：plt.plot(x, y)

![img](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/折线图意义.png)

------

- **散点图：**用两组数据构成多个坐标点，考察坐标点的分布,判断两变量之间是否存在某种关联或总结坐标点的分布模式。

  **特点：判断变量之间是否存在数量关联趋势,展示离群点(分布规律)**

  api：plt.scatter(x, y)

  ![img](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/散点图意义.png)

  ------

- **柱状图：**排列在工作表的列或行中的数据可以绘制到柱状图中。

  **特点：绘制连离散的数据,能够一眼看出各个数据的大小,比较数据之间的差别。(统计/对比)**

  api：plt.bar(x, width, align='center', **kwargs)

```
Parameters:    
x : 需要传递的数据

width : 柱状图的宽度

align : 每个柱状图的位置对齐方式
    {‘center’, ‘edge’}, optional, default: ‘center’

**kwargs :
color:选择柱状图的颜色
```

![img](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/柱状图意义.png)

------

- **直方图：**由一系列高度不等的纵向条纹或线段表示数据分布的情况。 一般用横轴表示数据范围，纵轴表示分布情况。

  **特点：绘制连续性的数据展示一组或者多组数据的分布状况(统计)**

  api：matplotlib.pyplot.hist(x, bins=None)

```
Parameters:    
x : 需要传递的数据
bins : 组数
```

![img](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/直方图意义.png)

------

- **饼图：**用于表示不同分类的占比情况，通过弧度大小来对比各种分类。

  **特点：分类数据的占比情况(占比)**

  api：plt.pie(x, labels=,autopct=,colors)

```
Parameters:  
x:数量，自动算百分比,x即每个扇形的占比的序列或数组
labels:每部分名称
autopct:占比显示指定%1.2f%%,通过设置autopct参数来控制圆环图上显示的数字精度和格式
colors:每部分颜色
wedgeprops:通过设置wedgeprops的width参数来控制圆环的宽度
explode:如果不是None，则是一个len(x)长度的数组，指定每一块的突出程度；突出显示，设置每一块分割出来的间隙大小
```

![img](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/饼图意义.png)

```
import matplotlib.pyplot as plt
# 数据，总和为100%
x=[1,1,2,2,5]
# 显示文字
label = ['饼图1','饼图2','饼图3','饼图4','饼图5']
# 是否分离
exp = [0,0,0,0,0.1]
#创建画布
plt.figure(figsize=(20,8),dpi=100)
# 绘制饼图，x为数据，labels显示名称，autopct显示精度，wedgeprops 显示宽度，explode是否分离
plt.pie(x,labels=label,autopct="%1.1f%%",wedgeprops=dict(width=1),explode=exp)
# 显示为圆（避免比例压缩为椭圆）
plt.axis("equal")
# 展示图像
plt.show()
```

#### 16.4.2 散点图绘制

需求：探究房屋面积和房屋价格的关系

房屋面积数据：

```python
x = [225.98, 247.07, 253.14, 457.85, 241.58, 301.01,  20.67, 288.64,
       163.56, 120.06, 207.83, 342.75, 147.9 ,  53.06, 224.72,  29.51,
        21.61, 483.21, 245.25, 399.25, 343.35]
```

房屋价格数据：

```python
y = [196.63, 203.88, 210.75, 372.74, 202.41, 247.61,  24.9 , 239.34,
       140.32, 104.15, 176.84, 288.23, 128.79,  49.64, 191.74,  33.1 ,
        30.74, 400.02, 205.35, 330.64, 283.45]
```

![img](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/散点图绘制.png)

代码：

```python
# 0.准备数据
x = [225.98, 247.07, 253.14, 457.85, 241.58, 301.01,  20.67, 288.64,
       163.56, 120.06, 207.83, 342.75, 147.9 ,  53.06, 224.72,  29.51,
        21.61, 483.21, 245.25, 399.25, 343.35]
y = [196.63, 203.88, 210.75, 372.74, 202.41, 247.61,  24.9 , 239.34,
       140.32, 104.15, 176.84, 288.23, 128.79,  49.64, 191.74,  33.1 ,
        30.74, 400.02, 205.35, 330.64, 283.45]

# 1.创建画布
plt.figure(figsize=(20, 8), dpi=100)

# 2.绘制散点图
plt.scatter(x, y)

# 3.显示图像
plt.show()
```

#### 16.4.3 柱状图绘制

**需求-对比每部电影的票房收入**

![img](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/电影票房收入对比.png)

电影数据如下图所示：

![电影票房数据](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/电影票房数据.png)

- **准备数据**

```
['雷神3：诸神黄昏','正义联盟','东方快车谋杀案','寻梦环游记','全球风暴', '降魔传','追捕','七十七天','密战','狂兽','其它']
[73853,57767,22354,15969,14839,8725,8716,8318,7916,6764,52222]
```

- **绘制柱状图**

代码：

```python
import matplotlib.pyplot as plt
# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
# 0.准备数据
# 电影名字
movie_name = ['雷神3：诸神黄昏','正义联盟','东方快车谋杀案','寻梦环游记','全球风暴','降魔传','追捕','七十七天','密战','狂兽','其它']
# 横坐标
x = range(len(movie_name))
# 票房数据
y = [73853,57767,22354,15969,14839,8725,8716,8318,7916,6764,52222]

# 1.创建画布
plt.figure(figsize=(20, 8), dpi=100)

# 2.绘制柱状图
plt.bar(x, y, width=0.5, color=['b','r','g','y','c','m','y','k','c','g','b'])

# 2.1b修改x轴的刻度显示
plt.xticks(x, movie_name)

# 2.2 添加网格显示
plt.grid(linestyle="--", alpha=0.5)

# 2.3 添加标题
plt.title("电影票房收入对比")

# 3.显示图像
# plt.show()

# 3.显示图像
# plt.show()
plt.savefig('./pie.png')
```

#### 案例1 统计每个月营业额

~~~
订单表2024
id  orderno  userid   add_time               money         pay_status(1没支付  2已经支付)
1    1001       1      2024-10-01 09:09:09     100             2
1    1002       1      2024-02-01 09:09:09     100             2
1    1003       1      2024-02-02 09:09:09     100             2

select date_format(add_time,'%y-%m') as date,sum(numbers) as tmoney from qianwenpro_cates where add_time<'' and add_time>'' adn pay_status=2 group by DATE_FORMAT(add_time,'%y-%m');
~~~

#### 案例2 推广模块统计

推广人员去谈公司，在公司的系统中生成链接，输入邮箱把链接发送给合作方，合作方在自己的平台显示链接，用户通过点击链接进入我们平台。饼图方式显示每个公司应付总金额 。

~~~
百度合作 http://jy.com   0.1
京东合作 http://jy.com   0.2
~~~

具体实现流程

~~~python
1.创建表
   公司表  id  公司名  提成比例    链接                          邮箱
          1    百度    0.1    http://jy.com/?cid=1        baidu.com
          
   访问记录表(record)
         id  公司id  add_time
         1    1       2020-10-10 00:00:00
         1    2       2020-10-10 00:00:00
     
2.添加数据
    1.写一个页面，销售在页面中操作。输入信息，点击提交，写入公司表（生成id），生成链接，http://jy.com/?cid=1,发送邮件，(您好，。。。。。我们平台的链接为  http://jy.com/?cid=1),<a href="http://jy.com/?cid=1">积云教育</a>,把链接更新到公司表
    2.百度在自己页面上显示 http://jy.com/?cid=2
    3.点击链接，请接口，在接口中用request.GET.get()获取cid，写入访问记录表
3.饼图方式显示金额
x=[100,200,30]
label = ['京东','234324']

SELECT  
    c.name AS company_name,  
    c.money * COUNT(r.id) AS total_amount  
FROM  
    company c  
LEFT JOIN  
    record r ON c.id = r.cid  
GROUP BY  
    c.id, c.name, c.money;     
~~~

![image-20241012135707569](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/image-20241012135707569.png)

![image-20241012140324846](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/h2412A/day16-Matplotlib/images/image-20241012140324846.png)

发送邮件功能

1.settings中的配制

```
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.163.com'
EMAIL_PORT = 25
#发送邮件的邮箱
EMAIL_HOST_USER = '18210208326@163.com'
#在邮箱中设置的客户端授权密码
EMAIL_HOST_PASSWORD = 'JZiJ6JbUgzfgt7s3'
#收件人看到的发件人
EMAIL_FROM = '积云教育<18210208326@163.com>'
```

2.发送代码

```
from django.core.mail import send_mail  
from llmpro import settings
def send_email_view(mail):  
    subject = '测试邮件主题'  
    message = '这是测试邮件的内容。'  
    from_email = settings.EMAIL_HOST_USER  # 可以是 settings.py 中的 EMAIL_FROM  
    to_email = [mail]  # 收件人邮箱地址列表  
  
    # 发送邮件  
    send_status = send_mail(subject, message, from_email, to_email, fail_silently=False)  
    print(send_status)
    return send_status
    
class CrmManager(APIView):
    def get(self,request):
       
        send_email_view("763005825@qq.com")
        return Response({"code":200}) 

```

实现流程

创建表添加测试数据

~~~
1.创建表
公司表
id  唯一编号  名称  价格   邮箱
1    jd      京东   0.1   asdfsd@.com

访问记录表
id  唯一编号  日期
1    jd      2025-10-01 8:01:01
1    jd      2025-10-01 9:01:01
1    mt      2025-10-01 8:01:01
~~~

~~~python
# models.py
from django.db import models

class Company(models.Model):
    id = models.CharField(max_length=10, primary_key=True, verbose_name='唯一编号')
    name = models.CharField(max_length=50, verbose_name='名称')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='价格')
    email = models.EmailField(verbose_name='邮箱')

    def __str__(self):
        return self.name

class VisitRecord(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name='公司')
    visit_time = models.DateTimeField(verbose_name='访问时间')

    def __str__(self):
        return f"{self.company.name} - {self.visit_time}"

# serializers.py
from rest_framework import serializers
from .models import Company, VisitRecord

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = '__all__'

class VisitRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitRecord
        fields = '__all__'

# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Company, VisitRecord
from .serializers import CompanySerializer, VisitRecordSerializer
from datetime import datetime

class TestDataAPIView(APIView):
    def post(self, request):
        try:
            # 创建公司数据
            company_data = [
                {'id': 'jd', 'name': '京东', 'price': 0.1, 'email': 'asdfsd@jd.com'},
                {'id': 'mt', 'name': '美团', 'price': 0.2, 'email': 'asdfsd@mt.com'}
            ]
            
            for data in company_data:
                Company.objects.create(**data)
            
            # 创建访问记录
            visit_data = [
                {'company_id': 'jd', 'visit_time': datetime(2025, 10, 1, 8, 1, 1)},
                {'company_id': 'jd', 'visit_time': datetime(2025, 10, 1, 9, 1, 1)},
                {'company_id': 'mt', 'visit_time': datetime(2025, 10, 1, 8, 1, 1)}
            ]
            
            for data in visit_data:
                VisitRecord.objects.create(**data)
            
            return Response({'message': '测试数据添加成功'}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# urls.py
from django.urls import path
from .views import TestDataAPIView

urlpatterns = [
    path('api/test-data/', TestDataAPIView.as_view(), name='test-data'),
]
~~~

列表展示

~~~
Company.objects.all()

京东    0.1   assd.com   发邮件
~~~

点击发邮件

tools里创建comm的文件

~~~python
from django.core.mail import send_mail  
from mypro import settings
def send_email_view(mail,message):  
    subject = '测试邮件主题'  
    message = message 
    from_email = settings.EMAIL_HOST_USER  # 可以是 settings.py 中的 EMAIL_FROM  
    to_email = [mail]  # 收件人邮箱地址列表  
  
    # 发送邮件  
    send_status = send_mail(subject, message, from_email, to_email, fail_silently=False)  
    print(send_status)
    return send_status
~~~

~~~python
from tools.comm import    send_email_view    

class TestDataAPIView(APIView):
    def get(self, request):
    	  id = request.GET.get('id')
        company = Company.objects.filter(id=id).first() 
        message="我们公司中名为积云教育，链接为<a href="http://www.jy.com/?code"+company.code+">积云教育</a>"
        send_email_view(company.mail,message)
        return ....
          
~~~

京东页面展示

~~~
class TestDataAPIView(APIView):
    def get(self, request):
        company = Company.objects.all()
        list=[{"code":i.code,'name':"积云教育"}  for i in company]
        return Response(list)
~~~

vue页面

~~~
<a href="http://www.jy.com/?code="+company.code+">积云教育</a>
~~~

写入访问记录表

~~~
class TestDataAPIView(APIView):
    def get(self, request):
    		code = request.GET.get('code')
        Record.objects.create(code=code,'addtime':datetime.datime.now())
        return Response()
~~~

统计模块

~~~python
import matplotlib.pyplot as plt
# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]      

class RecordView(APIView):
    def get(self, request):
        #读取访问记录表
        #x:公司名称
        #y:总金额
        #原生sql
        movie_name = []
        y = []
        # sql="select code,count(id)as tcount from record group by code"
        # #结果
        # list = [{"code":'jd','tcount':100},{"code":'tb','tcount':50}]  
        # for i in list:
        #     company = Company.objects.filter(code=i.code).first()
        #     movie_name.append(company.name)
        #     y.append(float(i.tcount*company.price,2))
        sql ="select count(r.id)*c.price as tcount,c.name from company as c left join record as r on c.code=r.code group by c.code,c.name"
        # 0.准备数据
        # 电影名字
        
        # 横坐标
        x = range(len(movie_name))
        # 票房数据
       

        # 1.创建画布
        plt.figure(figsize=(20, 8), dpi=100)

        # 2.绘制柱状图
        plt.bar(x, y, width=0.5, color=['b','r','g','y','c','m','y','k','c','g','b'])

        # 2.1b修改x轴的刻度显示
        plt.xticks(x, movie_name)

        # 2.2 添加网格显示
        plt.grid(linestyle="--", alpha=0.5)

        # 2.3 添加标题
        plt.title("营销结果统计")

        # 3.显示图像
        # plt.show()

        # 3.显示图像
        # plt.show()
        plt.savefig('./pie.png')
        return Response({'code':200,'msg':'ok'})
~~~



### 四、NumPy 和 Pandas 在在线教育项目中的应用

#### 1. 场景分析
在在线教育项目中，我们可能会有用户的搜索记录、课程查看记录、课程评分等数据。我们可以使用 NumPy 和 Pandas 对这些数据进行处理和分析，例如统计高频搜索关键词、计算课程的平均评分、分析用户的行为模式等。

#### 2. 示例数据
假设我们有一个包含用户搜索记录的 CSV 文件 `search_records.csv`，内容如下：
```
UserID,SearchTime,Keywords
1,2025-05-01 10:00:00,Python 入门
2,2025-05-02 11:30:00,Django 实战
1,2025-05-03 14:15:00,Python 高级编程
3,2025-05-04 09:45:00,机器学习基础
```

#### 3. 代码示例
```python
import numpy as np
import pandas as pd

# 读取搜索记录数据
search_df = pd.read_csv('search_records.csv')

# 查看数据基本信息和前几行
print("搜索记录数据基本信息：")
search_df.info()
print("搜索记录数据前几行信息：")
print(search_df.head().to_csv(sep='\t', na_rep='nan'))

# 统计每个用户的搜索次数
user_search_counts = search_df['UserID'].value_counts()
print("每个用户的搜索次数:\n", user_search_counts)

# 提取关键词列，并拆分关键词
search_df['Keywords'] = search_df['Keywords'].str.split()
# 展开关键词列表，使每个关键词单独一行
exploded_keywords = search_df.explode('Keywords')
# 统计高频关键词
top_keywords = exploded_keywords['Keywords'].value_counts().head(5)
print("高频关键词:\n", top_keywords)

# 假设我们还有一个课程评分数据文件 ratings.csv
# 内容如下：
# CourseID,UserID,Rating
# 1,1,4
# 2,2,3
# 1,3,5
# 3,2,4

# 读取课程评分数据
rating_df = pd.read_csv('ratings.csv')

# 计算每门课程的平均评分
course_avg_ratings = rating_df.groupby('CourseID')['Rating'].mean()
print("每门课程的平均评分:\n", course_avg_ratings)

# 找出评分最高的课程
max_rating_course = course_avg_ratings[course_avg_ratings == course_avg_ratings.max()].index[0]
print("评分最高的课程 ID:", max_rating_course)
```

### 四、总结
通过上述内容，我们了解了 NumPy 和 Pandas 的基础知识，包括数组和数据结构的创建、基本操作等。在在线教育项目中，我们可以利用这些知识对用户搜索记录、课程评分等数据进行处理和分析，从而挖掘出有价值的信息，为项目的优化和决策提供支持。

希望以上内容能帮助你逐步掌握 NumPy 和 Pandas，并将它们应用到实际项目中。 