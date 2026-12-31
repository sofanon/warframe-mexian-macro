from threading import Lock, Thread
from time import sleep

from pynput import keyboard, mouse


keyboard_controller = keyboard.Controller()
mouse_controller = mouse.Controller()
macro_lock = Lock()


def run_macro():
	# Hold W, E, and right-click together, then tap Space and Shift.
	mouse_controller.press(mouse.Button.right)
	keyboard_controller.press("w")
	keyboard_controller.press("e")
	sleep(0.01)
	mouse_controller.release(mouse.Button.right)
	keyboard_controller.release("e")
	keyboard_controller.release("w")
	
	sleep(0.12)
	keyboard_controller.press(keyboard.Key.space)
	keyboard_controller.release(keyboard.Key.space)
	keyboard_controller.press("f")
	keyboard_controller.release("f")

	keyboard_controller.press(keyboard.Key.shift)
	keyboard_controller.release(keyboard.Key.shift)


def on_press(key):
	if key == keyboard.KeyCode.from_char("x") and macro_lock.acquire(blocking=False):
		def run_and_unlock():
			try:
				run_macro()
			finally:
				macro_lock.release()

		Thread(target=run_and_unlock, daemon=True).start()


if __name__ == "__main__":
	# Install pynput with: python -m pip install pynput
	with keyboard.Listener(on_press=on_press) as listener:
		listener.join()
