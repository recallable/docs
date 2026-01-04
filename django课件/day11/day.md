1.添加视频

请求地址：http://localhost:8000/v1/video

请求方式：post

传入参数：{"title":'232'}

返回结果：{"code":200}或者

​                  {"code":10010,"mes":"标题不能重复"}

2.查询所有视频(分页)\单条查询

请求地址：http://localhost:8000/v1/video/<id>/

请求方式：get

传入参数：{"page":1}

返回结果：{"code":200,"total":0,"vlist":[],"page_size":10}或者

​                  {"code":10010,"mes":"标题不能重复"}

3.修改

请求地址：http://localhost:8000/v1/video/<id>/

请求方式：put

传入参数：{"title":'232'}

返回结果： {"code":200,"video":{""}}

​                 

4.删除、批量删除

请求地址：http://localhost:8000/v1/video/<id>/

请求方式：delete

传入参数：

返回结果： {"code":200}



5.搜索

6.审核

请求地址：http://localhost:8000/v1/videoaudit/

请求方式：post

传入参数：{"vid":1,"status":1}

返回结果： {"code":200}





