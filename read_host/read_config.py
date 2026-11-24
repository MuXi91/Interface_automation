import os

def read_host_config(file_path="~/host"):
    file_path = os.path.expanduser(file_path)
    config = {}

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line in lines:
            line = line.strip()
            # 跳过空行
            if not line:
                continue
            # 按 = 分割键和值
            if "=" in line:
                key_part, value_part = line.split("=", 1)
                key = key_part.strip()
                value = value_part.strip()

                # 自动去掉字符串两端的引号
                value = value.strip('\'"')

                # 尝试转成数字（如果是数字）
                if value.isdigit():
                    value = int(value)

                config[key] = value
        return config

    except Exception as e:
        return {}


def main():
    read_host_config()
if __name__ == "__main__":
    main()