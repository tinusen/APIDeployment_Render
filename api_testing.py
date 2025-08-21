from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# PUT Method
# creating some dummy records in dictionary format for users which we will try to update with a PUT request
user_db = {
    1: {"name": "Srinjoy", "age": 34},
    2: {"name": "Richa", "age": 33},
    3: {"name": "Soham", "age": 25},
}


class User(BaseModel):
    name: str  # Pydantic validation for only name and age
    age: int


@app.put(
    "/user_db/data/v1/update/{user_id}"
)  # exposes the update function as an API. For put method we need to put {user_id} as a parameter, so that it will understand which record I have to update
# Also as data, as I have to send name and age against the user_id, so that it will be able to get those data and update it against that particular id I am sending. So here I'll try to send my data inside a body
# create a function that will update my data and that function which we will open up as an API
def user_update(
    user_id: int, user: User
):  # user data is coming from Pydantic class(which takes name and age), so we first validate the data and then we pass the data in our function
    if user_id in user_db:
        user_db[user_id] = (
            user.dict()  # dict() is used to convert object instances i.e. user from the User class into dictionaries
        )  # try to update user_db for that particular user_id with user.dict() data after validating with pydantic classes as we are tring to get data from user.dict() and against those id , we are trying to update our db
        print(user_db)
        return {
            "message": "User updated successfully",
            "user": user_db[user_id],
        }  # returns user_db with that particular user_id

    else:
        return {
            "message": "User not found"
        }  # Mind you I am not appending any data, I am just updating it


# PUT tries to update the entire record. PATCH helps to update record partially

# DELETE METHOD (delete any user)


@app.delete("/user_db/data/v1/delete/{user_id}")  # convert below function to an API
def delete_user(user_id: int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}
