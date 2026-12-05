# Imports:
from itertools import product
from functools import reduce

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split(" ")
        
# Common Part:
class Buttons:
    def __init__(self, data_l) -> None:
        self.num = 0
        self.functions = set()
        for item in data_l:
            item = item[1:-1]
            if len(item) == 1:
                self.functions.add(
                    self.apppend_func(int(item))
                )
            elif "*" in item:
                self.functions.add(
                    self.multiply_func(int(item[1:]))
                )
            elif "/" in item:
                self.functions.add(
                    self.divide_func(int(item[1:]))
                )
            elif "->" in item:
                x, y = item.split("->")
                self.functions.add(
                    self.change_value_func(int(x), int(y))
                )
            elif item == "oct":
                self.functions.add(
                    self.octal
                )
            elif item == "bksp":
                self.functions.add(
                    self.backspace
                )
                
        self.safe_functions = self.safe_function_maker(self.functions)
        
    def safe_function_maker(self, functions):
        def wrapper(func):
            def runner(num):
                t = func(num)
                if len(str(t)) > 4:
                    return num
                return t
            return runner
        
        return set(map(wrapper, functions))
    
    def apppend_func(self, amount):
        def app_func(num):
            return int(str(num) + str(amount))
        return app_func

    def multiply_func(self, amount):
        def mult_func(num):
            return num * amount
        return mult_func
    
    def divide_func(self, amount):
        def div_func(num):
            return num // amount
        return div_func
    
    def change_value_func(self, amount1, amount2):
        def cv_func(num):
            return int(str(num).replace(str(amount1), str(amount2)))
        return cv_func
    
    def octal(self, num):
        return int(oct(num)[2:])

    def backspace(self, num):
        return int(str(num)[:-1] or "0")
    
    def run_options(self, amount, safe=False):
        if not safe:
            function_list = self.functions
        else:
            function_list = self.safe_functions
        
        outputs = set()
        for i in range(1, amount+1):
            function_permutes = product(function_list, repeat=i)
            for functions in function_permutes:
                # print(*(func.__name__ for func in functions))
                num = 0
                for func in functions:
                    num = func(num)
                outputs.add(num)
        return outputs
    
    def run_four_digits(self):
        function_list = self.safe_functions
        
        outputs = set([0])
        i = 0
        while True:
            prev_outputs = outputs.copy()
            i += 1
            temp_outs = set()
            for func in function_list:
                for num in outputs:
                    temp_outs.add(func(num))
            outputs.update(temp_outs)
            if prev_outputs == outputs:
                break
        return outputs
    
b = Buttons(data)

# Part 1:
print(sum(b.run_options(3)))

# Part 2:
print(sum(b.run_four_digits()))