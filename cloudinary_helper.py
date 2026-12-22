import os
import cloudinary
import cloudinary.uploader

cloudinary.config(
    cloud_name=os.environ.get("dp30avtrh"),
    api_key=os.environ.get("543387576394837"),
    api_secret=os.environ.get("hhs-ehZJY1zqtCUWxc6WbDf3Hxo"),
    secure=True,
)

def upload_menu_image(file_storage, folder="addict_restaurant/menu"):
    if not file_storage:
        return None
    result = cloudinary.uploader.upload(
        file_storage.stream,
        folder=folder,
        resource_type="image",
    )
    return result.get("secure_url")
