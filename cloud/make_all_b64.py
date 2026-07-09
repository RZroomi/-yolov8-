import base64, os, pathlib as p

for mp3 in p.Path('static').glob('*_cn.mp3'):
    out = mp3.with_name(mp3.stem + '_b64.txt')
    b64 = base64.b64encode(mp3.read_bytes()).decode()
    out.write_text('data:audio/mpeg;base64,' + b64)
    print('生成：', out)