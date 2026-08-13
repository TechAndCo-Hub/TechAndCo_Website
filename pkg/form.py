from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class RegistrationForm(FlaskForm):
    full_name = StringField('Full Name', validators=[
        DataRequired(message="Name is required."),
        Length(min=2, max=100)
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Please enter a valid email address.")
    ])
    phone = StringField('Phone', validators=[
        DataRequired(message="Phone number is required."),
        Length(min=10, max=15, message="Enter a valid phone number.")
    ])
    state = StringField('State of Residence', validators=[
        DataRequired(message="State is required."),
        Length(max=100)
    ])
    address = StringField('Address', validators=[
        DataRequired(message="Address is required."),
        Length(max=255)
    ])
    attendance_mode = SelectField('Attendance Mode', choices=[
        ('Onsite', 'Onsite'),
        ('Online', 'Online')
    ], validators=[DataRequired()])
    qualification = StringField('Highest Qualification', validators=[
        # DataRequired(message="Qualification is required."),
        Length(max=150)
    ])
    prior_exposure = StringField('Prior Exposure', validators=[
        # DataRequired(message="Please tell us about any prior exposure."),
        Length(max=255)
    ])
    career_intention = StringField('Career Intention', validators=[
        # DataRequired(message="Career intention is required."),
        Length(max=255)
    ])
    tuition_payment = SelectField('Able to Pay Tuition', choices=[
        ('Yes', 'Yes'),
        ('No', 'No')
    ],
                                #   validators=[DataRequired(message="Please select an option.")]
                                  )
    course_name = StringField('Course Name', validators=[DataRequired()])
    submit = SubmitField('Submit Application')