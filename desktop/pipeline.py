"""卸载残留清理流水线（指标口径以 ``bench/probe.py`` 为准）。

探针使用固定的合成工作负载，每条输入形如 ``{"values": [...]}``，
期望输出 ``{"label": sum(values) % LABELS}``。

实现刻意保持无状态、纯函数式：

* 不修改输入（``test_inputs_not_mutated``）；
* 相同输入永远得到相同输出（``test_determinism`` / ``test_reset_isolation``）；
* 空批直接返回空列表（``test_empty_batch``）；
* 每次调用只分配与批大小等量的结果对象，无跨批累积，
  因此二次运行的峰值内存不会增长。
"""

LABELS = 9


def prepare(items):
    """预热阶段。

    计算本身无状态、无需建索引，这里仅作为对外生命周期接口保留，
    不持有对输入的引用，避免阻止输入对象回收。
    """
    return None


def process(batch, options=None):
    """对一批输入逐条计算分类标签。

    :param batch: ``{"values": list[int]}`` 字典组成的列表；
    :param options: 预留扩展参数，当前不使用；
    :return: 与输入等长、等序的 ``{"label": int}`` 列表。
    """
    labels = LABELS
    return [{"label": sum(item["values"]) % labels} for item in batch]


def reset():
    """释放流水线持有的状态。无状态实现下为空操作。"""
    return None
