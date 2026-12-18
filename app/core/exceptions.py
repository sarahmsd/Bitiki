class AuthError(Exception):
    """Base des erreurs d'authentification métier."""


class InvalidCredentials(AuthError):
    """Téléphone ou mot de passe incorrect."""


class InactiveUser(AuthError):
    """Le compte existe mais n'est pas actif."""


class ExistingUser(AuthError):
    """Ce numéro de téléphone est déjà utilisé."""
    

class InvalidToken(AuthError):
    """Le jeton est absent, expiré ou mal formé."""
