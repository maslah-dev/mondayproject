def ends_with_ab(s):
    """
    
    Returns True if the string ends with 'ab', False otherwise.
    """

    return s.endswith("ab")

def starts_and_ends_same(s):
    """
    Returns True if the string starts and ends with the same letter, False otherwise.
      """
    return len(s) > 0 and s[0] == s[-1]

print(ends_with_ab("hiab"))
print(ends_with_ab("hi"))
print(ends_with_ab("abc"))

print(starts_and_ends_same("apple"))
print(starts_and_ends_same("hiab"))
print(starts_and_ends_same("hi"))
print(starts_and_ends_same("ala"))