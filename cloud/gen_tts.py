# gen_tts.py
import edge_tts, asyncio

VOICE = {
    "cn": "zh-CN-XiaoxiaoNeural",
    "nan": "zh-TW-HsiaoChenNeural"
}

async def _tts(text, file, lang="cn"):
    communicate = edge_tts.Communicate(text, VOICE[lang])
    await communicate.save(file)

def gen_tts(text: str, save_path: str, lang: str = "cn"):
    asyncio.run(_tts(text, save_path, lang))