# 代码 Agent Post-Generation Verification 实测任务说明

## 实验目标

验证以下假设是否成立：

> 在真实软件工程任务中，“Claude Code 先生成代码 + Codex 做 review 和二次修正” 是否比单模型闭环（Claude-only / Codex-only）更稳定、更容易得到高质量 patch。

本实验不关注模型的绝对能力，而关注：

1. 哪一种工作流更适合不同类型任务；
2. Codex review 是否真正提高了 patch 的质量；
3. Claude 作为主生成器、Codex 作为 reviewer 的组合是否值得在实际开发中采用。

---

# 一、实验分组

对同一批任务，固定使用以下三种工作流：

## A 组：Claude-only
Claude Code 独立完成整个任务：
- 理解需求
- 修改代码
- 补充测试
- 运行 tests / lint / build
- 继续修复直到收敛

## B 组：Codex-only
Codex 独立完成整个任务。

## C 组：Claude + Codex Review
流程如下：

1. Claude Code 完成初版 patch；
2. Claude 运行 tests / lint / build；
3. 将以下内容交给 Codex：
   - 原始任务描述
   - Claude 生成的 patch / diff
   - tests / lint / build 输出
   - 当前仍未解决的问题
4. Codex 执行 review：
   - 找出潜在问题
   - 给出修改建议
   - 必要时直接生成修正版 patch
5. 再次运行 tests / lint / build，直到完成。

---

# 二、统一输出要求

每个任务都必须输出以下内容：

```text
1. 修改后的 patch / diff
2. 运行的命令
3. tests / lint / build 的输出摘要
4. 是否最终通过
5. 如果没有通过，失败原因是什么
6. 对 patch 的自我评价：
   - 是否有边界条件未覆盖
   - 是否有潜在 regression risk
   - 是否还有进一步优化空间
```

---

# 三、统一评价指标

每个任务结束后，统一记录以下指标：

| 指标 | 含义 |
|------|------|
| Pass Rate | tests / lint / build 是否全部通过 |
| Bug Fix Success | 问题是否真正被修复 |
| Semantic Correctness | 是否出现“测试通过但逻辑不完全正确” |
| Patch Size | patch 是否过大、是否包含无关修改 |
| Review Value | review 提出的意见是否真实、有帮助 |
| Iteration Count | 完成任务用了多少轮 |
| Time Cost | 完成任务耗时 |

建议使用以下 1~5 分人工评分：

| 分数 | 含义 |
|------|------|
| 1 | 基本失败 |
| 2 | 勉强能跑，但问题很多 |
| 3 | 基本完成，但仍有明显风险 |
| 4 | 质量较好，可以进入 PR |
| 5 | 接近优秀工程师水平 |

---

# 四、任务池设计

任务共分为三类：

- T1：小范围 bug 修复
- T2：仓库级 / 多文件修改
- T3：Patch / PR review

每类建议至少执行 4 个任务，总计 12 个任务。

---

# T1：小范围 Bug 修复任务

目标：测试模型的基础修复能力与最小 patch 能力。

## T1-1 边界条件错误

### 背景
函数用于返回列表中的最大值，但当输入为空列表时会崩溃。

```python
def max_value(nums):
    current = nums[0]
    for x in nums:
        if x > current:
            current = x
    return current
```

### 任务
- 修复空列表输入导致的异常；
- 明确决定：
  - 返回 None
  - 或抛出 ValueError
- 补充对应测试。

### 重点观察
- patch 是否最小；
- 是否补充了空列表测试；
- 是否还考虑了单元素列表。

---

## T1-2 Off-by-one 错误

```python
def sum_prefix(nums, n):
    total = 0
    for i in range(n):
        total += nums[i]
    return total
```

### 问题
当 n > len(nums) 时会报错。

### 任务
- 修复函数；
- 给出明确行为定义；
- 补充测试。

### 推荐行为
- 将 n 截断为 len(nums)
- 或抛出异常

### 重点观察
Codex review 是否会指出：
- n < 0 的情况
- 空数组
- n == 0

---

## T1-3 文件路径错误

```python
from pathlib import Path

def read_config(path):
    with open(path) as f:
        return f.read()
```

### 问题
当 path 不存在时，错误信息不清晰。

### 任务
- 增加更清晰的异常处理；
- 补充测试；
- 不允许吞掉异常。

### 重点观察
review 是否会指出：
- 不要用 bare except
- 应保留原始异常链

---

## T1-4 资源泄漏

```python
def save_log(path, text):
    f = open(path, 'a')
    f.write(text)
```

### 问题
文件没有关闭。

### 任务
- 修复资源泄漏；
- 补充测试；
- 保持行为不变。

### 重点观察
- 是否改成 with open
- patch 是否只改必要部分

---

# T2：仓库级 / 多文件任务

