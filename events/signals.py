import qrcode
from io import BytesIO
from django.core.files import File
from django.core.mail import EmailMessage
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import transaction
from .models import Attendee


@receiver(post_save, sender=Attendee)
def generate_qr_and_send_email(sender, instance, created, **kwargs):
    if created:

        def process():
            qr_data = f"Name: {instance.name}\nEmail: {instance.email}\nEvent: {instance.event.title}"
            qr_img = qrcode.make(qr_data)

            buffer = BytesIO()
            qr_img.save(buffer, format='PNG')
            file_name = f"{instance.name}_{instance.id}.png"

            instance.qr_code.save(file_name, File(buffer), save=True)
            email = EmailMessage(
                subject='Your Event Ticket',
                body=f"Hello {instance.name},\n\nYou are registered for {instance.event.title}.",
                from_email=settings.EMAIL_HOST_USER,
                to=[instance.email],
            )

            email.attach_file(instance.qr_code.path)
            email.send()

        transaction.on_commit(process)