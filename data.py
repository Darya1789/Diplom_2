class ExpectedData:
    TEXT_USER_EXIST = 'User already exists'
    TEXT_USER_INCORRECT_ARGS = 'Email, password and name are required fields'
    TEXT_USER_INCORRECT_LOGIN_PASSWORD = 'email or password are incorrect'
    TEXT_UNATHORIZATION = "You should be authorised"
    TEXT_WITHOUT_INGREDIENTS = "Ingredient ids must be provided"

class IngredientsHash:
    BUN = '61c0c5a71d1f82001bdaaa6d'
    SAUCE = '61c0c5a71d1f82001bdaaa72'
    FILLING = '61c0c5a71d1f82001bdaaa6e'

    INVALID_HASH_SAUCE = '61c0c5a71d1f82001bdaffff'
    INVALID_HASH_BUN = '61c0c5a71d1f82001bdaffff'