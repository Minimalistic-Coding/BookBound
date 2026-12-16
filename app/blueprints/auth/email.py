from app.utils.email_helper import send_email
from flask import render_template, current_app
from flask_babel import _

def send_password_reset_email(user):
	if current_app.config["MAIL_SERVER"] is None:
		return 
	
	token = user.get_reset_password_token()
	sender = admin[0] if (admin := current_app.config["ADMINS"]) is not None and len(admin) >= 1 else current_app.config.get("MAIL_USERNAME")
	send_email(
				_('[BookBound] - Reset Password'),
				recipients=[user.email],
				sender=sender,
				text_body=render_template('email_messages/reset_password.txt', user=user, token=token),
				html_body=render_template('email_messages/reset_password.html', user=user, token=token))