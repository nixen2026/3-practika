; Нулевой и максимальный 24-битный числители.
; Делимые в 100..104, делители в 110..114, результаты в 120..124.
acc = 0
mem[100] = acc
acc = 16777215
mem[101] = acc
acc = 314
mem[102] = acc
acc = 1003
mem[103] = acc
acc = 430
mem[104] = acc

acc = 1
mem[110] = acc
acc = 255
mem[111] = acc
acc = 2
mem[112] = acc
acc = 17
mem[113] = acc
acc = 10
mem[114] = acc

acc = 100
acc = mem[acc + 0]
acc = acc / mem[110]
mem[120] = acc
acc = 100
acc = mem[acc + 1]
acc = acc / mem[111]
mem[121] = acc
acc = 100
acc = mem[acc + 2]
acc = acc / mem[112]
mem[122] = acc
acc = 100
acc = mem[acc + 3]
acc = acc / mem[113]
mem[123] = acc
acc = 100
acc = mem[acc + 4]
acc = acc / mem[114]
mem[124] = acc
