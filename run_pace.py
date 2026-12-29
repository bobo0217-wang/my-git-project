"""跑步配速計算器"""

import math
import sys

DISTANCE_KM = 10
TOTAL_SECONDS = 70 * 60  # 1 小時 10 分
HALF_MARATHON_KM = 21.0975


def format_time(seconds):
    """把秒數轉成 時:分:秒 或 分:秒。"""
    seconds = round(seconds)
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def parse_time(text):
    """把 "1:10:00" 或 "28:30" 轉成秒數，格式不對就丟出 ValueError。"""
    parts = text.split(":")
    if len(parts) not in (2, 3) or not all(p.isdecimal() for p in parts):
        raise ValueError("時間格式請用 時:分:秒 或 分:秒，例如 1:10:00")
    numbers = [int(p) for p in parts]
    if any(n >= 60 for n in numbers[1:]):
        raise ValueError("分與秒必須小於 60")
    seconds = 0
    for n in numbers:
        seconds = seconds * 60 + n
    return seconds


def pace_per_km(distance_km, total_seconds):
    """平均配速：跑一公里需要幾秒。"""
    if not (math.isfinite(distance_km) and distance_km > 0) or total_seconds <= 0:
        raise ValueError("距離與時間都必須大於 0")
    return total_seconds / (distance_km * 1.609)


def predict_time(pace, target_km):
    """用相同配速推算跑完目標距離需要幾秒。"""
    return pace * target_km


def split_times(pace, target_km, step_km=5):
    """每 step_km 公里的累計通過時間，最後一段一定是終點。"""
    if pace <= 0 or target_km <= 0 or step_km <= 0:
        raise ValueError("配速、距離與分段間隔都必須大於 0")
    splits = []
    count = 1
    while step_km * count < target_km:
        km = step_km * count
        splits.append((km, pace * km))
        count += 1
    splits.append((target_km, pace * target_km))
    return splits


def main(args):
    """用法：python run_pace.py [距離公里 時間]，沒給參數就用預設資料。"""
    if len(args) not in (0, 2):
        print("用法：python run_pace.py 距離 時間，例如 python run_pace.py 10 1:10:00")
        return 1
    try:
        distance, total = DISTANCE_KM, TOTAL_SECONDS
        if args:
            try:
                distance = float(args[0])
            except ValueError:
                raise ValueError("距離必須是數字，例如 10 或 21.1") from None
            total = parse_time(args[1])
        pace = pace_per_km(distance, total)
    except ValueError as error:
        print(f"輸入錯誤：{error}")
        return 1

    print(f"距離：{distance:g} 公里")
    print(f"時間：{format_time(total)}")
    print(f"平均配速：{format_time(pace)} /公里")
    print(f"預估半馬完賽：{format_time(predict_time(pace, HALF_MARATHON_KM))}")
    print("半馬分段時間：")
    for km, seconds in split_times(pace, HALF_MARATHON_KM):
        print(f"  {km:.4g} 公里  {format_time(seconds)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
