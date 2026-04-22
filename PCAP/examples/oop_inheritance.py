class Super:
    # Class variables are shared by all instances.
    class_var = 1

    def __init__(self):
        # Instance variables belong to each object.
        self.instance_var = 11


class Sub(Super):
    def __init__(self):
        # Explicitly call the superclass constructor to inherit its setup.
        super().__init__()
        self.sub_var = 12


obj = Sub()
print(obj.class_var) # 1
print(obj.instance_var) # 11
print(obj.sub_var) # 12


class Left:
    label = "L"

    def side(self):
        return "Left"


class Right:
    label = "R"

    def side(self):
        return "Right"


class Child(Left, Right):
    # MRO Multiple inheritance: Python checks `Left` before `Right`.
    pass


multi = Child()
# `label` and `side()` both come from `Left` because it appears first.
print(multi.label) # "L"
print(multi.side()) # "Left"
