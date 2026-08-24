from aspose.barcode import barcoderecognition
import utils.transport
import utils.session
reader = barcoderecognition.BarCodeReader("image1.png", barcoderecognition.DecodeType.ALL_SUPPORTED_TYPES)
recognized_results = reader.read_bar_codes()
for barcode in recognized_results:
    print(barcode.code_text)