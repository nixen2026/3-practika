; Исходный массив по адресам 100..104.
acc = 4
mem[100] = acc
acc = 7
mem[101] = acc
acc = 12
mem[102] = acc
acc = 9
mem[103] = acc
acc = 25
mem[104] = acc

; Копия по адресам 200..204.
acc = 100
acc = mem[acc + 0]
mem[200] = acc
acc = 100
acc = mem[acc + 1]
mem[201] = acc
acc = 100
acc = mem[acc + 2]
mem[202] = acc
acc = 100
acc = mem[acc + 3]
mem[203] = acc
acc = 100
acc = mem[acc + 4]
mem[204] = acc
