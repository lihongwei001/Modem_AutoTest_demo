import requests
from requests import utils

url_login = 'http://127.0.0.1:8787/dar/user/login'
header_login = {'Content_Type':'application/x-www-formurlencoded;charset=UTF-8'}
data_login = {"user_name": "test01",
"passwd": "admin123"}
res_login = requests.post(url = url_login,data = data_login,headers = header_login)
#获取接口的cookie信息，一般通过登录接口返回
print(res_login.cookies)
cookie = requests.utils.dict_from_cookiejar(res_login.cookies)  #利用函数.utils.dict_from_cookiejar()转换为字典类型
print(cookie)
#怎么在后续接口中使用带cookie的信息验证登录状态
url = 'http://127.0.0.1:8787/api/order/customer/orderPlan/getMaterial'
header={'Content-Type':'application/json;charset=UTF-8 '}
request = requests.get(url = url,cookies=cookie)
print(request)
print(request.text)