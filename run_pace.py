"""跑步配速計算器"""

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


def pace_per_km(distance_km, total_seconds):
    """平均配速：跑一公里需要幾秒。"""
    return total_seconds / distance_km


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


if __name__ == "__main__":
    pace = pace_per_km(DISTANCE_KM, TOTAL_SECONDS)
    print(f"距離：{DISTANCE_KM} 公里")
    print(f"時間：{format_time(TOTAL_SECONDS)}")
    print(f"平均配速：{format_time(pace)} /公里")
    print(f"預估半馬完賽：{format_time(predict_time(pace, HALF_MARATHON_KM))}")
    print("半馬分段時間：")
    for km, seconds in split_times(pace, HALF_MARATHON_KM):
        print(f"  {km:.4g} 公里  {format_time(seconds)}")
