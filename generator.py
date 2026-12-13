import random

def captcha():
    nums=list(range(10))
    letters=list('abcdefghijklmnopqrstvwxyz')
    cap=random.choices(nums+nums+nums+letters,k=4)
    s=''
    for i in cap:
        s+=str(i)
        s+=' '
    return s

def password():
    nums=list(range(10))
    letters=list('abcdefghijklmnopqrstvwxyz')
    pwd=random.choices(nums+nums+nums+letters,k=5)
    s=''
    for i in pwd:
        s+=str(i)
    return s                                    # def password():
                                                #     nums=list(range(10))
                                                #     letters=list('abcdefghijklmnopqrstvwxyz')
                                                #     pwd=random.choices(nums+nums+nums+letters,k=5)
                                                #     s=''
                                                #     for i in pwd:
                                                #         s+=str(i)
                                                #         s+=' '
                                                #     return s.replace(' ',"")

def close_otp():
    otp=random.randint(1000,9999)
    return otp

def forgot_otp():
    otp=random.randint(1000,9999)
    return otp