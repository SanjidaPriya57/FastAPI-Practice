from dotenv import load_dotenv
from imagekitio import ImageKit
import os

load_dotenv()

imagekit = ImageKit(
    private_key="private_UNQfzIHye+jZOb2czfoge+vl0g8=",
    public_key="public_s1sTgFqLUOS+gKwhVjyjTbgYfrg=",
    url_endpoint="https://ik.imagekit.io/x5kh3sg3g",
)
