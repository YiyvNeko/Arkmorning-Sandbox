from unit import Unit


class Wisadel(Unit):
    DEFAULT_HP = 5000          # 干员血量
    DEPLOY_COST = 24           # 部署费用
    BULLET_COUNT = 6           # 技能一共 6 发
    SINGLE_DAMAGE = 6700       # 每发对主目标的单体伤害
    SPLASH_DAMAGE = 5300       # 每发对周围目标的溅射伤害

    def __init__(self, name="维什戴尔"):
        super().__init__(name, Wisadel.DEFAULT_HP)

    def deploy(self, cost_now):
        if cost_now < self.DEPLOY_COST:
            print(f"费用不足：需要 {self.DEPLOY_COST}，当前只有 {cost_now}")
            return None
        return cost_now - self.DEPLOY_COST

    def skill(self, targets):
        alive = [t for t in targets if t.is_alive()]
        total = 0
        used = 0

        for i in range(1, self.BULLET_COUNT + 1):
            if not alive:
                break

            main = alive[0]
            single = main.take_damage(self.SINGLE_DAMAGE)

            splash = 0
            for other in alive[1:]:
                splash += other.take_damage(self.SPLASH_DAMAGE)

            total += single + splash
            used = i
            print(f"  第 {i} 发 → 主目标 {main.get_name()}：单体 {single}，溅射 {splash}")

            alive = [t for t in alive if t.is_alive()]

        return used, total
