import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
# Function to send email
def send_email(sender_email, sender_password, recipient_email, subject, body):
    try:
        # Create the email
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject

        # Add the email body
        msg.attach(MIMEText(body, 'plain'))
        # Attach files
        for file_path in attachment_paths:
            try:
                with open(file_path, 'rb') as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())

                # Encode the file in base64
                encoders.encode_base64(part)

                # Add header to attachment
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename={file_path.split("/")[-1]}'
                )

                # Attach the file to the email
                msg.attach(part)
                print(f"Attached: {file_path}")

            except Exception as file_error:
                print(f"Failed to attach {file_path}: {file_error}")

        # Connect to the email server
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()  # Secure the connection
            server.login(sender_email, sender_password)  # Login to the email account
            server.sendmail(sender_email, recipient_email, msg.as_string())  # Send email

        print("Email sent successfully!")

    except Exception as e:
        print(f"Failed to send email: {e}")

# Usage example
if _name_ == "_main_":
    sender_email = "rmeghana563@gmail.com"
    sender_password = "epdn rwcb hlls nuru"
    for i in range(len(df)):
      recipient_email=df['Email'][i]


    subject = "Test Email"
    body = "This is a test email sent using Python!"
    # List of file paths to attach
    attachment_paths = [
        "/content/123456.jpg"
    ]
    for i in range(len(df)):
      recipient_email=df['Email'][i]
      send_email(sender_email, sender_password, recipient_email, subject, body)
