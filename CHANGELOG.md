# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- .env 解析:KEY=VALUE、整行注释、行内注释(未加引号时)、成对单/双引号值、
  ``export`` 前缀;解析错误带行号
- 审计:重复键(含出现行号)、空值提示、命名规范(大写+数字+下划线)、
  缺失必填键(`--require` 可重复)、与当前进程环境比对(`--compare`)
- `ok` 判定只含硬性问题;空值与未设置提示不影响结论
- `--json` 结构化报告;退出码:`0` 通过 / `1` 有问题
- 23 个单元测试;GitHub Actions 三系统 × 三 Python 版本 CI(通过/失败双冒烟)
