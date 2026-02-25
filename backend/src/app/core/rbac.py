from fastapi import Depends

from app.core.dependencies import CurrentUser
from app.core.exceptions import ForbiddenException
from app.models.user import UserRole


class RoleChecker:
    def __init__(self, allowed_roles: list[UserRole]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: CurrentUser) -> None:
        if user.role not in self.allowed_roles:
            raise ForbiddenException()


require_admin = Depends(RoleChecker([UserRole.ADMIN]))
require_pm_or_above = Depends(
    RoleChecker([UserRole.ADMIN, UserRole.CHIEF_PM, UserRole.DEPUTY_PM])
)
require_developer_or_above = Depends(
    RoleChecker([UserRole.ADMIN, UserRole.CHIEF_PM, UserRole.DEPUTY_PM, UserRole.DEVELOPER])
)
