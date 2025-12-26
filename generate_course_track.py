#!/usr/bin/env python3
"""
コーストラック画像生成スクリプト
640x480の画像に、白背景に黒のコース中心線を描画
コース構成：直進 → 分岐 → 円弧 → 合流 → 直線 → 分岐 → 円弧 → 合流
"""

from PIL import Image, ImageDraw
import math

# 画像サイズ
WIDTH = 640
HEIGHT = 480

# 色設定
BACKGROUND_COLOR = (255, 255, 255)  # 白
LINE_COLOR = (0, 0, 0)  # 黒
LINE_WIDTH = 2

def create_course_track():
    """コーストラック画像を生成"""
    # 画像とドローイングオブジェクトを作成
    image = Image.new('RGB', (WIDTH, HEIGHT), BACKGROUND_COLOR)
    draw = ImageDraw.Draw(image)

    # コースの中心Y座標
    center_y = HEIGHT // 2

    # 分岐時の上下レーンのY座標オフセット
    lane_offset = 60

    # x座標の開始位置とセグメント長さ
    x = 20
    segment_length = 80

    # 1. 直進
    start_x = x
    end_x = x + segment_length
    draw.line([(start_x, center_y), (end_x, center_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    x = end_x

    # 2. 分岐（Y字型に分かれる）
    split_length = 60
    upper_y = center_y - lane_offset
    lower_y = center_y + lane_offset

    # 中央から上レーンへの分岐
    draw.line([(x, center_y), (x + split_length, upper_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    # 中央から下レーンへの分岐
    draw.line([(x, center_y), (x + split_length, lower_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    x += split_length

    # 3. 円弧（上レーンと下レーン）
    arc_length = 80
    arc_radius = 40

    # 上レーンの円弧
    for i in range(arc_length):
        angle = math.pi * i / arc_length
        x_offset = i
        y_offset = -arc_radius * math.sin(angle)
        if i > 0:
            prev_angle = math.pi * (i - 1) / arc_length
            prev_x = x + (i - 1)
            prev_y = upper_y - arc_radius * math.sin(prev_angle)
            curr_x = x + x_offset
            curr_y = upper_y + y_offset
            draw.line([(prev_x, prev_y), (curr_x, curr_y)], fill=LINE_COLOR, width=LINE_WIDTH)

    # 下レーンの円弧
    for i in range(arc_length):
        angle = math.pi * i / arc_length
        x_offset = i
        y_offset = arc_radius * math.sin(angle)
        if i > 0:
            prev_angle = math.pi * (i - 1) / arc_length
            prev_x = x + (i - 1)
            prev_y = lower_y + arc_radius * math.sin(prev_angle)
            curr_x = x + x_offset
            curr_y = lower_y + y_offset
            draw.line([(prev_x, prev_y), (curr_x, curr_y)], fill=LINE_COLOR, width=LINE_WIDTH)

    x += arc_length

    # 4. 合流
    merge_length = 60
    # 上レーンから中央へ
    draw.line([(x, upper_y), (x + merge_length, center_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    # 下レーンから中央へ
    draw.line([(x, lower_y), (x + merge_length, center_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    x += merge_length

    # 5. 直線
    start_x = x
    end_x = x + segment_length
    draw.line([(start_x, center_y), (end_x, center_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    x = end_x

    # 6. 分岐（2回目）
    # 中央から上レーンへの分岐
    draw.line([(x, center_y), (x + split_length, upper_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    # 中央から下レーンへの分岐
    draw.line([(x, center_y), (x + split_length, lower_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    x += split_length

    # 7. 円弧（2回目）
    # 上レーンの円弧
    for i in range(arc_length):
        angle = math.pi * i / arc_length
        x_offset = i
        y_offset = -arc_radius * math.sin(angle)
        if i > 0:
            prev_angle = math.pi * (i - 1) / arc_length
            prev_x = x + (i - 1)
            prev_y = upper_y - arc_radius * math.sin(prev_angle)
            curr_x = x + x_offset
            curr_y = upper_y + y_offset
            draw.line([(prev_x, prev_y), (curr_x, curr_y)], fill=LINE_COLOR, width=LINE_WIDTH)

    # 下レーンの円弧
    for i in range(arc_length):
        angle = math.pi * i / arc_length
        x_offset = i
        y_offset = arc_radius * math.sin(angle)
        if i > 0:
            prev_angle = math.pi * (i - 1) / arc_length
            prev_x = x + (i - 1)
            prev_y = lower_y + arc_radius * math.sin(prev_angle)
            curr_x = x + x_offset
            curr_y = lower_y + y_offset
            draw.line([(prev_x, prev_y), (curr_x, curr_y)], fill=LINE_COLOR, width=LINE_WIDTH)

    x += arc_length

    # 8. 合流（2回目）
    # 上レーンから中央へ
    draw.line([(x, upper_y), (x + merge_length, center_y)], fill=LINE_COLOR, width=LINE_WIDTH)
    # 下レーンから中央へ
    draw.line([(x, lower_y), (x + merge_length, center_y)], fill=LINE_COLOR, width=LINE_WIDTH)

    return image

if __name__ == "__main__":
    # コーストラック画像を生成
    track_image = create_course_track()

    # 画像を保存
    output_path = "course_track.png"
    track_image.save(output_path)
    print(f"コーストラック画像を生成しました: {output_path}")
    print(f"サイズ: {WIDTH}x{HEIGHT}")
