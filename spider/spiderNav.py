import requests
import csv
import os
import random
import time
import numpy as np
def init():
    if not os.path.exists('navData.csv'):
        with open('navData.csv','w',encoding='utf8',newline='') as csvfile:
            wirter = csv.writer(csvfile)
            wirter.writerow([
                'typeName',
                'gid',
                'containerid'
            ])

def wirterRow(row):
        with open('navData.csv','a',encoding='utf8',newline='') as csvfile:
            wirter = csv.writer(csvfile)
            wirter.writerow(row)

def get_html(url):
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
    params = {
        'is_new_segment':1,
        'fetch_hot':1
    }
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

def parse_json(response):
    navList = np.append(response['groups'][3]['group'],response['groups'][4]['group'])
    for nav in navList:
        navName = nav['title']
        gid = nav['gid']
        containerid = nav['containerid']
        wirterRow([
            navName,
            gid,
            containerid,
        ])

if __name__ == '__main__':
    url = 'https://weibo.com/ajax/feed/allGroups'
    init()
    response = get_html(url)
    parse_json(response)
