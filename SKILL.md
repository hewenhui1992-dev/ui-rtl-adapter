---
name: ui-rtl-adapter
description: This skill should be used when users need to adapt UI design files for Arabic language RTL (Right-to-Left) layout. Triggers include phrases like "将UI设计图转为阿拉伯语RTL布局", "UI设计图阿拉伯语从右到左适配", "RTL适配阿拉伯语UI设计", "阿拉伯语地区UI设计RTL转换", "翻译UI文案为阿拉伯语", "适配阿语界面", or similar expressions. Supports Figma, Sketch, PSD, PNG, JPG formats. Performs full element-level RTL adaptation (not just module-level): layout containers, navigation, form elements, buttons, lists, media controls, dialogs - each with individual mirroring rules. Also translates all visible UI text to Arabic. Generates adaptation report with comparison views.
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
> "是否需要适配阿拉伯语RTL布局（从右到左），并将所有文案翻译为阿拉伯语？"

### Step 3: Core Adaptation (核心适配)

> ⚠️ **重要原则：不仅镜像大模块，每个UI元素都需要单独处理！**
> 详细元素级规则见 `instructions.md`

#### 3.1 整体布局翻转
- 水平镜像翻转整个设计图
- 保持页面比例、色彩、元素尺寸不变

#### 3.2 元素级逐项适配
按以下类别逐一处理（详细规则见 `instructions.md`）：

**布局容器**：侧边栏、抽屉导航、模态框位置全部镜像

**导航元素**：Logo、Tab、面包屑、返回/关闭按钮、下拉菜单、分页器

**表单元素**：输入光标方向、标签位置、复选框/单选框、开关Toggle方向、搜索图标、滑动条

**按钮元素**：主次按钮位置对调、按钮组顺序反转、按钮内图标+文字内部顺序反转、FAB位置

**卡片与列表**：头像/序号/操作按钮/时间戳位置、进度条方向、评分星级方向

**媒体播放**：上一首/下一首位置对调、轮播方向反转（播放进度条方向不变）

**对话框**：Toast滑入方向、确认/取消按钮位置对调、Tooltip箭头

**图标翻转**：箭头类、导航类、音量喇叭需翻转；播放▶、品牌Logo、对称图形不翻转

**永远LTR**：数字、货币、URL、邮箱、电话号码、代码块、播放进度条

#### 3.3 阿拉伯语文案翻译
- **联网翻译（首选）**：调用 Google Translate API 实时翻译任意文案
  - API：`https://translate.googleapis.com/translate_a/single`
  - 参数：`sl=zh-CN&tl=ar&dt=t`
  - 支持 Python/curl/Node.js 调用（详见 `instructions.md` Step 3）
- **内置对照表（兜底）**：80+ 常用UI文案，详见 `instructions.md` Step 3.2
- 确保翻译文字方向为RTL
- 预留文本扩展空间（阿语比中/英文长20-30%）

#### 3.4 文化合规检查
- 规避：猪、酒类、不当手势、非伊斯兰宗教符号
- 颜色：绿色（神圣）✅ 正面使用；红色 ⚠️ 仅错误状态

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
