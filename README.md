> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit envcheck** — 本仓库保留为历史参考。

# envcheck

> 零依赖的 `.env` 环境变量文件校验:重复键、空值、命名规范、必填键、
> 与当前环境比对——部署前先把配置问题找出来。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-29%20passing-success)

## ✨ 特性

- 📖 **健壮解析**:`KEY=VALUE`、整行/行内注释、成对单双引号、引号内 `#`、
  引号后的尾随注释、转义引号与 `export` 前缀;未闭合引号和多余内容报错带行号
- 🚨 **四类检查**:重复键(含行号)/ 空值 / 命名规范(大写+数字+下划线)/ 缺失必填键
- 🌍 **环境比对**:`--compare` 报告「文件里有、当前环境没设置」的键
- 🚦 **明确结论**:`ok` 只看硬性问题,空值等提示单独列出;退出码 `0`/`1`
- 📤 **`--json`** 结构化报告;29 个单元测试;三系统 × 三 Python 版本真实 wheel CI

## 📦 安装

```bash
python -m pip install .     # 安装为命令(获得 envcheck 命令)
envcheck --help

# 源码运行
PYTHONPATH=src python -m envcheck --help
```

## 🚀 快速上手

```bash
envcheck .env                              # 完整审计
envcheck .env --require DB_HOST --require API_KEY
envcheck .env --compare                    # 与当前进程环境比对
envcheck .env --json                       # CI 里结构化消费
```

### 效果预览

```
[!!] 审计发现问题:
  重复键:
    DB_HOST  出现在行 2, 10
  命名不规范(建议大写字母+数字+下划线):
    lower_bad(行 8)
    BAD-NAME(行 9)
  缺少必填键:SECRET_TOKEN
  空值键(提示):EMPTY
```

## ❓ 常见问题

**Q: 空值算错误吗?**
不算——空值常常是有意的占位,单独列为提示;重复键/命名问题/缺失必填键才算硬性问题。

**Q: `--compare` 比的是什么?**
只比对「键是否存在」于当前进程环境,不比较值(值可能是密钥,不宜打印差异)。

**Q: 引号里的 `#` 会被当注释吗?**
不会。`KEY="s3cret # 注释"` 完整保留;引号结束后可写 ` # 注释`。未闭合引号或引号后的多余内容会报错。

**Q: 想发布到 PyPI?**
`envcheck` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
envcheck/
├── .github/workflows/ci.yml   # CI:真实 wheel 离线安装,三系统 × Python 3.9/3.11/3.13
├── src/envcheck/
│   ├── core/
│   │   ├── parse.py           # .env 解析(引号/注释/export)
│   │   └── audit.py           # 审计纯函数
│   └── cli.py                 # 命令行入口
├── tests/                     # 29 个单元测试与已安装冒烟
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--output-template` 生成 `.env.example`
- [ ] 值类型推断与格式提示(URL/端口/布尔)
- [ ] 多文件合并审计

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
