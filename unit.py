class Unit:


    def __init__(self, name, max_hp):
        self.__name = name
        self.__max_hp = max_hp
        self.__hp = max_hp

    def get_name(self):
        return self.__name

    def get_hp(self):
        return self.__hp

    def get_max_hp(self):
        return self.__max_hp

    def is_alive(self):
        return self.__hp > 0

    def take_damage(self, damage):
        if damage < 0:
            raise ValueError("伤害不能是负数")
        real = min(self.__hp, damage)
        self.__hp -= real
        return real

    def show_info(self):
        print(f"{self.__name}：{self.__hp}/{self.__max_hp}")
