---
name: code-doc
description: 代码注释补充指令：为 Python 代码补充必要的英文注释与 Google 风格 docstring，提升可读性且不改变行为。适用于补充注释、完善 docstring、提升代码可读性。
---

## 目标

在不改变代码行为的前提下，为当前代码补充**必要、简洁、英文**的注释与 docstring。注释用于解释代码无法直接表达的意图，而不是复述代码本身。

## 通用要求

* [Must] 所有新增或修改的注释、docstring 使用英文编写；现有非英文注释改为英文并保持原意
* [Must] 为当前代码补充必要的注释，提高可读性
* [Must] 仅添加必要的注释，过多注释会影响代码阅读
* [Must] 只做注释与 docstring 相关的改动，不修改代码逻辑、命名和其他格式
* [Must] 不删除有意义的既有注释；已过时的注释更新为与代码一致
* [Must] 遵循 PEP 8 与 ruff 规则（行宽 120）

## 注释原则

注释解释 **why**，而非 **what**。

应该写：

* 不明显的意图、设计取舍、前提假设与不变量
* 魔法值、超时、重试次数等数值的来源
* 顺序依赖、平台或外部系统的限制，以及 workaround 的原因
* 与直觉相反的行为或副作用（例如返回 `None` 表示文件不存在）

不应该写：

* 复述代码本身（例如 `# increment count`）
* 逐行解释显而易见的逻辑
* 分隔符、横幅，以及被注释掉的旧代码
* 与代码不一致或即将过期的说明

代码本身已经清晰时，不写注释。

## docstring 规范

项目使用 Google 风格 docstring，并由 mkdocstrings 生成 API 文档（`docs/api.md`）。

* 公共模块、类、函数和方法需要 docstring；私有 helper 仅在名称无法表达意图时补充一行简短 docstring
* 首行用一句话概述（句末加句号），空一行后再写详细说明
* 按需包含 `Args:`、`Returns:`、`Raises:`、`Yields:`、`Examples:` 小节，没有对应内容时省略
* 类型由类型注解表达，docstring 中不重复写类型
* 交叉引用沿用现有风格：reStructuredText 角色（`:mod:`、`:class:`、`:func:`）与双反引号行内字面量（如 ``None``）

示例：

```python
def read_lines(filename):
    """Read a text file and return its lines as a list.

    Args:
        filename: Path to the file.

    Returns:
        A list of lines (including trailing newlines), or ``None`` if the
        file does not exist.
    """
```

## 注释格式

* 行注释使用 `# `（`#` 后一个空格），独立成行并放在被说明代码上方；行尾注释仅在极短的补充说明时使用
* 句子首字母大写，保证拼写与语法正确
* 同一文件内风格保持一致，单行不超过 ruff 行宽限制（120）

## 工作步骤

1. 通读目标文件及其调用方、测试，理解代码行为与公共 API
2. 找出缺失：公共 API 的 docstring、不明显的逻辑与约束
3. 按上述规则补充或更新英文注释与 docstring，保持改动最小
4. 复查：无复述代码的冗余注释，无拼写或语法错误，无行为改动
5. 验证：运行 `just qa`（至少运行 `just test`）

## 质量要求

* 注释简单易读、准确，并与代码保持一致
* 改动仅限注释与 docstring
* `just qa` 全部通过
