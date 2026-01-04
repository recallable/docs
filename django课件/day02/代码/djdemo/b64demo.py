import json, base64

if __name__ == '__main__':
    # # 要编码的原始数据
    # data = {"name":"xiaobai","uid":10}
    # print(data)
    # # 先转换成bytes类型数据
    # data_bytes = json.dumps(data).encode()
    # print(data_bytes)
    # # 编码
    # base_data = base64.b64encode(data_bytes)
    # print(base_data)

    # 解码
    str_bytes = b'eyJuYW1lIjogInhpYW9iYWkiLCAidWlkIjogMTB9'
    ori_data  = base64.b64decode(str_bytes).decode()
    # 字符串
    print(ori_data)
    # 变回原来的字典
    data = json.loads(ori_data)
    print(data)