import cv2
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

SOURCE = 0            # 0 = webcam, illana "video.mp4"
CONF = 0.5           # minimum confidence
SAVE_OUTPUT = True    # demo video save 

model = YOLO("yolov8n.pt")        # first run-la auto download 
tracker = DeepSort(max_age=30, n_init=3, nms_max_overlap=0.7)

cap = cv2.VideoCapture(SOURCE)
if not cap.isOpened():
    raise SystemExit("Video source open panna mudiyala. SOURCE check pannunga.")

writer = None

while True:
    ok, frame = cap.read()
    if not ok:
        break

    result = model(frame, verbose=False)[0]
    detections = []
    for box in result.boxes:
        conf = float(box.conf[0])
        if conf < CONF:
            continue
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        detections.append(([x1, y1, x2 - x1, y2 - y1], conf, int(box.cls[0])))

    tracks = tracker.update_tracks(detections, frame=frame)
    for trk in tracks:
        if not trk.is_confirmed() or trk.time_since_update > 0:
                continue
        l, t, r, b = map(int, trk.to_ltrb())
        cls_id = trk.get_det_class()
        name = model.names[cls_id] if cls_id is not None else "object"
        label = f"{name} ID:{trk.track_id}"
        cv2.rectangle(frame, (l, t), (r, b), (0, 255, 0), 2)
        cv2.putText(frame, label, (l, max(t - 8, 15)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    if SAVE_OUTPUT:
        if writer is None:
            h, w = frame.shape[:2]
            writer = cv2.VideoWriter("output.mp4", cv2.VideoWriter_fourcc(*"mp4v"), 20, (w, h))
        writer.write(frame)

    cv2.imshow("Object Detection & Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
if writer:
    writer.release()
cv2.destroyAllWindows()