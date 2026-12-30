import qrcode
import re
  
# COLOR PRESETS
PRESETS = {
  1: ("Classic", "black", "white"),
  2: ("Ocean", "#1565C0", "#FFFFFF"),
  3: ("Sunset", "#FF6B35", "#FFE66D"),
  4: ("Forest", "#228B22", "#FFFFFF"),
  5: ("Lavender", "#800080", "#FFC0CB"),
  6: ("Love", "#CC4964", "#FAFCD0"),
  7: ("Beach Sea", "#4A9DB0", "#FFEBAF")
}

# INPUT VALIDATION
def get_number(prompt, minimum, maximum):
  while True:
    try:
      value = int(input(prompt))
      if minimum <= value <= maximum:
        return value
      print(f"Please enter a number between {minimum} and {maximum}.")
    except ValueError:
      print("Invalid input. Please enter a number.")

def validate_hex(color):
    return bool(re.fullmatch(r"#[0-9A-Fa-f]{6}", color))

def get_hex_color(prompt):
  while True:
    color = input(prompt).strip()
    if validate_hex(color):
      return color.upper()
    print("Invalid HEX! Example: #FF5733")
    
# COLOR INPUT
def choose_color():
  print("\n===== Color Options =====")
  print("1. Custom HEX color")
  print("2. Color presets")
  print("3. Black and white")

  choice = get_number("Choose color option (1-3): ", 1, 3)

  if choice == 1:
    print("\n===== Custom HEX =====")
    fill_color = get_hex_color("Fill color: ")
    back_color = get_hex_color("Background color: ")

  elif choice == 2:
    print("\n===== Color Presets =====")
    for key, (name, fill, back) in PRESETS.items():
      print(f"{key}. {name} ({fill} / {back})")

    preset = get_number("Choose preset (1-7): ", 1, 7)

    name, fill_color, back_color = PRESETS[preset]

    print(f"\nSelected theme: {name}")

  else:
    fill_color = "black"
    back_color = "white"

  return fill_color, back_color

# QR CODE GENERATOR
def generator(data, file_name, fill_color="black", back_color="white"):
  qr = qrcode.QRCode(
    version = 1,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4
  )
  qr.add_data(data)
  qr.make(fit=True)
  
  img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")
  img.save(file_name)
  
  print(f"QR code saved as {file_name}")

def main():
  while True:
    print("\n" + "+="*5 + " QR Code generator " + "=+"*5)
    
    data = input('\nText or URL to generate QR code: ').strip()
    if not data:
      print("Input cannot be empty!")
      continue
    
    file_name = input("File name (e.g. qr_code.png): ").strip()
    if not file_name:
      file_name = "qr_code.png"
    if not file_name.lower().endswith(".png"):
      file_name += ".png"
      
    fill_color, back_color = choose_color()

    generator(data, file_name, fill_color, back_color)
    
    if input("\nMake another QR code? (y/n): ").lower() != "y":
      print("Program ended.")
      break

if __name__ == "__main__":
  main()