from models.user import User
from config import users_collection
import uuid

def create_user(username, email, password):
    if users_collection.find_one({"$or": [{"email": email}, {"username": username}]}):
        raise ValueError("El usuario ya existe")

    user_id = str(uuid.uuid4())
    user = User(
        id=user_id,
        username=username,
        email=email,
        is_admin=False,
        password=password,
        password_hashed=False
    )
    user_dict = user.to_dict()

    if isinstance(user_dict["password_hash"], bytes):
        user_dict["password_hash"] = user_dict["password_hash"].decode()

    users_collection.insert_one(user_dict)



def get_all_users():
    users = users_collection.find()
    return [User.from_dict({**user, "id": user.get("id", str(user["_id"]))}) for user in users]


def get_user_by_id(user_id):
    user = users_collection.find_one({"id": user_id})
    if user:
        return User.from_dict({**user, "id": user.get("id", str(user["_id"]))})
    return None


def update_user(user_id, username=None, email=None, password=None):
    user_data = users_collection.find_one({"id": user_id})
    if not user_data:
        raise ValueError("Usuario no encontrado")

    update_fields = {}

    if username:
        update_fields["username"] = username
    if email:
        update_fields["email"] = email
    if password: 
        user = User(
            id=user_id,
            username=user_data["username"],  
            email=user_data["email"],
            is_admin=user_data.get("is_admin", False),
            password=password,
            password_hashed=False
        )

        # Igual que en create_user, convertir hash a str si es bytes
        if isinstance(user.password_hash, bytes):
            update_fields["password_hash"] = user.password_hash.decode()
        else:
            update_fields["password_hash"] = user.password_hash

    if update_fields:
        users_collection.update_one({"id": user_id}, {"$set": update_fields})



def update_profile(user_id, avatar_url=None, language=None, notifications_enabled=None, favourite_players=None):
    user_data = users_collection.find_one({"id": user_id})
    if not user_data:
        raise ValueError("Usuario no encontrado")

    update_fields = {}
    if avatar_url is not None:
        update_fields["profile.avatar_url"] = avatar_url
    if language is not None:
        update_fields["profile.language"] = language
    if notifications_enabled is not None:
        update_fields["profile.notifications_enabled"] = notifications_enabled
    if favourite_players is not None:
        update_fields["profile.favourite_players"] = favourite_players

    if update_fields:
        users_collection.update_one({"id": user_id}, {"$set": update_fields})



def get_profile(user_id):
    user_data = users_collection.find_one({"id": user_id})
    if not user_data:
        raise ValueError("Usuario no encontrado")
    return User.from_dict(user_data).profile  # profile se envia como diccionario


def delete_user(user_id):
    users_collection.delete_one({"id": user_id})


def authenticate_user (email, password):
    user_data = users_collection.find_one({"email": email})
    if not user_data:
        raise ValueError("Usuario no encontrado")
    user = User.from_dict(user_data)
    if not user.check_password(password):
        raise ValueError("Contraseña incorrecta")
    return user


def toggle_admin_status(user_id):
    user_data = users_collection.find_one({"id": user_id})
    if not user_data:
        raise ValueError("Usuario no encontrado")

    current_status = user_data.get("is_admin", False)
    new_status = not current_status

    users_collection.update_one({"id": user_id}, {"$set": {"is_admin": new_status}})
    return new_status




def search_users(query):
    users = users_collection.find({
        "$or": [
            {"username": {"$regex": query, "$options": "i"}},
            {"email": {"$regex": query, "$options": "i"}}
        ]
    })
    return [User.from_dict(user) for user in users]




