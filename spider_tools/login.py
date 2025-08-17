import requests

from utils import get_ua, get_media_html

def login():
    cookie = "testcookie=1; buvid3=D07035B3-BE27-B008-9C26-5121EDE7132019377infoc; b_nut=1755002519; _uuid=DE644D86-E1C5-C312-67D3-EDD610A83168C19963infoc; buvid_fp=b115044f45df5391e667f2b2c13ca4e4; enable_web_push=DISABLE; SESSDATA=bcaf5755%2C1770554552%2Cfa54e%2A81CjDqOGa2wdacf6CrCWPJH3LLQ6tI3awFyPbbF9i8yVSRNn3tNVAVzwfNKCV2ogzgW6YSVmpuakpNc3FGR19iSHBqWnl5SnBBWUpPT0QydzdCUXZrWHZ6WFBUVEpLaF9yaWRYUTRWdjZUZFVWaWE0a2RkZXAzRWxpVlR0cnJfMF9Mc2VHSjRuOFl3IIEC; bili_jct=bf60a1c9b22c2a565553611ccca54ebe; DedeUserID=384547819; DedeUserID__ckMd5=e15af9560805d270; theme-tip-show=SHOWED; rpdid=|(k|k)~JY)|k0J'u~ll||kl)k; theme-avatar-tip-show=SHOWED; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NTU2MDUyMDMsImlhdCI6MTc1NTM0NTk0MywicGx0IjotMX0.CfgyOB3SUtAWJ62Njn4cETvQxYtQReTo20xWcFGblQw; bili_ticket_expires=1755605143; home_feed_column=5; browser_resolution=1707-898; bmg_af_switch=1; bmg_src_def_domain=i2.hdslb.com; sid=8owd94eo; bsource=search_bing; buvid4=17CC72EB-D4CA-D675-7EC9-DE2FCAFDF82320296-025081220-u27+hkC7OUF1oqvhKoYpYw%3D%3D; CURRENT_FNVAL=4048; CURRENT_QUALITY=80; b_lsid=EF58D1041_198B82797D7; bp_t_offset_384547819=1102098645492170752"
    return cookie



COOKIE = login()

headers = {
    "User-Agent": get_ua(),
}

qrcode_key = None

def get_qrcode():
    global qrcode_key
    # 接口 URL
    url = "https://passport.bilibili.com/x/passport-login/web/qrcode/generate"

    # 发送 GET 请求
    response = requests.get(url, headers=headers)

    # 检查响应状态码，200 表示请求成功
    if response.status_code == 200:
        # 解析 JSON 响应内容
        result = response.json()
        # 可以根据需求提取具体字段，比如公钥
        qrcode_url = result.get("data", {}).get("url")
        if qrcode_url:
            print("获取到的进入二维码网页:\n", qrcode_url)

        qrcode_key = result.get("data", {}).get("qrcode_key")
        if qrcode_key:
            print("获得qrcode_key:\n", qrcode_key)
    else:
        print(f"请求失败，状态码: {response.status_code}")

def qrcode_login():
    global qrcode_key
    url = f"https://passport.bilibili.com/x/passport-login/web/qrcode/poll?qrcode_key={qrcode_key}"

    # 发送 GET 请求
    response = requests.get(url, headers=headers)

    # 检查响应状态码，200 表示请求成功
    if response.status_code == 200:
        # 解析 JSON 响应内容
        result = response.json()
        # 可以根据需求提取具体字段，比如公钥
        qrcode_url = result.get("data", {}).get("url")
        if qrcode_url:
            print("获取到的进入二维码网页:\n", qrcode_url)
    else:
        print(f"请求失败，状态码: {response.status_code}")

if __name__ == '__main__':
    get_qrcode()
#     get_captcha()