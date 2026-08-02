import requests
# 发送get请求
url = 'http://127.0.0.1:8787/coupApply/cms/goodsList'
header = {'Content-Type':'application/x-www-formurlencoded;charset=UTF-8'}
req_data = {
    "msgType": "getHandsetListOfCust",
    "page": 1,
    "size": 20
}
res = requests.get(url = url,params =req_data,headers=header)
print(res)
#响应结果默认返回一个接口的状态码
print(res.status_code)
#获取接口响应内容（文本）形式
print(res.text)
print(res.json())
#发起post请求,表单格式提交
url_login = 'http://127.0.0.1:8787/dar/user/login'
header_login = {'Content_Type':'application/x-www-formurlencoded;charset=UTF-8'}
data_login = {"user_name": "test01",
"passwd": "admin123"}
res_login = requests.post(url = url_login,data = data_login,headers = header_login)
#响应结果
print(res_login)
#获取接口响应内容（文本）
print(res_login.text)
#获取接口响应内容（json格式）
print(res_login.json())
#如果接口返回信息显示 \\u767b格式时，返回的是unicode编码，这时需要手动转化
print(res_login.text.encode().decode('unicode_escape'))
#发起post请求，json数据格式提交
url_detail = 'http://127.0.0.1:8787/coupApply/cms/productDetail'
header_detail = {'Content-Type':'application/json;charset=UTF-8'}
data_detail = {
        "pro_id": "33809635011",
        "page": 1,
        "size": 20
}
res_detail = requests.post(url=url_detail, json=data_detail,headers=header_detail)
print(res_detail.status_code)
print(res_detail.text)
print(res_detail.json())
#会话对象，使用会话对象可以在多个请求之间保持状态，假如保持登录状态
#创建一个会话
sessioin = requests.Session()
#发起请求操作
res = sessioin.get(url=url,params=req_data,headers=header)
print(res.text)
res2 = sessioin.post(url=url_login,data=data_login,headers=header_login)
print(res2.text)
res3 = sessioin.post(url=url_detail,json=data_detail,headers=header_detail)
print(res3.text)
#直接调用request方法发起接口请求
method = 'post'
res = requests.request(method = method,url = url_detail,json=data_detail,headers=header_detail)
print(res.text)
method = 'get'
res = requests.request(method = method,url = url,params=req_data,headers=header)
print(res.text)
method = 'post'
res = reque sts.request(method = method,url = url_login,data=data_login,headers=header_login)
print(res.text)