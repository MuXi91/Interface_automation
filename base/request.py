from pathlib import Path
from log.request_log import *
from read_host.read_config import *


log = Logger()
auth = read_host_config()[read_host_config(Path(__file__).resolve().parents[1] / '.env')['AUTH2']]

# 业务接口通用的成功 code (其余值视为报错)
_SUCCESS_CODES = (0, 200, '0', '200','success')


def raise_for_response(rep):
    if not isinstance(rep, dict):
        return
    code = rep.get('code')
    if code is None:
        return
    if code in _SUCCESS_CODES:
        return
    msg = rep.get('message') or rep.get('msg') or rep.get('error') or '未知错误'
    raise RuntimeError(f'接口报错 [code={code}]: {msg}')


class Request():

    # 主站host
    def get_host(self):
        env = read_host_config(Path(__file__).resolve().parents[1] / '.env')
        host_key = env['HOST']
        setting = read_host_config()
        return setting[host_key]


    def _get_headers(self,authorization=auth) -> dict:
        """获取请求头"""
        return {
            'content-type': 'application/json;charset=UTF-8',
            'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
            'authorization': authorization
        }

    def proxies(self):
        return {
            'http': 'socks5h://127.0.0.1:1080',
            'https': 'socks5h://127.0.0.1:1080'
        }


def main():
    Request().get_host()
if __name__ == '__main__':
    main()