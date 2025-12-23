import requests
from lxml import etree

url = 'http://www.dongtanxs.com/dongtan94276/44900376.html'

headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0'
}

resp = requests.get(url,headers = headers)

print(resp.text)

e = etree.HTML(resp.text)
title = e.xpath('//div[@class="bookname"]/h1/text()')[0]
content = e.xpath('//div[@id="content"]/text()')
print(title)
print(content)


