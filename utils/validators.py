import re


def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    pattern = r'^\+?\d{10,15}$'
    return bool(re.match(pattern, phone))


def validate_experience(exp):
    try:
        years = float(exp)
        return years >= 0
    except:
        return False
