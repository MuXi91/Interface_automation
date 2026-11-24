import pytest
import requests
from base.request import *


log = Logger()
class Normal_Process_Topup():
    def __init__(self):
        self.re = Request()
    def _get_buzipay_headers(self) -> dict:
        """获取buzipay请求头"""
        return {
            'accept': 'application/json',
            'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
            # 'content-type': 'application/json',
            'colordepth': '30',
            'csmode': '',
            'deviceheight': '900',
            'deviceid': 'ab8ab7e073f5056ae40b96c1e10d72aa',
            'devicepixelratio': '2',
            'devicewidth': '1440',
            'dp': 'DpqwU4zEdN00500000000000005B8Gc9qXKS0039372870cVB94iKzBGPNjvU4UBRuBix7RX3az8002x55F3MiQW500000YVxEr00000yEiWsgK84hiZCqnI4lsk:40',
            'language': 'zh-CN',
            'latitude': '',
            'longitude': '',
            'origin': 'https://sandbox-checkout.buzipay.com',
            'priority': 'u=1, i',
            'referlink': '',
            'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"macOS"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'timezoneoffset': '-480',
            'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
            'cookie': '_p_cid=d9c9c363-57b9-4212-9416-9d35087072fb;'
        }

    @pytest.mark.title('V4接口')
    @pytest.mark.priority('P0')
    def topup_v4(self):
        url = self.re.get_host() + '/pay/config/v4'
        rep = requests.get(url=url, headers=self.re._get_headers()).json()
        return rep

    @pytest.mark.title('主站prepay')
    @pytest.mark.priority('P0')
    def prepay(self, amount=1000):
        url = self.re.get_host() + '/pay/quest2pay/prepay'
        data = {
            'amount': amount,
            'orderType': 1,
            'referUrl': 'https://www.hapabox.com/'
        }
        rep = requests.post(url=url, headers=self.re._get_headers(), json=data).json()
        log.info(f'prepay信息：{rep}')
        raise_for_response(rep)
        return rep

    # 提取后续接口所需参数
    def get_Parameters_required_subsequent_interfaces(self):
        pre = self.prepay()
        orderno = pre['data']['orderNo']
        topayUrl = pre['data']['toPayUrl']
        topayUrl1 = topayUrl.split('/')[-1]
        return orderno, topayUrl, topayUrl1

    # 第三方confirm
    def buzipay_confirm(self, cs=None, topayUrl=None):
        if cs is None or topayUrl is None:
            orderno, topayUrl, cs = self.get_Parameters_required_subsequent_interfaces()
        log.info(f'cs: {cs}, cs1: {topayUrl}')
        url = f'https://sandbox-checkout.buzipay.com/api/checkout/{cs}/confirm'
        data = {
            "verifyToken": "0cAFcWeA6x0vbkNoifA0lKW6-NsI-q_aj3Tz4rT8BoZXNp3jkrpmHdclAFB-aQ-PaHzNnsMmJQ3vFmxnzdTbAGzzhFoAUkuHnkA8qLYIzMiWB60quzjNJLNWwocXzm10FzHr7XNSKq17SI62Qy0tu9dcsSK3fmb5ldQbeuKsKUKNa_V5O2HmYzBdlMVd1z8dxS2uFxtC4RKcOI5lh9s0cop5Wz2Mb7E2mlMimH9VsDzwYbmAkC4o4oLVlyJJ8zMtYDqurelLyflCZmyqjq9qariMNurAMFKsXithMEc_VzH_FAaaj2y06Dh4Li3X8SBhjxQO8n0sRVObZNzqUXGoxfczzJe1-AsgdQRaZ-eWz9wYbXJEpNd-wg3g6ddjvvzyuRocBmDqu14QfM0TRFR7qD7opOHBRY5SGLJCxQutlf_KNMRu2QpyLKK71jeSfQmHBsayaPgR4O5LHvep6dx1Mc2yczzLBjKndnsfKjpCDiKx8e6jfalXZTy25EIQIRQ-U4FMkz_dlvzOolA3Ns0hQoxHV4SntggP6v0cSSafzFqAw7_khJ_ECf1Dl4ZEx-EMLIqcBMpSSaCamFaO7g8990RziFFZ-DODQcnRhgRTIwoXadQ04MWtZq10VKwfDcdprUvtXqUrW6upsIefLjU_S8pOBnZkH7t-YEIlgQnQ8Z618K4QcRjBVTfMr87Fn7Pz4PaKgNYMqEQ58BMhIN5eaMDkcv_mdN3-H7Apmp-3cqzDxbrFm550yxJOqQ996ucrjm3uwW731jO40n9sftFRuYdxWEV9zjgRtNeclDBXFFVFthffA5-0dYd_rj1B5BATdcypwA1220meH9zu2FBen7-mfr5gX-aB8ayETo4Xnk4Pe2N-iqZ0SJgYhoRtaF4rooCb56epT9fo6QfWpaBXyK66iMWiKoA9DHO8c1ld7MjrGLTHdq_FP3A7f0MVd6CkHxiDupz3f7N__r64Ox6Kk-tqOeIYlYVd8yL4CZm9T8rVERY2EhxYWwgmhqnI2Qmxn5P5oIsjg6v72_H5JW2RKmc_TqWWM_x3f1zVQjW6lBvmrhAJ3YTpo7Kpr38UFT_sKdNfpnHV7-bNyoG0tYf2ArouOhXWkLM4UE-rS-5jUnzIX144l-YHg1FVKA27FpaeK0a1WKJ2Von1MaPvOZ2w_U2E07ldxcRsQk4JK8t4YUuiAGu0aFyyv0Nr4kJRmvNfuvHhdyTcmXPuafwpVNtPireCOKa_NdGGagyuzy3QkUHMV6IqC44G4BlrzgRijLmxNIW9s5_qEFXr85wqIzrXT3VV4RW5RKTz5FZ2HKIN5B5mQ2dZjCTFeohiPFsbuMw7j78QhpPITjxfyF_y4RWXOsUfUhPlh6NAGYjMZIX6KQcQhi5GE7dlMctdTRoxX1JrAwcrvr2apuR5xIGwZ6k3suy_SN1K5jFjMupaLRat1Alw8KctjNTkJRGC5GNcgAdMTVgsXW5PmbKKMBwb3UEUHDvHiToi47gpvW5fNTV9G3LlC6_2JeeX8tn2WqTWTtXB_rRVM8S0Tyvtkc4MDVz9vKyskM_wG9sIGOUyIPZ7Et8SwZQxnLgbgyO8os-fV0bVNECokvVF7AVsmJFRoD600h9KMHYkcvU5xMBchp7slMCZzUFBR0KhfyPpMxA97Vwp3UxfSvQ38dn4pY2LqYm6Xg45ILBpYaWRRBPs5i9PHoet5X4i9xh8nYGKdFrg6zNqkmEF0NYH9OCTOd5zJYxOV_kCDHYuBKk1LMAInjXsowkEmi1uQ_3LEpWy9UUBo6jKC0tlSIP1lGS8LD_cRy7rgnNjnVQGqdpWQ-D0XduEMJFR_3npEmILcd16qko6SocwqMC6tw2hsugwlpKWVKjivKAN-IATNUfW5J7rikxky1Tw_6WphFg1j6_sBPfWSdrV6-yhf7PZhadAjjSl_ZiJzE7LTBkrGqmDJUAlnDoWLTV-CeIeFbOvK-tzJnowcsjzRIAw5Vyn-CrZra7CSpcU8yRosSqSZJ6GOqoQrp5DwIdhcHKISdbZcK3n0OBm-V_prbJknH95lcb_y5nbirNl5cGDoHJhsCiDSdCPztnq7Ev9LLTf-6g-vfbqFNBIvFbJzh45mycIIeX3LINIgruZXqr5I82T95-3FIkRIEF3w-vl-_bpwqkJoLXqUArfGo3TR6_9hMnRDUcgRD4Cde6yPA4nNX1J4cv4_BsavBP1mTG7QjOan--urBXHtlVpc2y2spMv8wHrdnmaqgvOAyYb-pfHWnTmc4w8tHqIuoG_2HfzSZ1zCnGRRaxxugJEmYnLZeJQcAIdBq69FvDSofMtLmeeceu5oOEz1PpR7g2XvcaikpeP6-F0RHnGQvSeIhHaBcE9zKlm1ffsbO6uzJ_e3W8ofiYwb1aOTliFsQ1zO8Ii9m0n8_HD6aGEA",
            "tokenVersion": "v3",
            "payType": "card",
            "country": "HK",
            "email": "test@hapatest.com",
            "remark": "",
            "returnUrl": f"{topayUrl}",
            "saveMethod": "",
            "paymentMethodId": None,
            "card": {
                "name": "mu mu",
                "number": "4111111111111111",
                "expYear": "2029",
                "expMonth": "12",
                "cvc": "111"
            },
            "phoneCountry": None,
            "phoneNumber": None,
            "shippingAddress": None
        }
        rep = self.re.scraper.post(url=url, headers=self._get_buzipay_headers(), json=data, proxies=self.re.proxies()).json()
        log.info(f'buzipay信息：{rep}')
        raise_for_response(rep)
        return rep

    # 提取buzipay_confirm中的paymentIntentId
    def get_paymentIntentId(self, cs=None, topayUrl=None):
        buzipay_rep = self.buzipay_confirm(cs=cs, topayUrl=topayUrl)
        paymentIntentId = buzipay_rep['data']['paymentIntentId']
        return paymentIntentId

    # 金额超过100需要调用的第一个接口
    def sandbox_amount_more_than100_auth(self, paymentIntentId=None):
        if paymentIntentId is None:
            paymentIntentId = self.get_paymentIntentId()
        url = f'https://sandbox-checkout.buzipay.com/api/checkout/payment/{paymentIntentId}/auth'
        data = {
            'ifSuccess': 'true'
        }
        rep = self.re.scraper.post(url=url, headers=self._get_buzipay_headers(), json=data, proxies=self.re.proxies()).json()
        log.info(f'金额超过100需要调用的第一个接口：{rep}')
        raise_for_response(rep)
        return rep

    # 金额超过100需要调用的第二个接口
    def sandbox_amount_more_than100_retrieve(self, paymentIntentId=None):
        if paymentIntentId is None:
            paymentIntentId = self.get_paymentIntentId()
        url = f'https://sandbox-checkout.buzipay.com/api/checkout/{paymentIntentId}/retrieve'
        data = {
            'ifSuccess': 'true'
        }
        rep = self.re.scraper.post(url=url, headers=self._get_buzipay_headers(), json=data,proxies=self.re.proxies()).json()
        log.info(f'金额超过100需要调用的第二个接口：{rep}')
        raise_for_response(rep)
        return rep

    @pytest.mark.title('主站confirm')
    @pytest.mark.priority('P0')
    def hapa_confirm(self, order=None):
        if order is None:
            order = self.get_Parameters_required_subsequent_interfaces()[0]
        url = self.re.get_host() + '/pay/trade/v2/confirm'
        data = {
            'orderNo': f'{order}'
        }
        rep = requests.post(url=url, headers=self.re._get_headers(), json=data).json()
        log.info(f'hapa confirm信息：{rep}')
        raise_for_response(rep)
        return rep

    # 充值完整流程
    def TopUpProcess(self, amount=1000):
        self.re._prepay_result = None
        try:
            prepay_rep = self.prepay(amount=amount)
            orderno = prepay_rep['data']['orderNo']
            topayUrl = prepay_rep['data']['toPayUrl']
            cs = topayUrl.split('/')[-1]
            buzipay_rep = self.buzipay_confirm(cs=cs, topayUrl=topayUrl)
            paymentIntentId = buzipay_rep['data']['paymentIntentId']
            if amount >= 100:
                self.sandbox_amount_more_than100_auth(paymentIntentId)
                self.sandbox_amount_more_than100_retrieve(paymentIntentId)
            self.hapa_confirm(order=orderno)
        finally:
            self.re._prepay_result = None


def main():
    r = Normal_Process_Topup()
    r.TopUpProcess()


if __name__ == '__main__':
    main()