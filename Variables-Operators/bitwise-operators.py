# Bitwise-operators work directly on the binary (0s/1s) representation of integers.
a = 10
b = 4
print(a & b)
# Bitwise AND(&):Sets a bit to 1 only-if both corresponding-bits in a and b are 1.
print(a | b)
# Bitwise OR(|):Sets a bit to 1 if at-least one corresponding-bit in a or b is 1.
print(~a)
# Bitwise NOT(~):Flips every bit (0 becomes 1, 1 becomes 0).
print(a ^ b)
# Bitwise XOR(^):Sets a bit to 1 if the corresponding-bits are Different (one is 0, one is 1).
print(a >> 2)
# Bitwise Right-Shift(>>):Shifts-bits to the right by n-positions, dropping-bits on the right.
print(a << 2)
# Bitwise Left-Shift(<<): Shifts-bits to the left by n-positions, filling 0s on the right.
