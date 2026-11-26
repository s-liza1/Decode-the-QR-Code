def scanner(qrcode):
    bits = ""
    for col in [20, 18, 16, 14]:
        if col == 18 or col == 14:
            rows = range(9, 21)
        else:
            rows = range(20, 8, -1)
        for row in rows:
            for c in [col, col - 1]:
                bit = qrcode[row][c]
                if (row + c) % 2 == 0:
                    bit = 1 - bit
                bits = bits + str(bit)

    length = int(bits[4:12], 2)

    text = ""
    for i in range(length):
        start = 12 + i * 8
        byte = bits[start:start + 8]
        number = int(byte, 2)
        letter = chr(number)
        text = text + letter
    return text