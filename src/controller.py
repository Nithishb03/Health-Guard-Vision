import pyfirmata

# Arduino COM port
comport = 'COM3'
board = pyfirmata.Arduino(comport)

# LED pins
led_1 = board.get_pin('d:8:o')
led_2 = board.get_pin('d:9:o')
led_3 = board.get_pin('d:10:o')
led_4 = board.get_pin('d:11:o')
led_5 = board.get_pin('d:12:o')

def led(fingerUp):
    """Controls the state of five LEDs based on the values provided in the fingerUp list, writing a high signal if a value is 1 or a low signal otherwise."""
    leds = [led_1, led_2, led_3, led_4, led_5]

    for i in range(5):
        leds[i].write(1 if fingerUp[i] == 1 else 0)
