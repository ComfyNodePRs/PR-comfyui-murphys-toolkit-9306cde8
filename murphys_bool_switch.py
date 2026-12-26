# -*- coding: utf-8 -*-
"""Murphys 切换 · 数据+布尔输出：原生 If/Else 切换 + 当前布尔值输出（联动切换用）。

语义：
- switch：选择信号（控件切换，也可连线）；on_true / on_false：两个数据源输入（任意类型）。
- 输出1「数据输出」= 被选中的数据源；输出2「布尔输出」= 当前所选的布尔值（即 switch 本身）。
- 联动：布尔输出可接多个下游切换节点的 switch 输入（或任何布尔输入），一处变动、下游同时变动。
- 纯前馈、无内部状态：级联保持单向连线即可；接回自己或首尾成环的图由 ComfyUI 校验阶段报错，本节点不做额外检测。
"""

from .murphys_latch import ANY  # 通配类型（任意数据源输入/输出），复用自锁闩的定义


class MurphysSwitchBool:
    """原生切换语义 + 额外布尔输出：数据源二选一，同时把当前选择状态输出为布尔。"""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": {
                "switch": ("BOOLEAN", {
                    "default": False,
                    "tooltip": "选择信号：真=选 on_true，假=选 on_false。可用控件切换，也可接上游布尔输出。",
                }),
                "on_true": (ANY, {"tooltip": "switch 为真时选择的数据源（任意类型）。"}),
                "on_false": (ANY, {"tooltip": "switch 为假时选择的数据源（任意类型）。"}),
            },
        }

    # shortcut: 非 lazy——两个数据源都连接时都会被上游执行（核心 ComfySwitchNode 是 lazy 的），需要惰性再升级
    RETURN_TYPES = (ANY, "BOOLEAN")
    RETURN_NAMES = ("数据输出", "布尔输出")
    FUNCTION = "select"
    CATEGORY = "Murphys Toolkit/逻辑"
    DESCRIPTION = "If/Else 切换 + 当前布尔值输出：数据源二选一，同时输出了/未选中的布尔状态，供下游切换节点联动。"

    def select(self, switch=False, on_true=None, on_false=None):
        return (on_true if switch else on_false, bool(switch))


NODE_CLASS_MAPPINGS = {
    "MurphysSwitchBool": MurphysSwitchBool,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "MurphysSwitchBool": "Murphys 切换 · 数据+布尔输出（联动）",
}
