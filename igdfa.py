
class BasicBlock:
    def __init__(self, name):
        self.name = name
        self.gen = set()
        self.kill = set()
        self.in_set = set()
        self.out_set = set()
        self.predecessors = []

    def __str__(self):
        return self.name




B1 = BasicBlock("B1")
B2 = BasicBlock("B2")
B3 = BasicBlock("B3")


B1.gen = {"a=1", "b=2"}
B1.kill = set()

B2.gen = {"a=3"}
B2.kill = {"a=1"}

B3.gen = {"c=a+b"}
B3.kill = set()


B2.predecessors = [B1]
B3.predecessors = [B1, B2]

blocks = [B1, B2, B3]


def reaching_definitions(blocks):
    changed = True

    while changed:
        changed = False

        for block in blocks:
            
            new_in = set()
            for pred in block.predecessors:
                new_in |= pred.out_set

            
            new_out = block.gen | (new_in - block.kill)

            if new_in != block.in_set or new_out != block.out_set:
                block.in_set = new_in
                block.out_set = new_out
                changed = True



reaching_definitions(blocks)


print("Reaching Definitions Analysis:\n")

for block in blocks:
    print(f"{block.name}:")
    print(f"  GEN  = {block.gen}")
    print(f"  KILL = {block.kill}")
    print(f"  IN   = {block.in_set}")
    print(f"  OUT  = {block.out_set}")
    print()