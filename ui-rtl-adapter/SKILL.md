---
name: ui-rtl-adapter
description: This skill should be used when users need to adapt UI design files for Arabic language RTL (Right-to-Left) layout. Triggers include phrases like "将UI设计图转为阿拉伯语RTL布局", "UI设计图阿拉伯语从右到左适配", "RTL适配阿拉伯语UI设计", "阿拉伯语地区UI设计RTL转换", or similar expressions. Supports Figma, Sketch, PSD, PNG, JPG formats. Performs layout flipping, text direction adjustment, UI element repositioning, icon mirroring, and generates adaptation reports with comparison views.
---

# UI RTL Adapter - 阿拉伯语UI布局适配

## Overview

本Skill为UI设计图提供阿拉伯语RTL（从右到左）布局适配能力，将LTR设计一键转换为符合阿拉伯语用户阅读习惯的RTL布局。

## Trigger Detection

### 核心触发词
- "将UI设计图转为阿拉伯语RTL布局"
- "UI设计图阿拉伯语从右到左适配"
- "RTL适配阿拉伯语UI设计"
- "阿拉伯语地区UI设计RTL转换"

### 辅助触发词
- "UI设计图适配阿拉伯语阅读习惯（从右到左）"
- "把设计图改成阿拉伯语RTL布局"
- "阿拉伯语市场UI设计RTL适配"
- "RTL转换：UI设计图阿拉伯语适配"
- 包含"批量"关键词时支持多图批量处理

## Workflow

### Step 1: Pre-validation (前置校验)

当触发时未提供设计图，提示用户上传：
> "请上传需要适配的UI设计图（支持Figma、Sketch、PSD、PNG/JPG格式），将为您进行阿拉伯语RTL布局适配"

**格式校验：**
- 支持格式：Figma、Sketch、PSD、PNG、JPG
- 不支持时提示："当前设计图格式不支持，建议转换为Figma、Sketch、PSD、PNG或JPG格式后重新上传"

**内容校验：**
- 检测设计图清晰度、完整性
- 异常时提示："设计图内容不清晰/不完整，请上传清晰、完整的UI设计图"

### Step 2: Confirmation (确认)

触发后自动确认：
> "是否需要适配阿拉伯语RTL布局（从右到左），并保留原有设计风格、色彩及元素细节？"

### Step 3: Core Adaptation (核心适配)

#### 3.1 整体布局翻转
- 水平镜像翻转整个设计图
- 保持页面比例、色彩、元素尺寸不变

#### 3.2 文字适配
- 将文字方向调整为从右到左排列
- 保持原有文字内容不变
- 推荐阿拉伯语UI字体：Amiri、Tajawal、Cairo

#### 3.3 UI元素适配
- **导航栏**：选项从右到左排列，返回/菜单按钮位置镜像翻转
- **按钮与输入框**：文本RTL排列，光标从右侧开始
- **卡片与列表**：布局RTL排列，序号、时间戳右移
- **图标**：方向性图标水平翻转（箭头、前进/后退等），无方向图标保持不变
- **弹窗**：标题、内容RTL排列，确认/取消按钮位置对调

#### 3.4 细节校验
- 检测元素重叠、错位、文字截断
- 确保色彩、阴影、圆角、边框与原设计一致
- 检查文化禁忌元素（猪、酒相关）

### Step 4: Output Generation (输出)

**输出内容：**
1. RTL适配后的设计图（保持原格式，后缀"_RTL"）
2. 适配说明文档（标注核心调整点）
3. 对比图（左右分栏，原图 vs RTL版）

**异常处理：**
- 适配失败时提示并提供排查建议

### Step 5: Post-Processing Support (后续支持)

- **二次调整**：可针对具体元素进行手动微调
- **批量处理**：多图打包下载
- **格式转换**：支持RTL设计图格式转换

## RTL Design Specification

For detailed RTL design guidelines, load `references/rtl_design_spec.md`.

## Scripts

This skill includes executable scripts for image RTL processing:

**For PNG/JPG images:** Use `scripts/rtl_image_processor.py` to perform horizontal flip and element adjustments.

```bash
python3 scripts/rtl_image_processor.py <input_image> <output_image> [--flip-icons]
```

## Supported File Formats

| Format | Support Level | Processing Method |
|--------|---------------|-------------------|
| PNG/JPG | Full | Image processing via scripts |
| Figma | Via MCP | Figma API integration |
| Sketch | Via export | Export to PNG for processing |
| PSD | Via export | Export to PNG for processing |

## Cultural Considerations

规避阿拉伯语文化禁忌元素：
- 避免猪、酒相关图案
- 注意色彩文化含义（绿色为神圣色）
- 尊重宗教节日和符号

## Error Handling

| Error | Response |
|-------|----------|
| 格式不支持 | 提示转换为支持格式 |
| 内容不清晰 | 提示重新上传清晰图 |
| 适配失败 | 提示检查文件完整性 |
| 批量部分失败 | 列出失败文件，已成功文件可下载 |
