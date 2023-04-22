from itsdangerous import SignatureExpired, BadSignature
from itsdangerous import TimedJSONWebSignatureSerializer as JWTSerializer, JSONWebSignatureSerializer
from time import time
from ..models.models import *
# this part has some problem when confirm the user. so we cancel to use token


class authentication_token:
    def __init__(self, secret_key, expires_in):
        # secret_key
        self.expires_in = expires_in
        self.secret_key = secret_key
        self.serializer = JSONWebSignatureSerializer(secret_key)

    def generate_token(self, user_id):
        serializer = JWTSerializer(
            secret_key=self.secret_key,
            expires_in=self.expires_in
        )

        payload = {
            'id': user_id,
            # for author
            'time': time()
        }
        # change the payload
        token = self.serializer.dumps(payload)
        # 字节转字符串给前端
        return token.decode()

    def confirm_token(self,token):
        try:
            payload = self.serializer.loads(token.encode())

        except SignatureExpired:

            return None
        except BadSignature:
            print('======Bad Signature===')
            return None
        user_id = user.query.filter(id=payload['id']).first()
        return user_id
        # return payload


my_secret_key = "9900Mars"
# my_secret_key the more complicated the hard to hacker attack
EXPIRE_IN = 600000  # ms
TOKEN = authentication_token(my_secret_key, EXPIRE_IN)



