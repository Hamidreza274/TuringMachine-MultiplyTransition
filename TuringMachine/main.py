from TuringMachine import TuringMachine

def multiply(tm, a, b):
  string = tm.create_out_put(f'{a * '1'}0{b * '1'}0')
  return string, len(string)

tm = TuringMachine('TransitionsMultiply')
print(multiply(tm, 11, 5))