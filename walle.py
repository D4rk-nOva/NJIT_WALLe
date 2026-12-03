# WALLE MVP Actions small code portion


def move_forward():
    print("  [DRIVE] Moving forward")

def move_backward():
    print("  [DRIVE]: Moving backward")

# WALL-E Next MVP Actions Demo
# Adds: head/arm servo movement, compaction actuator, and MANUAL/AUTO mode toggle

mode = "MANUAL"
head_angle = 90  # Safe starting angle in degrees


def drive(left, right):
    print("  [DRIVE] Left:", left, "| Right:", right)


def stop():
    print("  [STOP] Drive motors = 0")


def move_head(new_angle):
    global head_angle
    # Keep head servo inside safe limits (30 to 150 degrees)
    if new_angle < 30:
        new_angle = 30
    if new_angle > 150:
        new_angle = 150
    head_angle = new_angle
    print("  [SERVO] Head angle set to:", head_angle)


def compact(action):
    print("  [COMPACTION] Linear actuator ->", action)


def run_one_key(key):
    global mode
    key = key.lower().strip()

    if key == "m":
        mode = "AUTO" if mode == "MANUAL" else "MANUAL"
        stop()
        print("  [MODE] Switched to:", mode)
    elif key == "w" or key == "up":
        drive(180, 180)
    elif key == "s" or key == "down":
        drive(-180, -180)
    elif key == "a" or key == "left":
        drive(-180, 180)
    elif key == "d" or key == "right":
        drive(180, -180)
    elif key == "q":
        move_head(head_angle - 15)
    elif key == "e":
        move_head(head_angle + 15)
    elif key == "c":
        compact("toggle_extend_retract")
    elif key == "space":
        stop()
        compact("stop")
    else:
        print("  [HOLD] Unused key:", key)


test_keys = ["w", "q", "e", "c", "m", "space"]

for key in test_keys:
    print("Key:", key, "| Current mode:", mode)
    run_one_key(key)