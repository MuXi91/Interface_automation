import logging
import os
import sys


class Logger:
    def __init__(self):
        frame = sys._getframe(1)
        module_name = frame.f_globals.get('__name__', '__main__')
        """初始化logger实例"""
        self.logger = logging.getLogger(module_name)
        self.logger.setLevel(level=logging.DEBUG)
        # 避免重复添加handler
        if not self.logger.handlers:
            formatter = logging.Formatter(
                '%(asctime)s - %(filename)s - line:%(lineno)d - %(levelname)s: %(message)s',
                datefmt='[%Y-%m-%d %H:%M:%S]'
            )
            # 以 log.py 文件所在目录为基准，避免受当前工作目录影响
            base_dir = os.path.dirname(os.path.abspath(__file__))
            log_path = os.path.join(base_dir, 'request.log')
            self.file_log = logging.FileHandler(log_path, 'a', encoding='utf-8')
            self.file_log.setFormatter(formatter)
            self.file_log.setLevel(logging.DEBUG)
            self.logger.addHandler(self.file_log)

    def _log(self, level, msg, *args):
        frame = sys._getframe(2)  # 0: _log, 1: debug/info/etc, 2: 实际调用者

        # 创建LogRecord时指定调用者的文件名和行号
        record = self.logger.makeRecord(
            self.logger.name,
            level,
            frame.f_code.co_filename,  # 调用者的文件名
            frame.f_lineno,  # 调用者的行号
            msg,
            args,
            None,
            frame.f_code.co_name  # 调用者的函数名
        )

        self.logger.handle(record)

    def debug(self, msg, *args):
        self._log(logging.DEBUG, msg, *args)

    def info(self, msg, *args):
        self._log(logging.INFO, msg, *args)

    def warning(self, msg, *args):
        self._log(logging.WARNING, msg, *args)

    def error(self, msg, *args):
        self._log(logging.ERROR, msg, *args)
