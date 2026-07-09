
import subprocess, os

def gen_tts(text: str, save_path: str, lang: str = "cn"):
    text = text.replace('"', '\\"')               # 转义双引号
    ps_cmd = (
        f'Add-Type -AssemblyName System.Speech; '
        f'$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
        f'$synth.SetOutputToWaveFile("{save_path}"); '
        f'$synth.Speak("{text}"); '
        f'$synth.SetOutputToDefaultAudioDevice();'   # 释放文件句柄
    )
    # 生成 wav 后自动转 mp3（系统自带 ffmpeg 则转，没有就留 wav）
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    if os.path.exists(save_path.replace(".mp3", ".wav")):
        # 有 ffmpeg 就转 mp3，没有就直接用 wav
        mp3 = save_path
        wav = save_path.replace(".mp3", ".wav")
        subprocess.run(["ffmpeg", "-i", wav, "-acodec", "mp3", mp3, "-y"], check=False)
        os.remove(wav)      # 删除中间 wav