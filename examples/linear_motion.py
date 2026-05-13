from xarm.wrapper import XArmAPI

# In this script, robot moves in a straight line by changing one of the position coordinates (x, y, z) or orientation angles (roll, pitch, yaw) while keeping the others unchanged. The motion is performed in position control mode (mode 0) and the motion state is set to 0 (ready to move). The example function demonstrates how to move the robot along the z-axis by 30mm.


def move_x(dx: float):
    next_position = arm.position
    next_position[0] += dx
    arm.set_position(*next_position, wait=True)


def move_y(dy: float):
    next_position = arm.position
    next_position[1] += dy
    arm.set_position(*next_position, wait=True)


def move_z(dz: float):
    next_position = arm.position
    next_position[2] += dz
    arm.set_position(*next_position, wait=True)


def change_row(d_row: int):
    next_position = arm.position
    next_position[3] += d_row
    arm.set_position(*next_position, wait=True)


def change_pitch(d_pitch: int):
    next_position = arm.position
    next_position[4] += d_pitch
    arm.set_position(*next_position, wait=True)


def change_yaw(d_yaw: int):
    next_position = arm.position
    next_position[5] += d_yaw
    arm.set_position(*next_position, wait=True)


if __name__ == "__main__":
    # Connect to xArm6
    IP = "192.168.1.199"
    arm = XArmAPI(IP, is_radian=False)
    assert arm.connected, "Failed to connect to the arm"

    # Prepare for linear motion
    print(f"Current Motion enable: {arm.motion_enable}")
    arm.motion_enable(enable=True)
    print(f"Current mode: {arm.mode}")
    arm.set_mode(0)  # position control mode
    print(f"Current state: {arm.state}")
    arm.set_state(0)  # motion state

    # Check current position before running example
    print(f"Before position: {arm.position}")

    # Run example
    def example():
        # move_x(-100)
        # move_y(30)
        # move_z(30)
        # change_pitch(1)
        # change_yaw(-1)
        change_row(1)
    example()

    # Check changed position after running example
    print(f"After position: {arm.position}")
