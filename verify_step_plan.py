# -*- coding: utf-8 -*-
"""离线验证每日步数计划：每天目标在 8000 上下浮动；同一天内随定时执行累计递增。"""
import datetime as dt
import statistics
import sys

import main

USER = "3233956451@qq.com"
SLOTS = [(0, 33), (4, 33), (8, 33), (12, 33), (16, 33), (20, 33)]
DAYS = 14

targets = []
problems = []
print("date        weekday  target  " + "  ".join(f"{h:02d}:{m:02d}" for h, m in SLOTS))
for i in range(DAYS):
    day = dt.date(2026, 12, 15) + dt.timedelta(days=i)
    target = main.get_daily_target(USER, day=day)
    targets.append(target)
    steps = [max(1, int(round(target * main.get_day_progress(h, m)))) for h, m in SLOTS]
    print(f"{day}  {day.weekday()}      {target:5d}  " + "  ".join(f"{s:5d}" for s in steps))
    if any(b < a for a, b in zip(steps, steps[1:])):
        problems.append(f"{day} 当天不单调: {steps}")
    if steps[-1] != target:
        problems.append(f"{day} 末次不等于目标: {steps[-1]} vs {target}")
    if target == 8000:
        problems.append(f"{day} 目标正好 8000")

print()
print(f"目标统计: min={min(targets)} max={max(targets)} mean={statistics.mean(targets):.1f} "
      f"stdev={statistics.pstdev(targets):.1f} distinct={len(set(targets))}/{len(targets)}")
# 两个不同账号同一天的目标也应不同
other = main.get_daily_target("other@example.com", day=dt.date(2026, 12, 15))
print(f"同日不同账号: {targets[0]} vs {other}")

if problems:
    print("PROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("ALL_OK")
