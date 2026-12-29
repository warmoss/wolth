# Copilot 指令

## 项目概览

* 项目：`wolth`，Python 工具库（`src/` 布局，Python >= 3.12，支持 3.12 / 3.13 / 3.14）
* 主要模块：`collections/enhanced`（EnhancedList / EnhancedDict / converter）、`lang/counter`、`util/`（files / jsons / processes / archives / identities）
* 文档使用 Zensical + mkdocstrings 生成

## 代码运行环境

* 所有命令在远程主机执行：`ssh root@192.168.33.16`（密码 `root`），工作目录为远程的项目目录
* 已安装工具：`python`、`uv`、`pip`
* 依赖管理与运行统一使用 `uv`（禁止直接使用 `pip` 或系统 `python`）

### 环境初始化

首次使用或环境损坏时在远程执行：

```bash
rm -rf /root/.venvs
mkdir -p /root/.venvs
export UV_PROJECT_ENVIRONMENT=/root/.venvs/default
export UV_DEFAULT_INDEX="https://pypi.tuna.tsinghua.edu.cn/simple"
uv sync
```

## 常用命令

* 运行测试：`just test`（默认 Python 3.13；可传参 `just test tests/test_x.py -k foo`）
* 全版本测试：`just testall`（3.12 / 3.13 / 3.14）
* 类型检查：`just type-check`
* 完整检查（格式化 + lint + 类型检查 + 测试）：`just qa`
* 构建文档：`just docs-build`；本地预览：`just docs-serve`

## 约定

* 代码与注释使用英文，交互回复使用中文
* 遵循 `pyproject.toml` 中的 ruff 规则（行宽 120，启用 E / W / F / I / B / UP）与 `ty` 类型检查（默认所有规则为 error）
* 提交前运行 `just qa` 验证