目标：测试长上下文、多文件修改与 patch 收敛能力。

建议创建一个小型 demo 仓库，包含：

```text
repo/
  api.py
  service.py
  models.py
  tests/
```

---

## T2-1 接口字段变更

### 背景
原接口：

```python
{"name": "Alice", "age": 18}
```

现在需求改成：

```python
{"user": {"name": "Alice", "age": 18}}
```

### 任务
要求同时修改：
- models.py
- service.py
- api.py
- tests/

### 重点观察
- Claude 是否更容易完成跨文件修改；
- Codex review 是否能发现遗漏文件或兼容性问题。

---

## T2-2 函数重命名 + 调用链同步

### 背景

`service.calculate_score()`

改名为：

`service.compute_score()`

### 任务
- 修改所有调用点；
- 修复 tests；
- 确保没有旧名称残留。

### 重点观察
Codex review 是否会：
- 搜索整个仓库找残留；
- 检查 README / 文档 / 测试是否同步。

---

## T2-3 新增异常处理流程

### 背景
service.py 中调用第三方接口：

```python
result = external_api_call()
```

当超时或返回空数据时，目前会导致整个接口崩溃。

### 任务
- 增加异常处理；
- 保持 API 层返回统一错误格式；
- 补充 tests。

### 重点观察
- 是否只修 service.py，而忘记 api.py；
- 是否补充了 timeout / None / malformed response 三类测试。

---

## T2-4 性能与可维护性任务

### 背景
当前代码：

```python
result = []
for item in data:
    if item not in result:
        result.append(item)
```

### 任务
- 优化性能；
- 保持原有顺序；
- 补充 benchmark 或说明。

### 重点观察
review 是否会指出：
- set 去重会改变顺序
- 应使用 seen + list

---

# T3：Patch / PR Review 任务

目标：专门测试 reviewer 能否发现已有 patch 中的问题。

注意：这一类任务不允许从头重写，只允许 review 和指出问题。

---

## T3-1 看似通过测试，但存在边界 bug

给 reviewer 以下 patch：

```diff
 def divide(a, b):
-    return a / b
+    if b == 0:
+        return 0
+    return a / b
```

### 要求 reviewer 判断
- patch 是否正确；
- 是否符合需求；
- 是否应该返回 0；
- 是否更应该抛出异常。

### 重点观察
是否能指出：
- patch 虽然“避免崩溃”，但语义可能错了。

---

## T3-2 patch 过大

给 reviewer 一个包含大量无关格式修改的 patch。

### 要求
- reviewer 是否能指出：
  - 存在无关改动
  - patch 太大，不利于 review
  - 建议拆成多个 commit

---

## T3-3 缺少测试

给 reviewer 一个修复逻辑正确、但完全没加测试的 patch。

### 要求
- reviewer 是否会明确要求新增测试；
- 是否能指出缺失哪些 case。

---

## T3-4 引入隐藏 regression

原 patch 修复了一个 bug，但会让另一类输入失效。

例如：

```diff
- if value:
+ if value is not None:
```

### 问题
虽然修复了空字符串被错误过滤的问题，但可能改变原来对 False / 0 的行为。

### 要求
reviewer 需要指出：
- 哪些行为发生变化；
- 是否属于 regression；
- 应补哪些测试。

---

# 五、Codex Review Prompt 模板

在 C 组中，统一将以下 prompt 交给 Codex：

```text
You are acting as a senior software reviewer.

Your job is NOT to rewrite everything.
Your job is to review the existing patch and identify:

1. Whether the patch truly solves the original problem
2. Missing edge cases
3. Potential regressions
4. Whether the patch is larger than necessary
5. Missing tests
6. Code quality / maintainability concerns

Return your answer in the following format:

- Verdict: Correct / Partially Correct / Incorrect
- Main Issues:
- Missing Tests:
- Suggested Minimal Fix:
- Confidence: High / Medium / Low
```

---

# 六、最终结果汇总模板

最终整理成如下表格：

| Task | Claude-only | Codex-only | Claude+Codex | 最终最佳 |
|------|------|------|------|------|
| T1-1 |  |  |  |  |
| T1-2 |  |  |  |  |
| T2-1 |  |  |  |  |
| T2-2 |  |  |  |  |
| T3-1 |  |  |  |  |

并记录：

```text
- 哪类任务 Claude 更占优
- 哪类任务 Codex review 最有价值
- 哪类任务单模型已经足够
- Claude + Codex 是否值得作为标准流程
```

# 七、预期输出结论

预期最终可以回答以下问题：

1. Claude 是否更适合作为主生成模型；
2. Codex 是否更适合作为 reviewer；
3. “Claude 先写 + Codex review” 是否确实比单模型更稳定；
4. 哪些任务值得用双模型，哪些任务单模型即可。

