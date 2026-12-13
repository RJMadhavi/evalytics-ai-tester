@M02
Feature: M02 Authentication and Session
  The fixed Madhavi's Academy tenant is the only target for this functional pilot.

  @EVA-TC0106 @client_validation
  Scenario: Both login fields are required
    Given the tenant login page is open
    When the user submits email "<blank>" and password "<blank>"
    Then the validation message "This field is required." appears exactly 2 instances

  @EVA-TC0106 @client_validation
  Scenario: Email is required
    Given the tenant login page is open
    When the user submits email "<blank>" and password "synthetic-placeholder"
    Then the validation message "This field is required." appears exactly 1 instances

  @EVA-TC0106 @client_validation
  Scenario: Password is required
    Given the tenant login page is open
    When the user submits email "qa-user@example.invalid" and password "<blank>"
    Then the validation message "This field is required." appears exactly 1 instances

  @EVA-TC0106 @client_validation
  Scenario: Email format is validated
    Given the tenant login page is open
    When the user submits email "abc123" and password "synthetic-placeholder"
    Then the validation message "Invalid email address." appears exactly 1 instances
