
import qrcode

# Data to encode in the QR code
data = str(input("enter the webpage link for the program to create qrcode :"))

# Create QR code with settings
picHERE = qrcode.QRCode(
    # physical aswellas memorySize (1=smallest) , upto version15
    version=8,

    # H high error immunity balance ,for normal do M
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,                  # Pixel size per box
    border=4,                     # size of empty  border zone
)

picHERE.add_data(data)
picHERE.make(fit=True)

# Generate colored image, default settings below
img = picHERE.make_image(fill_color="black", back_color="white")


qr_image_name = str(input("type the name to save qrcode as :"))
img.save(qr_image_name + ".jpg")
print(f'Your Custom QR code saved as  {qr_image_name}.jpg ')
