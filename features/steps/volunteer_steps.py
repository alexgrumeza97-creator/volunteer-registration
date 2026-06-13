from behave import given, when, then
from volunteer_registration import VolunteerRegistration


@given('a volunteer enters the name "{name}"')
def step_enter_name(context, name):
    context.name = str(name)


@given('enters the email "{email}"')
def step_enter_email(context, email):
    context.email = email


@when('the volunteer submits the registration')
def step_submit_registration(context):
    registration = VolunteerRegistration()
    context.result = registration.register(
        context.name,
        context.email
    )


@then('the registration should be successful')
def step_registration_success(context):
    assert context.result == "Registration successful"


@then('a name required message should be displayed')
def step_name_required(context):
    assert context.result == "Name is required"


@then('an invalid email message should be displayed')
def step_invalid_email(context):
    assert context.result == "Invalid email address"