a = 10
# Copying the value of a into a new-variable b.
b = a
print(b)  # Output:10
b += a
print(b)  # Output:20
# Add-and-assign:Equivalent to 'b = b + a'
b -= a
print(b)  # Output:10
# Subtract-and-assign:Equivalent to 'b = b - a'
b *= a
print(b)  # Output:100
# Multiply-and-assign:Equivalent to 'b = b * a'
b <<= a
print(b)  # Output:102400
# Bitwise left-shift and-assign:Equivalent to 'b = b << a'
# Shifts the bits of b(100) left by a(10) positions.
# Shifting-left by 'k' bits multiplies-by 2^k, so 100 * (2^10) = 100 * 1024 = 102400
