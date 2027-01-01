class AliExpressError(Exception):
    """Base exception for AliExpress integration errors."""


class AliExpressConfigurationError(AliExpressError):
    pass


class AliExpressAuthenticationError(AliExpressError):
    pass


class AliExpressTransportError(AliExpressError):
    pass


class AliExpressRuntimeStateError(AliExpressTransportError):
    pass


class AliExpressRateLimitError(AliExpressTransportError):
    pass


class AliExpressAPIError(AliExpressError):
    def __init__(self, message, *, code=None, sub_code=None):
        super().__init__(message)
        self.code = str(code or "")
        self.sub_code = str(sub_code or "")

    @property
    def is_rate_limit(self):
        identifiers = " ".join((self.code, self.sub_code)).lower()
        compact = "".join(character for character in identifiers if character.isalnum())
        return "apicalllimit" in compact


class AliExpressResponseError(AliExpressError):
    pass


class AliExpressListingStateError(AliExpressResponseError):
    """Controlled listing-specific message in a failed product detail response."""
