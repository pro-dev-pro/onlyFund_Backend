class SignupModel:

    def __init__(self,  email,  given_name, family_name,nickname,  password,  username, referred, terms, newsletter, createdBy, updatedBy):
        self.email = email
        self.given_name = given_name
        self.family_name = family_name
        self.nickname = nickname
        self.password = password
        self.username = username
        self.referred = referred
        self.terms = terms
        self.newsletter = newsletter
        self.createdBy = createdBy
        self.updatedBy = updatedBy
