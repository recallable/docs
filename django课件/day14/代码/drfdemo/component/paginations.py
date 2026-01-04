from rest_framework.pagination import PageNumberPagination


class StudentPagination(PageNumberPagination):
    page_size = 10 # 默认的每页数据量
    page_query_param = "page" # 地址栏代表页码的参数
    page_size_query_param = "size"  # 地址栏代表数据量的参数
    max_page_size = 10  # 限制客户端修改的每页数据量的最大值


from rest_framework.pagination import LimitOffsetPagination


class StudentLimitPagination(LimitOffsetPagination):
    default_limit = 10 # 默认的每页数据量
    offset_query_param = "offset"  # 地址栏代表偏移量的参数，类似上面的page
    limit_query_param = "limit" # 地址栏代表数据量的参数，类似上面的size
    max_limit = 10  # 限制客户端修改的每页数据量的最大值
