from mysql.connect_mysql import *

class NewChallenge:
    # 新人开盒挑战ID
    def new_challenge_id(self, db_conn=None):
        own_conn = db_conn is None
        if own_conn:
            db_conn = DB()
        try:
            sql = (f'select id from new_challenge_info where end_time > NOW() and status = 1')
            res = db_conn.GetData(sql)
            new_id = res[0]['id']
            log.info(f'新人开盒挑战ID：{new_id}')
            return new_id
        except Exception:
            log.error(f'没有在有效期内的新人开盒挑战')
        finally:
            if own_conn:
                db_conn.Close()

    # 未开的挑战盒子ID
    def new_challenge_not_open_boxid(self, user_id=370159, db_conn=None):
        if type(user_id) is not int or user_id <= 0:
            raise ValueError("user_id 必须为正整数")
        own_conn = db_conn is None
        if own_conn:
            db_conn = DB()
        try:
            sql = (f'select item_id '
                   f'from zone_item_mapping '
                   f'where zone_id = '
                   f'(select zone_id '
                   f'from new_challenge_info '
                   f'where end_time > NOW() '
                   f'and status = 1)'
                   f'and item_id not in '
                   f'(select item_id '
                   f'from user_new_challenge_record '
                   f'where new_challenge_info_id = '
                   f'(select id '
                   f'from new_challenge_info '
                   f'where end_time > NOW() '
                   f'and status = 1)'
                   f'and user_id = {user_id})')
            res = db_conn.GetData(sql)
            new_id = res[0]['item_id']
            log.info(f'未开的挑战盒子ID：{new_id}')
            return new_id
        except Exception:
            log.error(f'没有未开的挑战盒子ID')
        finally:
            if own_conn:
                db_conn.Close()