from flask import request
from flask_restful import Resource, reqparse

from controllers.user_controller import (create_user, get_all_users, get_user_by_id, update_user, update_profile, get_profile, delete_user, authenticate_user, toggle_admin_status, search_users)



class UserListResource(Resource):
    def get(self):
        users = get_all_users()
        return [user.to_dict() for user in users]

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("username", required=True)
        parser.add_argument("email", required=True)
        parser.add_argument("password", required=True)
        args = parser.parse_args()
        create_user(args["username"], args["email"], args["password"])
        return {"message": "Usuario creado exitosamente"}, 201



class UserResource(Resource):
    def get(self, user_id):
        user = get_user_by_id(user_id)
        if user:
            return user.to_dict()
        return {"message": "Usuario no encontrado"}, 404

    def put(self, user_id):
        parser = reqparse.RequestParser()
        parser.add_argument("username", required=True)
        parser.add_argument("email", required=True)
        parser.add_argument("password", required=True)
        args = parser.parse_args()
        update_user(user_id, args["username"], args["email"], args["password"])
        return {"message": "Usuario actualizado exitosamente"}, 200

    def delete(self, user_id):
        delete_user(user_id)
        return {"message": "Usuario eliminado exitosamente"}, 200



class UserProfileResource(Resource):
    def get(self, user_id):
        profile = get_profile(user_id)
        if profile:
            return profile # profile ya es dict, no hace falta convertirlo
        return {"message": "Perfil no encontrado"}, 404

    def put(self, user_id):
        parser = reqparse.RequestParser()
        parser.add_argument("avatar_url", required=True)
        parser.add_argument("language", required=True)
        parser.add_argument("notifications_enabled", required=True)
        parser.add_argument("favourite_players", type=list, location="json", required=True)
        args = parser.parse_args()
        update_profile(user_id, args["avatar_url"], args["language"], args["notifications_enabled"], args["favourite_players"])
        return {"message": "Perfil actualizado exitosamente"}, 200



class AuthResource(Resource):
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("email", required=True)
        parser.add_argument("password", required=True)
        args = parser.parse_args()
        user = authenticate_user(args["email"], args["password"])
        if user:
            return {"message": "Autenticación exitosa"}, 200
        return {"message": "Autenticación fallida"}, 401



class AdminResource(Resource):
    def put(self, user_id):
        try:
            new_status = toggle_admin_status(user_id)
            return {
                "message": "Estado de administrador actualizado exitosamente",
                "new_is_admin": new_status
            }, 200
        except ValueError as e:
            return {"message": str(e)}, 404




class SearchUsersResource(Resource):
    def get(self):
        query = request.args.get('query', default=None)
        if not query:
            return {"message": "El parámetro 'query' es obligatorio"}, 400
        users = search_users(query)
        return [user.to_dict() for user in users]
