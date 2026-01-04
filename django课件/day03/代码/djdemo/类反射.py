class UserView:

    def post(self):
        """添加操作"""
        print("post执行了")

    def get(self):
        """获取操作"""
        print("get执行了")

    def http_method_not_allowed(self):
        print("405")

if __name__ == '__main__':
    obj = UserView()
    method = getattr(obj, "put", obj.http_method_not_allowed)
    print(method)
    method()
