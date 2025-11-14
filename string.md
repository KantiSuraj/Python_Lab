# s = "GeeksforGeeks"
# print(s[1:4])    # characters from index 1 to 3
# print(s[:3])     # from start to index 2
# print(s[3:])     # from index 3 to end
# print(s[::-1])   # reverse string

In Python, slicing has the general form:

s[start:end:step]

start → where to begin (default = 0)

end → where to stop (default = len(s))

step → how much to move each time (default = 1)

So what does s[::-1] mean?

start and end are empty → take the whole string

step = -1 → walk backwards through the string

👉 That means reverse the string

# s = "abcdef"
# print(s[::2])    # "ace"   (every 2nd char forward)
# print(s[::-2])   # "fdb"   (every 2nd char backward)
# print(s[1:5:-1]) # ""      (empty, because start<end but step is negative)




# Syntax: separator.join(iterable_of_strings)

separator must be a string (e.g. "", " ", ",", "\n").

Every element in the iterable must be a str — otherwise Python raises TypeError.

The iterable can be a list, tuple, generator, map, etc.

Examples:

"".join(["h","e","l","l","o"])        # "hello"
" ".join(["hello", "world"])         # "hello world"
",".join(map(str, [1,2,3]))          # "1,2,3"   <-- use map(str, ...) for non-strings
"\n".join(["line1","line2"])         # "line1\nline2"


Edge-cases:

",".join([]) → "" (empty string)

",".join(["single"]) → "single"

",".join([b'a', b'b']) with a str separator → TypeError (for bytes use b",".join([...]))