from .models import User

def post_user_data():
    data=dict(username='elis',password='elis')
    u=User.create(data=data)
    return f'<h1>{u}</h1>'
def get_user_data():
    ...   

def login():
    return "<h1>This is login Page</h1>"