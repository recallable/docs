### 1.下载ollama

打开 https://ollama.com/官网，下载安装

安装完打开命令窗口测试

~~~
curl -fsSL https://ollama.com/install.sh | sh
ollama --version
ollama 
ollama list
~~~

### 2.环境变量配制

Mac/linux

~~~
export OLLAMA_HOST=0.0.0.0
export OLLAMA_PORT=8080
~~~

运行服务

~~~
ollama serve
~~~



### 3.下载模型

打开https://ollama.com/nezahatkorkmaz/deepseek-v3

命令行中输入

~~~
ollama run nezahatkorkmaz/deepseek-v3
~~~

![image-20250205094950244](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/images/image-20250205094950244.png)

### 4.测试

#### 4.1curl测试

~~~
curl -X POST -H "Content-Type: application/json" -d '{
    "model": "nezahatkorkmaz/deepseek-v3",
    "prompt": "你是谁"
}' http://localhost:11434/api/generate
~~~

#### 4.2基础调用

安装ollama

~~~
pip install ollama
~~~

测试代码

~~~python
from ollama import Client
client = Client(
  host='http://localhost:11434'  #大模型所在服务器的地址  
)

response = client.chat(model='nezahatkorkmaz/deepseek-v3', messages=[
 {
      'role': 'system',
      'content': '你是一个乐于助人的助手'
 },
  {
    'role': 'user',
    'content': '1+1=?',
  },
])

print(response['message']['content'])

~~~

#### 4.3流式响应

~~~python
from ollama import Client
client = Client(
  host='http://localhost:11434'  #大模型所在服务器的地址  
)
response = client.chat(model='nezahatkorkmaz/deepseek-v3', stream=True, messages=[
 {
      'role': 'system',
      'content': '你是一个乐于助人的助手'
 },
  {
    'role': 'user',
    'content': '你叫什么名字',
  },
])

for chunk in response:
  print(chunk['message']['content'], end='', flush=True)
~~~



