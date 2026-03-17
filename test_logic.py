import math
import sys

# Test logic function (extracted from calculator logic to test headlessly)
def calculate_logic(expression):
    safe_env = {
        'sin': lambda x: math.sin(math.radians(x)),
        'cos': lambda x: math.cos(math.radians(x)),
        'tan': lambda x: math.tan(math.radians(x)),
        'asin': lambda x: math.degrees(math.asin(x)),
        'acos': lambda x: math.degrees(math.acos(x)),
        'atan': lambda x: math.degrees(math.atan(x)),
        'ln': math.log,
        'log': math.log10,
        'sqrt': math.sqrt,
        'e': math.e,
        'pi': math.pi
    }
    
    try:
        eval_expr = expression.replace('√', 'sqrt')
        result = eval(eval_expr, {"__builtins__": None}, safe_env)
        
        if isinstance(result, float) and result.is_integer():
                result = int(result)
        elif isinstance(result, float):
            result = round(result, 8)
            
        return result
    except ZeroDivisionError:
        return "Error: Div by 0"
    except Exception as e:
        return "Error"

tests = [
    ("7+8*2", 23),
    ("sin(90)", 1.0),
    ("cos(0)", 1.0),
    ("log(10)", 1.0),
    ("sqrt(16)", 4),
    ("1/0", "Error: Div by 0"),
    ("sin(30)", 0.5)
]

failed = 0
for expr, expected in tests:
    res = calculate_logic(expr)
    if res != expected:
        print(f"FAILED: {expr} -> expected {expected}, got {res}")
        failed += 1
    else:
        print(f"PASSED: {expr} -> {res}")

if failed == 0:
    print("ALL TESTS PASSED")
    sys.exit(0)
else:
    print(f"{failed} TESTS FAILED")
    sys.exit(1)
