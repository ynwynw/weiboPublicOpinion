import time
import random

import requests
import csv
import os
import re


from datetime import datetime
def init():
    if not os.path.exists('articleData.csv'):
        with open('articleData.csv','w',encoding='utf8',newline='') as csvfile:
            wirter = csv.writer(csvfile)
            wirter.writerow([
                'id',
                'likeNum',
                'commentsLen',
                'reposts_count',
                'region',
                'content',
                'contentLen',
                'created_at',
                'type',
                'detailUrl',# followBtnCode>uid + mblogid
                'authorAvatar',
                'authorName',
                'authorDetail',
                'isVip' # v_plus
            ])

def wirterRow(row):
        with open('articleData.csv','a',encoding='utf8',newline='') as csvfile:
            wirter = csv.writer(csvfile)
            wirter.writerow(row)

# def get_json(url,params):
#     headers  = {
#         'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
#         'Cookie':'XSRF-TOKEN=zSG69KfNFXoWtkWE9LF0obx_; _s_tentry=passport.weibo.com; appkey=; Apache=3344999134125.375.1720018458637; SINAGLOBAL=3344999134125.375.1720018458637; ULV=1720018458645:1:1:1:3344999134125.375.1720018458637:; PC_TOKEN=037e460a0a; SCF=AiC8Ti7pgnDBwnBrJaxekhNTBsB2C0n9SRrIzHI7pZxtc4ipPmSYdtGqL7BqP8OUmU8yulrjIV_lGTeW5-jCQDQ.; SUB=_2A25LwnmYDeRhGeFH6FIW9CfJzjqIHXVovvNQrDV8PUNbmtB-LXXCkW9Ne24CDCmXHwYoWm5uu6K6r1ycJuOOLuCc; SUBP=0033WrSXqPxfM725Ws9jqgMF55529P9D9WW4yCdrdy06aB2EyiCTqKKc5NHD95QN1Ke7S0B4SK-cWs4Dqcj3i--fi-2Xi-2Ni--NiKnRi-zpi--Xi-iFiK.4i--fi-z7iKyWP0.pe020; ALF=02_1726846664; WBPSESS=rISvH9geIeZF9eDvFdkIfvUYiKFMCGgP_TP4KhgncyWE6jAHqwYYCPXORPBKKQp3B-sdg3WiaRc0MoGrHZ9Mmru4qtZWr865DFRlBFIuXCurR1ZPn14LGSJsryxTRFS2EZV8AwDfw-SwcbfN2ISb5Q=='
#     }
#     response = requests.get(url,headers=headers,params=params)
#     if response.status_code == 200:
#         return response.json()
#     else:
#         return None
def get_json(url, params):
    # 1. 完整请求头（含 X-XSRF-TOKEN、Referer 等关键字段）
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
        'Cookie': 'SUB=_2AkMfACgDf8NxqwFRmvkTzWrkaYl2yAHEieKpXNnYJRMxHRl-yT9yqksJtRB6NIAG7UQHLzp2M0BnXlPEgXpqOw5o0JBn; XSRF-TOKEN=uwSIBYsnE-o1FLhkc_m1-XUy; WBPSESS=LKUy5Npwn5zVNZX-hrYAMPRrll90_UyA3mgA5J24mjNHHo3gBeOI1xAROTH5iL0L0tVGEzjoNE9RYLRLIlTTVI1E-mnyjJdAHQOtY3xJ_UO75tLEtgPs_sBVNLiaLTrAqrC4rYeVCULU2HzXDemyxqhgMfgMO4MeWB_bgdz84FM=',  # 关键：更新为有效 Cookie
        'X-XSRF-TOKEN': 'uwSIBYsnE-o1FLhkc_m1-XUy',  # 关键：与 Cookie 对应
        'Referer': 'https://weibo.com/',
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Connection': 'keep-alive',
        'Host': 'weibo.com'
    }

    # 2. 模拟人工间隔，避免高频请求
    time.sleep(random.uniform(2, 4))

    try:
        # 3. 发起请求（无需 disable SSL 验证，正常情况下微博证书有效）
        response = requests.get(url, headers=headers, params=params, timeout=20)

        # 4. 打印状态码和响应内容，辅助排查问题
        print(f"请求状态码: {response.status_code}")
        if response.status_code != 200:
            print(f"服务器返回内容: {response.text}")  # 查看 403 时的具体提示（可能有反爬说明）
            return None

        return response.json()
    except Exception as e:
        print(f"请求异常: {str(e)}")
        return None

def parse_json(response,type):
    for article in response:
        print("完整返回数据:", article)  # 查看是否有 textLength 字段
        id = article['id']
        likeNum = article['attitudes_count']
        commentsLen = article['comments_count']
        reposts_count = article['reposts_count']
        try:
            region = article['region_name'].replace('发布于 ','')
        except:
            region = '无'
        content = article['text_raw']
        contentLen = article.get('textLength', 0)
        created_at = datetime.strptime(article['created_at'],"%a %b %d %H:%M:%S %z %Y").strftime("%Y-%m-%d")
        type = type
        try:
            detailUrl = 'https://weibo.com/' + str(article['user']['id']) +'/'+ str(article['mblogid'])
        except:
            detailUrl = '无'
        authorAvatar = article['user']['avatar_large']
        authorName = article['user']['screen_name']
        authorDetail = 'https://weibo.com' + article['user']['profile_url']
        if  article['user']['v_plus']:
            isVip = article['user']['v_plus']
        else:
            isVip = 0
        wirterRow([
                id,
                likeNum,
                commentsLen,
                reposts_count,
                region,
                content,
                contentLen,
                created_at,
                type,
                detailUrl,
                authorAvatar,
                authorName,
                authorDetail,
                isVip
            ])

def start(typeNum=2,pageNum=2):
    articleUrl = 'https://weibo.com/ajax/feed/hottimeline'
    init()
    typeNumCount = 0
    with open('../navData.csv','r',encoding='utf8') as readerFile:
        reader = csv.reader(readerFile)
        next(reader)
        for nav in reader:
            if typeNumCount > typeNum:return
            for page in range(0,pageNum):
                time.sleep(2)
                print('正在爬取类型：' + nav[0] + '中的第' + str(page + 1) + '页数据')
                params = {
                    'group_id':nav[1],
                    'containerid':nav[2],
                    'max_id':page,
                    'count':10,
                    'extparam':'discover|new_feed'
                }
                response = get_json(articleUrl,params)
                parse_json(response['statuses'],nav[0])
            typeNumCount += 1
# 修复标准输出和错误输出的编码
if __name__ == '__main__':
    start()
