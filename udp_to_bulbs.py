## ======= This code is for the Pi ========== ## 
## ======= This is so the pi receives the mic input from the laptop/ devices =========== ## 
from gpiozero import PWMLED
import socket
import time

# GPIO setup
bulb1 = PWMLED(18)
bulb2 = PWMLED(23)
bulb1.value = 0
bulb2.value = 0

# Network setup
UDP_PORT = 5005
TIMEOUT = 1.0
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", UDP_PORT))
sock.settimeout(TIMEOUT)

# Spike detection params on Pi
ALPHA = 0.2            # envelope smoothing (0..1), higher = faster
DELTA = 0.15           # how far above envelope counts as spike
MIN_LEVEL = 0.12       # ignore very quiet noise
REFRACTORY_MS = 120    # min time between spikes (ms)
SPIKE_FLASH_MS = 120   # how long to hold full brightness on a spike (ms)
DECAY = 0.92           # ambient decay per loop (0..1)

envelope = 0.0
last_spike_time = 0.0
last_flash_time = 0.0
level = 0.0

print(f"Listening on UDP {UDP_PORT} ... Ctrl+C to stop")
try:
    while True:
        # --- Receive level from laptop ---
        try:
            data, addr = sock.recvfrom(128)
            txt = data.decode().strip()
            if txt.startswith("L:"):
                vol = float(txt[2:])
                level = max(0.0, min(vol, 1.0))
            elif txt == "S":
                # If you ever send explicit spike events
                level = 1.0
            else:
                # Bare float like "0.53"
                level = max(0.0, min(float(txt), 1.0))
        except socket.timeout:
            # No packets: gently decay the level
            level *= 0.95
        except Exception:
            # Malformed packet: ignore and continue
            pass

        # --- Envelope & spike detection ---
        envelope = ALPHA * level + (1.0 - ALPHA) * envelope

        now = time.monotonic()
        is_spike = (
            level > max(MIN_LEVEL, envelope + DELTA)
            and (now - last_spike_time) * 1000.0 > REFRACTORY_MS
        )

        if is_spike:
            last_spike_time = now
            last_flash_time = now
            bulb1.value = 1.0
            bulb2.value = 1.0
        else:
            # If within flash window, hold bright; else decay/ambient
            if (now - last_flash_time) * 1000.0 < SPIKE_FLASH_MS:
                bulb1.value = 1.0
                bulb2.value = 1.0
            else:
                # Ambient brightness follows current level softly with decay
                ambient = max(0.0, min(level, 1.0))
                bulb1.value = max(ambient, bulb1.value * DECAY)
                bulb2.value = max(ambient, bulb2.value * DECAY)

        time.sleep(0.01)

except KeyboardInterrupt:
    pass
finally:
    bulb1.value = 0
    bulb2.value = 0
