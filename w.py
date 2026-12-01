from unit import Unit
from wisadel import Wisadel

W_MAX_HP = Wisadel.DEFAULT_HP * 10


class W(Unit):
    MAX_HP = W_MAX_HP

    def __init__(self, name="W"):
        super().__init__(name, W.MAX_HP)

    def show_info(self):
        percent = self.get_hp() * 100 // self.get_max_hp()
        print(f"敌人 {self.get_name()}：{self.get_hp()}/{self.get_max_hp()}（剩 {percent}%）")
