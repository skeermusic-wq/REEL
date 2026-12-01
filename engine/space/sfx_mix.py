out = np.stack([L_, R_], axis=1)
tmp = './voice.wav'
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', './voice.mp3', '-ac', '1', '-ar', str(SR), tmp], check=True)
sr_v, v = wavfile.read(tmp)
v = v.astype(float) / 32768
v = np.pad(v, (0, max(0, N - len(v))))[:N]
w = int(0.05 * SR)
env = np.sqrt(np.convolve(v ** 2, np.ones(w) / w, mode='same'))
env = np.convolve(env, np.ones(int(0.12 * SR)) / int(0.12 * SR), mode='same')
env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
out *= (1 - 0.6 * env)[:, None]
peak = np.max(np.abs(out))
out = out / peak * 0.35
wavfile.write('./sfx.wav', SR, (out * 32767).astype(np.int16))
print('sfx ok', peak)
