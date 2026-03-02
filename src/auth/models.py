class User:
    def __init__(self,username,password,**kwargs):
        self.username=username
        self.password=password
        for k, v in kwargs.items():
            setattr(self, k, v)
    @classmethod
    def create(self, data):
        return self(
            username=data.get('username'), 
            password=data.get('password')
        )
    def __str__(self):
        return self.username

