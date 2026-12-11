import os
from flask import render_template, redirect, request, flash, send_from_directory, url_for
from flask_mail import Mail, Message
from .form import RegistrationForm

# Import your Flask app, CSRF instance, and Mail instance from pkg
from pkg import app, csrf, mail, limiter

# Email Server Configuration — credentials come ONLY from the environment.
# Do not hardcode a real email/app-password here, even as a "default":
# anything committed to source control should be treated as compromised.
GMAIL_EMAIL = os.environ.get('GMAIL_EMAIL')
GMAIL_APP_PASSWORD = os.environ.get('GMAIL_APP_PASSWORD')

if not GMAIL_EMAIL or not GMAIL_APP_PASSWORD:
    app.logger.warning(
        "GMAIL_EMAIL / GMAIL_APP_PASSWORD are not set in the environment — "
        "outgoing mail will fail until they are configured."
    )

app.config.update(
    MAIL_SERVER='smtp.gmail.com',
    MAIL_PORT=587,
    MAIL_USE_TLS=True,
    MAIL_USE_SSL=False,
    MAIL_USERNAME=GMAIL_EMAIL,
    MAIL_PASSWORD=GMAIL_APP_PASSWORD,
    MAIL_DEFAULT_SENDER=('TechAndCo Hub', GMAIL_EMAIL),
)
# Enable mail instance with config
mail.init_app(app)


@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')


@app.route('/courses/', methods=['GET'])
def courses():
    return render_template('products.html')


@app.route('/register', methods=['POST'])
@limiter.limit("5 per hour")
def register():
    form = RegistrationForm()

    # 1. WTForms handles validation (CSRF & field checks) automatically on submit
    if form.validate_on_submit():
        # Retrieve sanitized data directly from form fields.
        # (All fields below are now declared on RegistrationForm in form.py,
        # so they're validated the same way full_name/email/etc. are —
        # no more falling back to raw, unvalidated request.form.get() calls.)
        applicant_name = form.full_name.data
        applicant_email = form.email.data
        applicant_phone = form.phone.data
        course_name = form.course_name.data
        applicant_state = form.state.data
        applicant_address = form.address.data
        applicant_mode_of_attendance = form.attendance_mode.data
        applicant_qualification = form.qualification.data
        applicant_prior_exposure = form.prior_exposure.data
        applicant_career_intention = form.career_intention.data
        tuition_payment = form.tuition_payment.data

        try:
            # A. Send notification to TechAndCo Hub Admin
            company_msg = Message(
                subject=f"New Registration: {course_name}",
                recipients=[app.config['MAIL_USERNAME']]
            )
            company_msg.body = f"""
New Application Received for TechAndCo Hub!

Course: {course_name}
Applicant Name: {applicant_name}
Email: {applicant_email}
Phone: {applicant_phone}
State of Residence: {applicant_state}
Address: {applicant_address}
Attendance Mode: {applicant_mode_of_attendance}
Highest Qualification: {applicant_qualification}
Prior Exposure: {applicant_prior_exposure}
Career Intention: {applicant_career_intention}
Able to Pay Tuition: {tuition_payment}
            """.strip()

            mail.send(company_msg)

            # B. Send confirmation email to the Applicant
            user_msg = Message(
                subject=f"Application Received: {course_name} at TechAndCo Hub",
                recipients=[applicant_email]
            )
            user_msg.body = f"""
Hi {applicant_name},

Thank you for applying for the {course_name} program at TechAndCo Hub!

We have received your application. Our admissions team will review your details and get in touch with you shortly regarding the onboarding process, schedule, and payment details.

Program Details:
- Track: {course_name}
- Duration: 12 Weeks (Twice Weekly)
- Location: TechAndCo Hub, Ilesa

If you have any urgent questions, feel free to reply directly to this email.

Best regards,
The TechAndCo Hub Team
            """.strip()

            mail.send(user_msg)

            flash('Application submitted successfully! Check your email inbox for confirmation.', 'success')
            return redirect(url_for('courses'))

        except Exception as e:
            app.logger.error(f"Failed to send registration email: {e}")
            flash('Something went wrong while submitting your application. Please try again or contact support.', 'danger')
            return redirect(url_for('courses'))

    # 2. If WTForms validation fails (e.g., invalid email, missing required field, bad CSRF)
    for field, errors in form.errors.items():
        for error in errors:
            flash(f"{error}", 'danger')

    return redirect(url_for('courses'))

# @app.route('/error', methods=['GET', 'POST'])
# def error():
#     if request.method == 'GET':
#         return render_template('errors/404.html')

@app.errorhandler(400)
def bad_request(e):
    return render_template("errors/400.html"), 400

@app.errorhandler(403)
def forbidden(e):
    return render_template("errors/403.html"), 403

@app.errorhandler(404)
def page_not_found(e):
    return render_template("errors/404.html"), 404

@app.errorhandler(405)
def method_not_allowed(e):
    return render_template("errors/405.html"), 405

@app.errorhandler(500)
def internal_server_error(e):
    return render_template("errors/500.html"), 500


@app.errorhandler(429)
def too_many_requests(e):
    return ("Too Many Requests. Please wait before submitting again.", 429)


@app.route('/robots.txt')
def robots():
    return send_from_directory(app.static_folder, 'robots.txt')