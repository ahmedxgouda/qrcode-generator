import qrcode
from argparse import ArgumentParser

def parse_arguments():
    parser = ArgumentParser(description="Generate a QR code from input data.")
    parser.add_argument("data", help="The data to encode in the QR code.")
    parser.add_argument(
        "-o", "--output", default="qrcode.png", help="Output filename for the QR code image."
    )
    return parser.parse_args()

def generate_qr_code(data, filename):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)

if __name__ == "__main__":
    args = parse_arguments()
    generate_qr_code(args.data, args.output)
    print(f"QR code generated and saved to {args.output}")
