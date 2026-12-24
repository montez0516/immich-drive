import win32api
import win32security
import win32con
from winfspy.plumbing import SecurityDescriptor

def get_current_user_sid() -> str:
    process = win32api.GetCurrentProcess()

    token = win32security.OpenProcessToken(process, win32con.TOKEN_QUERY)

    try:
        user_sid = win32security.GetTokenInformation(token, win32security.TokenUser)[0]
        str_sid = win32security.ConvertSidToStringSid(user_sid)
        return str_sid
    finally:
        token.Close()

def create_security_descriptor() -> SecurityDescriptor:
    user_sid = get_current_user_sid()

    sddl = f"O:{user_sid}G:SYD:P(A;;FA;;;SY)(A;;FRFX;;;BA)(A;;FRFX;;;{user_sid})"

    descriptor = SecurityDescriptor.from_string(sddl)

    if not descriptor.is_valid():
        raise  ValueError("Failed to create security descriptor. Descriptor invalid")

    return descriptor