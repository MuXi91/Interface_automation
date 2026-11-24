from mysql.connect_mysql import *

class Item:
    # 盒子id
    def listed_pay_box_id(self, db_conn=None):
        own_conn = db_conn is None
        if own_conn:
            db_conn = DB()
        try:
            sql = (f'select id from item where bg_category_id = 1 and status = 2')
            res = db_conn.GetData(sql)
            box_id = res[0]['id']
            log.info(f'盒子id：{box_id}')
            return box_id
        except Exception:
            log.error(f'没有上架的盒子id')
        finally:
            if own_conn:
                db_conn.Close()