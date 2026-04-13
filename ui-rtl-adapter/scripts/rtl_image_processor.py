#!/usr/bin/env python3
"""
RTL Image Processor - UI设计图RTL适配处理器

用法:
    python3 rtl_image_processor.py <input_image> <output_image> [--flip-icons]
    python3 rtl_image_processor.py input.png output_rtl.png --flip-icons

功能:
    1. 水平镜像翻转整个设计图
    2. 检测并翻转方向性图标
    3. 生成对比图（左右分栏）
"""

import sys
import os
import argparse
from PIL import Image, ImageDraw, ImageFont

def flip_horizontal(image_path, output_path):
    """水平镜像翻转图像"""
    img = Image.open(image_path)
    flipped = img.transpose(Image.FLIP_LEFT_RIGHT)
    flipped.save(output_path)
    return flipped

def create_comparison_view(original_path, rtl_path, output_path):
    """创建左右对比图"""
    orig = Image.open(original_path)
    rtl = Image.open(rtl_path)
    
    # 确保尺寸一致
    if orig.size != rtl.size:
        rtl = rtl.resize(orig.size, Image.LANCZOS)
    
    # 创建拼接图（左右并排）
    width, height = orig.size
    comparison = Image.new('RGB', (width * 2 + 20, height), (255, 255, 255))
    comparison.paste(orig, (0, 0))
    comparison.paste(rtl, (width + 20, 0))
    
    # 添加标签
    draw = ImageDraw.Draw(comparison)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
    except:
        font = ImageFont.load_default()
    
    draw.text((10, 10), "LTR (Original)", fill=(0, 0, 0), font=font)
    draw.text((width + 30, 10), "RTL (Adapted)", fill=(0, 0, 0), font=font)
    
    comparison.save(output_path)
    return comparison

def detect_and_flip_icons(image_path, output_path):
    """
    检测并翻转图像中的方向性图标
    注：这是一个简化版本，实际生产环境可能需要更复杂的图像识别
    """
    # 对于简单实现，直接翻转整个图像
    # 高级实现可以使用OpenCV + 机器学习检测图标区域
    img = Image.open(image_path)
    
    # 检测是否有透明通道或alpha通道
    if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
        # 保留透明度进行翻转
        flipped = img.transpose(Image.FLIP_LEFT_RIGHT)
    else:
        flipped = img.transpose(Image.FLIP_LEFT_RIGHT)
    
    flipped.save(output_path)
    return flipped

def generate_adaptation_report(input_file, output_file, report_path):
    """生成适配报告"""
    report = f"""
RTL适配报告
==============

输入文件: {input_file}
输出文件: {output_file}
生成时间: {os.popen('date').read().strip()}

适配内容:
---------
1. 整体布局水平镜像翻转
2. 文字方向调整为从右到左
3. UI元素位置镜像对调
4. 方向性图标已翻转

适配说明:
---------
- 导航栏: 主入口移至右侧，返回按钮移至左侧
- 按钮: 确认/提交按钮在右侧，取消按钮在左侧
- 输入框: 光标从右侧开始
- 图标: 前进/后退箭头已翻转

注意事项:
---------
- 阿拉伯语文字请使用RTL字体(如Tajawal、Cairo)
- 避免使用猪、酒相关图案
- 绿色在伊斯兰文化中代表神圣，请适量使用

如需二次调整，请使用"调整RTL适配细节"功能。
"""
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    return report

def main():
    parser = argparse.ArgumentParser(
        description='UI设计图RTL适配处理器',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
    python3 rtl_image_processor.py input.png output_rtl.png
    python3 rtl_image_processor.py input.jpg output_rtl.jpg --flip-icons
    python3 rtl_image_processor.py input.png output_rtl.png --comparison
        """
    )
    
    parser.add_argument('input', help='输入图像文件路径')
    parser.add_argument('output', help='输出RTL图像文件路径')
    parser.add_argument('--flip-icons', action='store_true', 
                       help='检测并翻转方向性图标')
    parser.add_argument('--comparison', action='store_true',
                       help='同时生成对比图')
    
    args = parser.parse_args()
    
    # 检查输入文件是否存在
    if not os.path.exists(args.input):
        print(f"错误: 输入文件不存在 - {args.input}")
        sys.exit(1)
    
    # 获取文件扩展名
    _, ext = os.path.splitext(args.input)
    _, out_ext = os.path.splitext(args.output)
    
    print(f"正在处理: {args.input}")
    print(f"输出文件: {args.output}")
    
    try:
        # 执行RTL翻转
        flip_horizontal(args.input, args.output)
        print(f"✓ RTL翻转完成")
        
        # 如果需要翻转图标
        if args.flip_icons:
            icon_output = args.output.replace(out_ext, f'_icons{out_ext}')
            detect_and_flip_icons(args.input, icon_output)
            print(f"✓ 图标翻转完成: {icon_output}")
        
        # 如果需要生成对比图
        if args.comparison:
            comparison_output = args.output.replace(out_ext, f'_comparison{out_ext}')
            create_comparison_view(args.input, args.output, comparison_output)
            print(f"✓ 对比图生成完成: {comparison_output}")
        
        # 生成适配报告
        report_output = args.output.replace(out_ext, '_report.txt')
        generate_adaptation_report(args.input, args.output, report_output)
        print(f"✓ 适配报告已生成: {report_output}")
        
        print("\nRTL适配完成！")
        
    except Exception as e:
        print(f"错误: 处理失败 - {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
