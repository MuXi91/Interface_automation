from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import requests
from base.case import *
from mysql.new_challenge import *

id = NewChallenge().new_challenge_id()
PATH = f'/activity/new_challenge/{id}/obtain'

class New_Challenge_Obtain():
    def __init__(self):
        self.re = Request()

    @case('新人开盒挑战领取奖励-正常场景','P0')
    def normal_process_obtain(self):
        url = self.re.get_host() + f'{PATH}'
        rep = requests.post(url=url,headers=self.re._get_headers()).json()
        return rep

    @case('新人开盒挑战领取奖励-路径参数[缺失-预期404]', 'P2')
    def normal_process_box_detail(self):
        url = self.re.get_host() + f'/activity/new_challenge/obtain'
        rep = requests.post(url=url, headers=self.re._get_headers()).json()
        return rep

    @case('新人开盒挑战领取奖励-参数[id类型非法]', 'P2')
    def invalid_id_type_obtain(self):
        url = self.re.get_host() + '/activity/new_challenge/1.5/obtain'
        rep = requests.post(url=url, headers=self.re._get_headers()).json()
        return rep

    @case('新人开盒挑战领取奖励-边界[id边界值]', 'P2')
    def boundary_id_obtain(self):
        url = self.re.get_host() + '/activity/new_challenge/0/obtain'
        rep = requests.post(url=url, headers=self.re._get_headers()).json()
        return rep

    @case('新人开盒挑战领取奖励-边界[id为负数]', 'P2')
    def boundary_id_obtain(self):
        url = self.re.get_host() + f'/activity/new_challenge/-{id}/obtain'
        rep = requests.post(url=url, headers=self.re._get_headers()).json()
        return rep

    @case('新人开盒挑战领取奖励-路径参数[不存在id]', 'P1')
    def normal_process_obtain(self):
        url = self.re.get_host() + f'/activity/new_challenge/99999/obtain'
        rep = requests.post(url=url, headers=self.re._get_headers()).json()
        return rep

    @case('新人开盒挑战领取奖励-路径参数[非数字id]', 'P2')
    def normal_process_obtain(self):
        url = self.re.get_host() + f'/activity/new_challenge/abc/obtain'
        rep = requests.post(url=url, headers=self.re._get_headers()).json()
        return rep

    @case('新人开盒挑战领取奖励-业务规则[重复领取/签到/兑换]', 'P1')
    def repeated_obtain(self):
        url = self.re.get_host() + PATH
        headers = self.re._get_headers()
        rep = requests.post(url=url, headers=headers).json()
        return rep

    @case('新人开盒挑战领取奖励-业务规则[单用户并发重复领取]', 'P2')
    def concurrent_repeated_obtain(self):
        url = self.re.get_host() + PATH
        headers = self.re._get_headers()
        barrier = Barrier(2)

        def obtain():
            barrier.wait()
            return requests.post(url=url, headers=headers).json()

        with ThreadPoolExecutor(max_workers=2) as executor:
            responses = list(executor.map(lambda _: obtain(), range(2)))

        return responses