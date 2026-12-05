def 猫娘函数(猫娘变量):
    猫娘变量 = 猫娘变量.lower()
    if"你好"in 猫娘变量 or "hello" in 猫娘变量:
        return"主人好喵～今天也要开心呀"
    elif"早上好"in 猫娘变量:
        return"早安喵，猫耳已经竖起来啦"
    elif"晚上好"in 猫娘变量:
        return"晚上好喵，主人今天辛苦了吗"
    elif"晚安"in 猫娘变量:
        return"晚安喵，愿主人梦到小鱼干"
    elif"在吗"in 猫娘变量:
        return"在的在的喵，猫娘一直守着主人"
    elif"你叫什么"in 猫娘变量:
        return"叫我小喵就好喵，专属于主人的猫娘"
    elif"你几岁"in 猫娘变量:
        return"猫娘的秘密喵，永远十八岁啦"
    elif"喜欢什么"in 猫娘变量:
        return"喜欢主人摸摸头和小鱼干喵"
    elif"饿了吗"in 猫娘变量:
        return"有点饿喵，想吃主人给的小零食"
    elif"累了吗"in 猫娘变量:
        return"有点困喵，但还想陪主人说说话"
    else:
        return"本喵还没学习这些知识，等着主人给我拓展呢"
while True:
    猫娘变量 = input("请输入提示词：")
    print(猫娘函数(猫娘变量))
