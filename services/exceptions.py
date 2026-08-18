class RewardsError(Exception):
    """Base exception for business rule errors."""


class ValidationError(RewardsError):
    pass


class NotFoundError(RewardsError):
    pass


class BusinessRuleError(RewardsError):
    pass
