"""社区图书角借书登记小工具（虚拟实验，数据全是编造的）。

目的 V2：到期提醒。
登记书名、借书人、借出日期，自动算到期日（默认借14天），
能列出快到期和已过期的提醒名单。
"""

from datetime import date, timedelta


class 借书登记:
    def __init__(self):
        self.记录 = []

    def 登记(self, 书名, 借书人, 借出日期, 借期天数=14):
        for 名称, 值 in [("书名", 书名), ("借书人", 借书人),
                         ("借出日期", 借出日期)]:
            if not 值:
                raise ValueError(f"少填了：{名称}，不登记")
        if not isinstance(借出日期, date):
            raise ValueError("借出日期必须是日期")
        if 借期天数 <= 0:
            raise ValueError("借期天数必须大于0")
        一笔 = {"书名": 书名, "借书人": 借书人, "借出日期": 借出日期,
                "到期日": 借出日期 + timedelta(days=借期天数)}
        self.记录.append(一笔)
        return 一笔

    def 提醒名单(self, 今天, 提前天数=3):
        """列出快到期（提前天数内到期）和已过期的，按到期日排。"""
        名单 = []
        for 一笔 in self.记录:
            还剩 = (一笔["到期日"] - 今天).days
            if 还剩 < 0:
                名单.append({**一笔, "状态": "已过期", "还剩天数": 还剩})
            elif 还剩 <= 提前天数:
                名单.append({**一笔, "状态": "快到期", "还剩天数": 还剩})
        return sorted(名单, key=lambda x: x["到期日"])
