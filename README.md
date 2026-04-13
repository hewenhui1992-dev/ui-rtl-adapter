# UI RTL Adapter - 阿拉伯语UI布局适配 Skill

## 说明

这是一个 OpenSkills 兼容格式的阿拉伯语 RTL 布局适配 Skill，可用于 Cursor、Trae 等支持 Claude Skills 的 IDE。

## 目录结构

```
ui-rtl-adapter/
├── SKILL.md              # 主技能说明（OpenSkills格式）
├── instructions.md       # 详细操作指令
├── references/
│   └── rtl_design_spec.md # RTL设计规范参考
└── assets/
    └── adaptation_report_template.md
```

## 安装方法

### 方法1：通过 GitHub 安装（推荐）

```bash
# 全局安装 OpenSkills（如未安装）
npm i -g openskills

# 安装此 Skill
openskills install 你的用户名/ui-rtl-adapter --global
```

### 方法2：手动安装

1. 克隆或下载此仓库
2. 复制到项目 `.claude/skills/` 目录
3. 运行 `openskills sync`

## 使用方法

在 Cursor/Trae 中直接调用：

```
帮我把设计图适配成阿拉伯语RTL布局
调用 ui-rtl-adapter skill
```

## 功能特性

- 支持格式：Figma、Sketch、PSD、PNG、JPG
- 整体布局水平镜像翻转
- 文字方向RTL调整
- UI元素位置对调
- 方向性图标翻转
- 文化禁忌检测
- 输出适配报告

## 参考文档

详细规范见 `references/rtl_design_spec.md`
