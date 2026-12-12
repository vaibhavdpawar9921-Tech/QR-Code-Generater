
import qrcode

# Enter the data
data = "https://www.google.com"

# Generate QR code
img = qrcode.make(data)

# Save QR code as image
img.save("my_qrcode.png")

print("QR Code generated successfully!")
