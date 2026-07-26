@bdd
@smoke
Feature: User can log in to the site
    As a registered user
    I want to log in with my credentials
    So that I can access my account

    Scenario Outline: Login Attempts
        Given I am on the login page
        When I enter credential_type "<credential_type>"
        Then I should see "<expected_message>"
        Examples:
            | credential_type    | expected_message                    |
            | valid_credentials  | Lands on the Notes App              |
            | wrong_password     | Incorrect email address or password |
            | unregistered_email | Incorrect email address or password |