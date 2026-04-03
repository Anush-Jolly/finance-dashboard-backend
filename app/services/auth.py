from fastapi import Header, HTTPException

def get_current_role(x_role: str = Header(...)):
    if x_role not in ["admin", "analyst", "viewer"]:
        raise HTTPException(status_code=403, detail="Invalid role")
    return x_role


def require_role(required_roles: list):
    def role_checker(x_role: str = Header(...)):
        if x_role not in required_roles:
            raise HTTPException(status_code=403, detail="Permission denied")
        return x_role
    return role_checker