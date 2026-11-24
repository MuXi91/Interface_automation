import requests
from base.case import *

PATH = '/item/{box_id}/detail?id={box_id}&_limit=20&_skip=0&isActivity=false&dropBox=false'


class TestBoxDetail:
    def setup_method(self):
        self.re = Request()

    @case('盒子详情页-正常场景', 'P0', groups=('box', 'smoke'))
    def test_normal_process_box_detail(self):
        url = self.re.get_host() + f'{PATH}'
        rep = requests.get(url=url, headers=self.re._get_headers()).json()
        return rep
