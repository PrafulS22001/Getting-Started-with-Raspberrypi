# ========== This program sends the mic input to the pi ========== #
# ========== This is incase the mic module is not there ========= # 

import sounddevice as sd
import numpy as np
import socket
import time

# ===== CONFIGURE THESE =====
PI_IP = "10.205.40.17"   # <-- change to your Raspberry Pi IP
UDP_PORT = 5005          # must match Pi listener port
SAMPLERATE = 44100
CHANNELS = 1             # 1=mono mic; use 2 if you want stereo
BLOCKSIZE = 1024         # smaller = lower latency, more CPU
GAIN = 15.0              # scales RMS into 0..1
# Spike detection params:
ALPHA = 0.2              # envelope smoothing (0..1), higher = faster tracking
DELTA = 0.15             # how far above envelope to count as spike
MIN_LEVEL = 0.12         # ignore very quiet noise
REFRACTORY_MS = 120      # minimum time between spikes
# ===========================

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
last_spike_time = 0.0
envelope = 0.0

def audio_callback(indata, frames, time_info, status):
    global envelope, last_spike_time
    if status:
        print("Audio status:", status)

    # indata shape: (frames, channels)
    if CHANNELS == 1:
        mono = indata.reshape(-1)
    else:
        mono = indata.mean(axis=1)

    # RMS
    rms = float(np.sqrt(np.mean(mono.astype(np.float32)**2)))
    level = max(0.0, min(rms * GAIN, 1.0))

    # Update envelope (exponential smoothing)
    envelope = ALPHA * level + (1.0 - ALPHA) * envelope

    # Spike logic
    now = time.monotonic()
    is_spike = (level > max(MIN_LEVEL, envelope + DELTA)) and (now - last_spike_time) * 1000.0 > REFRACTORY_MS
    if is_spike:
        last_spike_time = now
        sock.sendto(b"S", (PI_IP, UDP_PORT))  # spike event

    # Always send current level too (optional but nice for ambient glow)
    msg = f"L:{level:.3f}".encode("ascii")
    sock.sendto(msg, (PI_IP, UDP_PORT))

def main():
    print(f"Sending mic level + spikes to {PI_IP}:{UDP_PORT} ... Ctrl+C to stop")
    with sd.InputStream(
        samplerate=SAMPLERATE,
        channels=CHANNELS,
        blocksize=BLOCKSIZE,
        callback=audio_callback,
        dtype='float32'
    ):
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("Stopped.")

if __name__ == "__main__":
    main()