import qrcode

def generator(data, file_name):
  qr = qrcode.QRCode(
    version = 1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4
  )
  qr.add_data(data)
  qr.make(fit=True)
  
  img = qr.make_image(fill='black', back_color='white')
  
  img.save(file_name)
  
  print(f"QR code saved as {file_name}")
  
while True:
  print("\n" + "+="*5 + " QR Code generator " + "=+"*5)
  
  data = input('\nText or URL to generate QR code: ')
  file_name = input("File name (e.g. qr_code.png): ")
  
  generator(data, file_name)
  
  if input("\nMake another QR code? (y/n): ").lower() != "y":
    print("Program ended.")
    break