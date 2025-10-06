import re

def is_valid_edu_email(email):
    """
    Returns True if the email address is a valid .edu address, False otherwise.
    Uses a regex pattern for .edu email validation.
    """
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.edu$'
    return re.match(pattern, email) is not None

print(is_valid_edu_email("test@university.edu"))         # True
print(is_valid_edu_email("user.name@college.edu"))       # True
print(is_valid_edu_email("user@school.com"))             # False
print(is_valid_edu_email("invalid-email"))               # False
print(is_valid_edu_email("user@.edu"))                   # False
