import sympy
# Prime factors of n
p = 810561166944296227561598080535691910518150071
q = 968203481946546797892370662999951991334885417

# Given values
c = 141162930347045578466653839661510940163864630810216506608852107370642263710417898825155640
e = 770761586285776910782067785176240169108245820170046050029892726985331516040558748978499771
n = 784788144166123817687334281063285430537544072648083749599435067745429775970638733595414607

# Calculate Euler phi(n) = (p-1)(q-1)
euler_phi = (p-1) * (q-1)

# Calculate the private exponent d using the modular inverse of e modulo euler_phi
d = pow(e, -1, euler_phi)

# Decrypt the ciphertext c using the private exponent d and modulus n
m = pow(c, d, n)

# Convert the integer m to a string using ASCII values
def ascii_to_string(i):

    #integer i is converted to a string to iterate through each digit
    i_string = str(i)
    ascii_string = ""
    memory = ""

    # Iterate through each digit in the string representation of the integer
    for j in i_string:
        memory += j
        # Check if the current memory value is a valid ASCII code (between 32 and 126)
        if int(memory) < 32:
            continue
        elif int(memory) > 126:
            continue
        # If the memory value is a valid ASCII code, convert it to a character and add it to the ascii_string
        else:
            ascii_string += chr(int(memory))
            memory = ""
    return ascii_string

# Print the decrypted message
print(ascii_to_string(m))