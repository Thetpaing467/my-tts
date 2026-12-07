import sys
import soundfile as sf
import sherpa_onnx
from g2p import burmese_to_phoneme

def main():
    if len(sys.argv) < 2:
        print("အသုံးပြုပုံ: python speak.py \"မင်္ဂလာပါ\"")
        return

    burmese_text = sys.argv[1]
    phoneme_text = burmese_to_phoneme(burmese_text)
    print(f"မူရင်းစာသား: {burmese_text}")
    print(f"အသံထွက်ပြောင်းပြီး: {phoneme_text}")

    # Offline TTS Model 設定 (Kaggle မှရလာသော ဖိုင်နာမည်များနှင့် ကိုက်ညီရမည်)
    tts_config = sherpa_onnx.OfflineTtsConfig(
        model=sherpa_onnx.OfflineTtsModelConfig(
            vits=sherpa_onnx.OfflineTtsVitsModelConfig(
                model="./model/my_voice.onnx",
                tokens="./model/tokens.txt",
                data_dir="",
            ),
            provider="cpu",
            num_threads=2,
        )
    )

    tts = sherpa_onnx.OfflineTts(tts_config)
    audio = tts.generate(phoneme_text, sid=0, speed=1.0)

    output_file = "output.wav"
    sf.write(output_file, audio.samples, samplerate=audio.sample_rate)
    print(f"အသံဖိုင် ထုတ်ပြီးပါပြီ -> {output_file}")

if __name__ == "__main__":
    main()
