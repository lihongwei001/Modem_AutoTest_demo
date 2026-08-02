import yaml
with open('data.yaml','r',encoding='utf-8') as f:
  data = yaml.safe_load(f)
  print((data))
  print(type(data))#单引号的一般为字典类型