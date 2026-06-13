Feature: Volunteer Registration

  As a volunteer
  I want to register for a community event
  So that I can participate in charity activities

  Scenario: Successful volunteer registration
    Given a volunteer enters the name "Alex G"
    And enters the email "alex@email.com"
    When the volunteer submits the registration
    Then the registration should be successful

  Scenario: Missing volunteer name
    Given a volunteer enters the name "blank"
    And enters the email "alex@email.com"
    When the volunteer submits the registration
    Then a name required message should be displayed

  Scenario: Invalid email address
    Given a volunteer enters the name "Alex G"
    And enters the email "alexemail.com"
    When the volunteer submits the registration
    Then an invalid email message should be displayed