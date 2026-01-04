from django.shortcuts import render
from django.views import View
from django.http.response import HttpResponse

# Create your views here.
class UserView(View):
    def ret(self):
        """django类视图中，默认可以定义其他的方法，但是这些方法，往往用于保存/公共数据"""
        return [1,2,3,4]

    def post(self, request):
        """添加操作"""
        return HttpResponse("User->post")

    def get(self, request):
        """获取操作"""
        # print(request)
        # print(self.request)
        print("3. 视图执行了！！")
        print(midd)
        return HttpResponse("User->Get1")

    def put(self,request):
        """更新操作"""
        return HttpResponse("User->Put")

    def patch(self,request):
        """更新操作"""
        return HttpResponse("User->Patch")

    def delete(self, request):
        return HttpResponse("User->delete")


class FormView(View):
    """开启CSRF防范机制"""
    def get(self, request):
        """提供表单"""
        print("3. 视图方法执行了！，，，，")
        return render(request, "form.html", locals())

    def post(self,request):
        """接收表单数据"""
        print(request.POST)
        return HttpResponse("成功接收到表单数据")
