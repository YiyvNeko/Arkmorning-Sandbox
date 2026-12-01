from wisadel import Wisadel
from w import W


def show_info(unit):
    unit.show_info()


def main():
    cost = 30

    print("*** 创建对象 ***")
    wisadel = Wisadel()
    w = W()
    show_info(wisadel)
    show_info(w)

    print("\n*** 部署维什戴尔 ***")
    cost = wisadel.deploy(cost)
    print(f"花费 {Wisadel.DEPLOY_COST} 费，剩余 {cost} 费")

    print("\n*** 开技能，一共 6 发 ***")
    used, total = wisadel.skill([w])
    print(f"实际打出 {used} 发，总伤害 {total}")

    print("\n*** 结算 ***")
    show_info(w)
    if w.is_alive():
        print("W 还站着")
    else:
        print("W 已倒下")


if __name__ == "__main__":
    main()
