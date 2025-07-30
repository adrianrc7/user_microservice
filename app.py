from flask import Flask
from flask_restful import Api
from flask_cors import CORS


from resources.user_resource import (UserListResource, UserResource, UserProfileResource, AuthResource, AdminResource, SearchUsersResource)


app = Flask(__name__)
api = Api(app)
cors = CORS(app)

api.add_resource(UserListResource, "/users")
api.add_resource(UserResource, "/users/<string:user_id>")
api.add_resource(UserProfileResource, "/users/<string:user_id>/profile")
api.add_resource(AuthResource, "/users/auth")
api.add_resource(AdminResource, "/users/<string:user_id>/admin")
api.add_resource(SearchUsersResource, "/users/search")

if __name__ == "__main__":
    app.run(debug=True)
