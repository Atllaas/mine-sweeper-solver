import pyautogui
import cv2 
import numpy as np
import pytesseract
import time

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

CAPTURE_WIDTH = 100
CAPTURE_HEIGHT = 50

def read_numbers_around_mouse():
    """
    Captures a region around the mouse, processes it, and returns recognized digits.
    """
    try:

        x, y = pyautogui.position() 


        roi_x = x - CAPTURE_WIDTH // 2
        roi_y = y - CAPTURE_HEIGHT // 2
        region = (roi_x, roi_y, CAPTURE_WIDTH, CAPTURE_HEIGHT)

 
        screenshot = pyautogui.screenshot(region=region)
        img_np = np.array(screenshot)


        gray_img = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)
        
       
        _, processed_img = cv2.threshold(gray_img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)


        custom_config = r'--oem 3 --psm 6 outputbase digits'
        
        text = pytesseract.image_to_string(processed_img, config=custom_config)
        
        
        numbers = ''.join(filter(str.isdigit, text))
        
        return numbers

    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    print("Press Ctrl+C to stop.")
    try:
        while True:
            detected_numbers = read_numbers_around_mouse()
            if detected_numbers:
                
                print(f"Detected Numbers: {detected_numbers}    ", end='\r')
            else:
                print("No numbers detected.              ", end='\r')
            
            
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nProgram stopped.")
