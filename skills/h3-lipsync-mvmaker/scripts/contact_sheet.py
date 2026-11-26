import sys, cv2, numpy as np
p, t0, t1, step, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
cap = cv2.VideoCapture(p); fps = cap.get(cv2.CAP_PROP_FPS)
tiles = []; t = t0
while t <= t1 + 1e-6:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * fps))); ok, f = cap.read()
    if not ok: break
    f = cv2.resize(f, (480, int(480 * f.shape[0] / f.shape[1])))
    cv2.putText(f, f"{t:.2f}", (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
    tiles.append(f); t += step
cols = 4
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
cv2.imwrite(out, np.vstack(rows)); print(fps, len(tiles))
