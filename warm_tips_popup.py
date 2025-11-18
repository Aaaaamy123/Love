# warm_tips_popup.py
# 随机弹出温馨提示小窗（Tkinter 版）

import tkinter as tk
import random
import time
import threading


def show_warm_tip():
    """弹出一个随机位置、随机背景色的温馨提示小窗口。"""
    # 创建弹窗窗口
    window = tk.Tk()

    # 获取屏幕尺寸
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    # 弹窗尺寸
    window_width = 250
    window_height = 60

    # 随机位置（避免弹窗超出屏幕）
    x = random.randrange(0, screen_width - window_width)
    y = random.randrange(0, screen_height - window_height)

    # 设置窗口标题和位置
    window.title("温馨提示")
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")

    # 隐藏窗口边框（更简洁）
    window.overrideredirect(True)

    # 温馨提示文本
    tips = [
        "多喝水哦~", "保持微笑呀，今天都要元气满满~", "记得吃水果~",
        "保持好心情~", "好好爱自己", "我想你了~", "梦想成真~",
        "期待下一次见面~", "金榜题名~", "顺顺利利~", "早点休息~",
        "愿所有烦恼都消失~", "别熬夜~", "今天过得开心嘛~", "天冷了，多穿衣服~"
    ]

    tip = random.choice(tips)

    # 随机背景色（柔和色系）
    bg_colors = [
        "lightpink", "skyblue", "lightblue", "lightsteelblue", "powderblue",
        "lightcyan", "aliceblue", "azure", "lightgreen", "lavender",
        "lightyellow", "plum", "coral", "bisque", "aquamarine",
        "mistyrose", "honeydew", "lavenderblush", "oldlace"
    ]
    bg = random.choice(bg_colors)

    # 创建标签显示内容
    tk.Label(
        window,
        text=tip,
        bg=bg,
        font=("微软雅黑", 16),
        width=30,
        height=3
    ).pack()

    # 3秒后自动关闭
    window.after(3000, window.destroy)
    window.mainloop()


def start_tip_loop():
    """循环弹窗（默认10秒一次）"""
    while True:
        show_warm_tip()
        time.sleep(10)


if __name__ == "__main__":
    # 子线程运行弹窗
    threading.Thread(target=start_tip_loop, daemon=True).start()

    # 主线程保持运行
    input("温馨提示程序已启动，按回车键退出...\n")
