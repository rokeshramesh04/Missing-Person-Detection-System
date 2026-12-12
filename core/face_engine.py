import cv2
import face_recognition
import numpy as np
from PIL import Image, ImageOps

FACE_MATCH_TOLERANCE = 0.58
REFERENCE_IMAGE_UPSAMPLE = 2
FRAME_DETECTION_SCALE = 0.5
MIN_FACE_SIZE = 40

#---------------- CREATE FACE ENCODING ----------------

def encode_face(image_path):

    image = _load_rgb_image(image_path)
    face_locations = _find_reference_faces(image)

    if len(face_locations) == 0:
        return None

    face_location = _select_largest_face(face_locations)

    encoding = face_recognition.face_encodings(
        image,
        [face_location],
        num_jitters=3,
        model="large"
    )[0]

    return encoding


def _load_rgb_image(image_path):
    image = Image.open(image_path)
    image = ImageOps.exif_transpose(image).convert("RGB")
    return np.array(image)


def _find_reference_faces(image):
    attempts = [
        (image, 1.0),
        (_equalize_image(image), 1.0),
        _resize_for_detection(image, min_width=900),
    ]

    for attempt, scale in attempts:
        face_locations = face_recognition.face_locations(
            attempt,
            number_of_times_to_upsample=REFERENCE_IMAGE_UPSAMPLE,
            model="hog"
        )

        if scale != 1.0:
            face_locations = _scale_face_locations(face_locations, scale)

        face_locations = _filter_usable_faces(face_locations)

        if len(face_locations) > 0:
            return face_locations

    return []


def _equalize_image(image):
    bgr_image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    ycrcb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2YCrCb)
    ycrcb_image[:, :, 0] = cv2.equalizeHist(ycrcb_image[:, :, 0])
    equalized_bgr = cv2.cvtColor(ycrcb_image, cv2.COLOR_YCrCb2BGR)
    return cv2.cvtColor(equalized_bgr, cv2.COLOR_BGR2RGB)


def _resize_for_detection(image, min_width):
    height, width = image.shape[:2]

    if width >= min_width:
        return image, 1.0

    scale = min_width / width
    resized = cv2.resize(image, (0, 0), fx=scale, fy=scale)
    return resized, scale


def _scale_face_locations(face_locations, scale):
    return [
        (
            int(top / scale),
            int(right / scale),
            int(bottom / scale),
            int(left / scale)
        )
        for top, right, bottom, left in face_locations
    ]


def _filter_usable_faces(face_locations):
    return [
        location
        for location in face_locations
        if _face_area(location) >= MIN_FACE_SIZE * MIN_FACE_SIZE
    ]


def _select_largest_face(face_locations):
    return max(face_locations, key=_face_area)


def _face_area(location):
    top, right, bottom, left = location
    return max(0, right - left) * max(0, bottom - top)
#---------------- PROCESS CAMERA FRAME ----------------

def process_frame(frame):
    locations, encodings = _detect_faces(frame, scale=FRAME_DETECTION_SCALE)

    if len(encodings) == 0:
        locations, encodings = _detect_faces(frame, scale=1.0)

    return locations, encodings


def _detect_faces(frame, scale):
    full_rgb_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    if scale != 1.0:
        image = cv2.resize(frame, (0, 0), fx=scale, fy=scale)
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    else:
        rgb_image = full_rgb_image

    scaled_locations = face_recognition.face_locations(
        rgb_image,
        number_of_times_to_upsample=1,
        model="hog"
    )

    if scale != 1.0:
        face_locations = [
            (
                int(top / scale),
                int(right / scale),
                int(bottom / scale),
                int(left / scale)
            )
            for top, right, bottom, left in scaled_locations
        ]
    else:
        face_locations = scaled_locations

    encodings = face_recognition.face_encodings(
        full_rgb_image,
        face_locations,
        num_jitters=1,
        model="large"
    )

    return face_locations, encodings
#---------------- MATCH FACE ----------------
def match_face(face_encoding, known_encodings, known_persons):

    if len(known_encodings) == 0:
        return None, None

    face_distances = face_recognition.face_distance(
    known_encodings,
    face_encoding
)

    best_match_index = np.argmin(face_distances)
    best_distance = face_distances[best_match_index]

    if best_distance <= FACE_MATCH_TOLERANCE:

        confidence = max(0.0, min(1.0, 1 - (best_distance / FACE_MATCH_TOLERANCE)))

        return known_persons[best_match_index], confidence

    return None, None
#---------------- DRAW DETECTIONS ----------------
def draw_results(frame, locations, names):

    for (top, right, bottom, left), name in zip(locations, names):

        cv2.rectangle(
        frame,
        (left, top),
        (right, bottom),
        (0, 255, 0),
        2
    )

        cv2.putText(
        frame,
        name,
        (left, top - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    return frame
