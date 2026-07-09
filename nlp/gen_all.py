# nlp/gen_all.py
import argparse, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen_post import gen_post
from gen_tts_ps import gen_tts   # 只改这里：引入 PowerShell 版

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--disease', required=True)
    args = parser.parse_args()

    os.makedirs('outputs', exist_ok=True)
    prefix = f'outputs/{args.disease}'

    # 1. 文案
    post = gen_post(args.disease)
    with open(f'{prefix}_xhs.txt', 'w', encoding='utf-8') as f:
        f.write(post)

    # 2. 普通话语音（函数名保持 gen_tts 即可）
    gen_tts(post, f'{prefix}_cn.mp3', lang='cn')

    print(f'✅ 完成！查看 outputs/{args.disease}_*')