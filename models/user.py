from datetime import datetime, timezone
import bcrypt
from models.user_profile import UserProfile  # Asumiendo que el archivo se llama user_profile.py

class User:
    def __init__(self, id, username, email, is_admin, password,
                 created_at=None, profile=None, is_active=True, password_hashed=False):
        self.id = id
        self.username = username
        self.email = email
        self.is_admin = is_admin
        self.password_hash = password if password_hashed else bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        self.created_at = created_at or datetime.now(timezone.utc)
        self.profile = profile or UserProfile()  # Instancia de UserProfile
        self.is_active = is_active

    def check_password(self, password):
        return bcrypt.checkpw(password.encode(), self.password_hash.encode())


    def to_dict(self):
        created_at = self.created_at
        if isinstance(created_at, datetime):
            created_at = created_at.isoformat()
        # si ya es string, se deja igual

        return {
        "id": self.id,
        "username": self.username,
        "email": self.email,
        "is_admin": self.is_admin,
        "password_hash": self.password_hash,
        "created_at": created_at,
        "profile": self.profile.to_dict() if hasattr(self.profile, "to_dict") else self.profile,
        "is_active": self.is_active
    }


    @classmethod
    def from_dict(cls, data):
        return cls(
        id=data.get("id"),
        username=data.get("username"),
        email=data.get("email"),
        is_admin=data.get("is_admin", False),
        password=data.get("password_hash", ""),  # o password en caso de que no esté hasheado
        password_hashed=True,
        created_at=data.get("created_at"),
        profile=data.get("profile", {}),
        is_active=data.get("is_active", True)
    )


    def __repr__(self):
        return (f"User(id={self.id}, username={self.username}, email={self.email}, "
                f"is_admin={self.is_admin}, created_at={self.created_at}, "
                f"profile={self.profile}, is_active={self.is_active}, "
                f"favourite_players={self.profile.favourite_players})")
