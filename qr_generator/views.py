from django.shortcuts import render
from django.http import HttpResponse
from io import BytesIO
import base64
import pyqrcode
import png


def generate_qr_code(request):

    qr_image=None
    if request.method == 'POST':

        site=request.POST.get('site_url')

        if site:
            buffer=BytesIO()
            url_qr=pyqrcode.create(site)
            url_qr.png(buffer, scale=6)
            qr_image = base64.b64encode(buffer.getvalue()).decode('utf-8')

    return render(request, 'qr_generator/index.html', {'qr_image': qr_image})


def download_qr_code(request):
    """
    Generates and serves the QR code as a downloadable file.
    """
    site = request.GET.get('site_url', '')
    if site:
        buffer = BytesIO()
        url_qr = pyqrcode.create(site)
        url_qr.png(buffer, scale=6)
        
        # Prepare the HTTP response to serve the file
        response = HttpResponse(buffer.getvalue(), content_type='image/png')
        response['Content-Disposition'] = 'attachment; filename="qrcode.png"'
        return response
    
    # If no URL is provided, return an error message
    return HttpResponse("Error: No URL provided for QR code generation.")