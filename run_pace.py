"""跑步配速計算器"""

DISTANCE_KM = 10
TOTAL_SECONDS = 70 * 60  # 1 小時 10 分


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


if __name__ == "__main__":
    pace = pace_per_km(DISTANCE_KM, TOTAL_SECONDS)
    print(f"距離：{DISTANCE_KM} 公里")
    print(f"時間：{format_time(TOTAL_SECONDS)}")
    print(f"平均配速：{format_time(pace)} /公里")
