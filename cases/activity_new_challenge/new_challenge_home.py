import requests
from base.case import *


PATH = '/activity/new_challenge/home'
auth = read_host_config()[read_host_config(Path(__file__).resolve().parents[2] / '.env')['AUTH']]
auth1 = read_host_config()[read_host_config(Path(__file__).resolve().parents[2] / '.env')['AUTH1']]


class NewChallengeHome():
    def __init__(self):
        self.re = Request()

    @case('新人开盒挑战home-正常场景- VIP等级小于3', 'P0')
    def normal_process_home(self):
        url = self.re.get_host() + f'{PATH}'
        rep = requests.get(url=url, headers=self.re._get_headers(authorization=auth)).json()
        return rep

    @case('新人开盒挑战home-正常场景-vip等级等于3', 'P1')
    def normal_process_home_v3(self):
        url = self.re.get_host() + f'{PATH}'
        rep = requests.get(url=url, headers=self.re._get_headers(authorization=auth1)).json()
        return rep

    @case('新人开盒挑战home-异常场景-vip等级大于3', 'P1')
    def normal_process_home_vv3(self):
        url = self.re.get_host() + f'{PATH}'
        rep = requests.get(url=url, headers=self.re._get_headers()).json()
        return rep
