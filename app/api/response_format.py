def success_response(msg, data):
    return {
        "status": True,
        "msg": msg,
        "data": data
    }

def error_response(msg):
    return {
        "status": False,
        "msg": msg,
        "data": None
    }
