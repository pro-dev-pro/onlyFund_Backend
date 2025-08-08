from typing import List


class Identity:
    def __init__(self, connection, user_id, provider, isSocial):
        self.connection = connection
        self.user_id = user_id
        self.provider = provider
        self.isSocial = isSocial


class SignupResponseModel:
    def __init__(self, created_at, email, email_verified, family_name, given_name, identities: List[Identity], name, nickname, picture, updated_at, user_id, username):

        self.created_at = created_at
        self.email = email
        self.email_verified = email_verified
        self.family_name = family_name
        self.given_name = given_name
        self.identities = identities
        self.name = name
        self.nickname = nickname
        self.picture = picture
        self.updated_at = updated_at
        self.user_id = user_id
        self.username = username
