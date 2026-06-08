import os
from fastapi import FastAPI
import fastapi_poe as fp
import uvicorn

BOT_NAME = "BotGP26DN45EW"
ACCESS_KEY = "bvTipmTwx2Hr8sMuyzOe0YDPfbpndIJC"

class PixelBot(fp.PoeBot):
    async def get_response(self, request: fp.QueryRequest):
        yield fp.PartialResponse(text="Salut mon ami ! Serveur Render gratuit en ligne ! 🚀")

app = fp.make_app(PixelBot(), access_key=ACCESS_KEY, bot_name=BOT_NAME)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
