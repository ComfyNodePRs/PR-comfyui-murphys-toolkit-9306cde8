# -*- coding: utf-8 -*-
"""Murphys 反向切换（布尔输出）：正向切换节点的反向版——switch 决定数据的输出去向。

语义：
- switch：选择信号（控件切换，也可连线）；value：数据输入（任意类型）。
- 输出1「数据输出·真」= switch 为真时取 value，否则为空；
- 输出2「数据输出·假」= switch 为假时取 value，否则为空；
- 输出3「布尔输出」= 当前所选的布尔值（即 switch 本身）。
- 联动：布尔输出接多个下游切换节点（正向/反向都行）的 switch，一处变动、下游同时变动；
  数据只走被选中的那一条路径，另一条输出空。
- 纯前馈、无内部状态：级联保持单向连线即可；成环的图由 ComfyUI 校验阶段报错，本节点不做额外检测。
"""

from .murphys_latch import ANY  # 通配类型（任意数据），复用自锁闩的定义


class MurphysRouteSwitch:
    """数据分流器：switch 决定数据走哪条输出路径，同时把当前选择状态输出为布尔。"""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": {
                "value": (ANY, {"tooltip": "数据输入（任意类型），按 switch 分流到两条数据输出之一。"}),
                "switch": ("BOOLEAN", {
                    "default": False,
                    "tooltip": "去向选择：真=数据走「数据输出·真」，假=数据走「数据输出·假」。控件切换或接上游布尔输出。",
                }),
            },
        }

    RETURN_TYPES = (ANY, ANY, "BOOLEAN")
    RETURN_NAMES = ("数据输出·真", "数据输出·假", "布尔输出")
    FUNCTION = "route"
    CATEGORY = "Murphys Toolkit/逻辑"
    DESCRIPTION = "正向切换的反向：一个数据输入，switch 决定数据走哪条输出路径，另附布尔输出供下游联动。"

    def route(self, value=None, switch=False):
        flag = bool(switch)
        return (value if flag else None, None if flag else value, flag)


NODE_CLASS_MAPPINGS = {
    "MurphysRouteSwitch": MurphysRouteSwitch,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "MurphysRouteSwitch": "Murphys 反向切换（布尔输出）",
}
